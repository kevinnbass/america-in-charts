#!/usr/bin/env python3
"""Makes the small files in sources/ out of the Census Bureau's two big ones (Python 3 alone, about a minute, two processes).
  python3 build/extract.py csv_pus.zip asecpub26csv.zip
Addresses and checksums of both stand in sources.tsv. count.py needs only the small files."""
import csv, gzip, io, os, sys, zipfile
from collections import defaultdict
from multiprocessing import Pool
SRC = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'sources')
BAND = lambda a: '25-34' if a < 35 else '35-44' if a < 45 else '45-54' if a < 55 else '55-64'
def acs(job):
    """one half of the person file: {(age, sex, status, school, full time all year, earnings as printed): [people asked, weight]} and, for 45 to 54, the 80 replicate weights"""
    path, member = job; rows, reps = defaultdict(lambda: [0, 0]), defaultdict(lambda: [0] * 80)
    with zipfile.ZipFile(path) as z, z.open(member) as b:
        f = io.TextIOWrapper(b, encoding='latin1'); H = f.readline().rstrip('\r\n').replace('"', '').split(','); ix = {k: H.index(k) for k in 'AGEP SEX MAR SCHL PERNP ADJINC WKWN WKHP PWGTP PWGTP1 PWGTP80'.split()}; a = ix['AGEP']
        for l in f:
            if not 25 <= int(l.split(',', a + 1)[a].strip('"')) <= 64: continue
            x = next(csv.reader([l])); g = lambda k: int(x[ix[k]] or 0); m = {1: 'married', 3: 'divorced', 5: 'never married'}.get(g('MAR'))
            if not m: continue
            e = g('SCHL'); s = 1 if e < 16 else 2 if e < 18 else 3 if e < 21 else 4 if e == 21 else 5; assert g('ADJINC') == 1015250
            k = (BAND(g('AGEP')), 'men' if g('SEX') == 1 else 'women', m, s, int(g('WKWN') >= 50 and g('WKHP') >= 35), g('PERNP')); r = rows[k]; r[0] += 1; r[1] += g('PWGTP')
            if k[0] == '45-54' and m != 'divorced':
                q = reps[k]
                for i, v in enumerate(x[ix['PWGTP1']:ix['PWGTP80'] + 1]): q[i] += int(v)
    return dict(rows), dict(reps)
def median(d):
    """weighted median of {earnings: weight}: the first value at which half of the weight is reached"""
    t, c = sum(d.values()), 0
    for p in sorted(d):
        c += d[p]
        if 2 * c >= t: return p
def write(name, head, rows):
    with open(f'{SRC}/{name}', 'wb') as f, gzip.GzipFile('', 'wb', 9, f, 0) as z: z.write(('\n'.join('\t'.join(map(str, r)) for r in [head] + rows) + '\n').encode())
def main(pus, asec):
    with Pool(2) as p: two = p.map(acs, [(pus, 'psam_pusa.csv'), (pus, 'psam_pusb.csv')])
    rows, reps = defaultdict(lambda: [0, 0]), defaultdict(lambda: [0] * 80)
    for a, b in two:
        for k, v in a.items(): rows[k][0] += v[0]; rows[k][1] += v[1]
        for k, v in b.items(): reps[k] = [i + j for i, j in zip(reps[k], v)]
    H = ['age', 'sex', 'status', 'school', 'full_time_all_year', 'earnings_as_printed', 'people_asked', 'weight']
    write('acs_2024_earnings_by_group.tsv.gz', H, [list(k) + v for k, v in sorted(rows.items())])
    o = []
    for only in (0, 1):
        for c in sorted({k[1:4] for k in reps}):
            d = [defaultdict(int) for _ in range(80)]
            for k, v in reps.items():
                if k[1:4] == c and k[4] >= only:
                    for i, w in enumerate(v): d[i][k[5]] += w
            o.append([*c, only] + [median(x) for x in d])
    write('acs_2024_replicate_medians_45_54.tsv.gz', H[1:4] + ['only_full_time_all_year'] + [f'r{i}' for i in range(1, 81)], o)
    cps = defaultdict(lambda: [0, 0.0])
    with zipfile.ZipFile(asec) as z, z.open('pppub26.csv') as b:
        for x in csv.DictReader(io.TextIOWrapper(b, encoding='latin1')):
            m = {1: 'married', 2: 'married', 3: 'married', 7: 'never married'}.get(int(x['A_MARITL'])); e = int(x['A_HGA'])
            if 45 <= int(x['A_AGE']) <= 54 and m: k = ('45-54', 'men' if x['A_SEX'] == '1' else 'women', m, 1 if e < 39 else 2 if e == 39 else 3 if e < 43 else 4 if e == 43 else 5, int(x['WEWKRS'] == '1'), int(x['PEARNVAL'])); r = cps[k]; r[0] += 1; r[1] += float(x['MARSUPWT'])
    write('cps_2026_earnings_by_group.tsv.gz', H, [list(k) + [v[0], f'{v[1]:.2f}'] for k, v in sorted(cps.items())])
if __name__ == '__main__': main(*sys.argv[1:3])
