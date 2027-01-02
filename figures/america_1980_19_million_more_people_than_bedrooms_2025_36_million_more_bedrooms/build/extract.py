#!/usr/bin/env python3
"""Takes the rows of sources/ out of the official files of the Census Bureau (addresses in sources.tsv). Needs the big files, Python 3 and, for the last step, duckdb.
  python3 build/extract.py FOLDER_WITH_THE_OFFICIAL_FILES
count.py and draw.py don't need this step: the rows lie in sources/."""
import collections, csv, glob, io, json, os, sys, zipfile
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); SRC = f'{ROOT}/sources'
def put(name, rows):
    with open(f'{SRC}/{name}', 'w', encoding='utf-8') as f: f.write('\n'.join('\t'.join(map(str, r)) for r in rows) + '\n')
def census_1980(box):
    """1 in 100 of the census; each home stands for 100. Column 45 bedrooms, 26-27 persons, 28 group quarters, 29 tenure"""
    n = collections.Counter(); z = zipfile.ZipFile(f'{box}/80PUMS_B.ZIP')
    def close(h):
        if h and h[0]: n[h[1], min(h[2], 6), min(h[3], 5), int(h[2] == 1 and h[4] >= 65), h[5]] += 1; n['people', h[1]] += h[2]
    for i in z.namelist():
        if i.endswith('.72'): continue                                  # Puerto Rico
        h = None
        for l in z.open(i):
            if l[:1] == b'H': close(h); k = int(l[25:27]); h = [l[27:28] == b'0' and k > 0, int(l[44:45]) - 1, k, 0, -1, int(l[28:29] == b'1')]
            elif l[:1] == b'P':
                if l[1:3] == b'00': h[4] = int(l[7:9])
                if l[1:3] == b'02' and int(l[7:9]) < 18 and l[10:11] == b'4': h[3] += 1
        close(h)
    put('census_1980_sample_homes.tsv', [['bedrooms', 'persons_6_is_6_or_more', 'own_children_under_18_5_is_5_or_more', 'alone_and_65_or_older', 'owner', 'homes_in_the_sample']] + [list(k) + [v] for k, v in sorted((k, v) for k, v in n.items() if k[0] != 'people')])
    put('census_1980_sample_people.tsv', [['bedrooms_of_the_home', 'people_in_the_sample']] + [[b, n['people', b]] for b in range(6)])
def census_1990(box):
    c = collections.Counter()
    for f in sorted(glob.glob(f'{box}/p90/*.zip')):
        z = zipfile.ZipFile(f)
        for n in z.namelist():
            ok = False
            for l in z.open(n):
                if l[:1] == b'H':
                    w, k, b = int(l[28:32]), int(l[32:34]), int(l[56:57]) - 1; ok = l[34:35] == b'0' and k > 0 and w > 0 and b >= 0
                    if ok: c['h', b] += w
                elif l[:1] == b'P' and ok: c['p', b] += int(l[17:21])
    put('census_1990_sample_weighted.tsv', [['bedrooms', 'homes', 'people']] + [[b, c['h', b], c['p', b]] for b in range(6)])
def census_2000(box):
    def row(n): z = zipfile.ZipFile(f'{box}/sf3_{n}.zip'); return z.open(z.namelist()[0]).readline().decode().strip().split(',')[5:]
    a, b = row(56), row(58); put('census_2000_sf3_national.tsv', [['table', 'cells_in_order']] + [['H15 total population in occupied housing units by tenure: total, owner, renter'] + a[96:99], ['H42 tenure by bedrooms: total, owner (total, 0, 1, 2, 3, 4, 5+), renter (the same)'] + b[151:166]])
def surveys(box):
    out = [['year', 'table', 'cells_in_order']]; P = json.load(open(f'{box}/seqpos.json'))
    for y in range(2010, 2026):
        if y == 2020: continue
        for t in ('B25008', 'B25042'):
            if y < 2021:
                q, s, c = P[f'{y}|{t}']; z = zipfile.ZipFile(f'{box}/seq{y}_{q}.zip'); n = [x for x in z.namelist() if x.startswith('e')][0]
                v = next(r for r in csv.reader(io.TextIOWrapper(z.open(n), encoding='latin1')) if int(r[5]) == 1)[s - 1:s - 1 + c]
            else: v = [l for l in open(f'{box}/{t.lower()}.{y}.dat') if l.startswith('0100000US|')][0].strip().split('|')[1::2]
            out.append([y, t] + [int(x) for x in v])
    put('survey_2010_2025_national.tsv', out)
def survey_2020_2024(box):
    import duckdb
    c = duckdb.connect(); c.execute('set threads=4'); W = ['WGTP'] + [f'WGTP{i}' for i in range(1, 81)]
    r = c.sql(f"""select BDSP::int b, least(NP::int, 6) p, least(coalesce(NOC::int, 0), 5) k, (NP::int = 1 and coalesce(R65::int, 0) > 0)::int o, (TEN::int <= 2)::int t, count(*) n, {','.join(f'sum({w}::bigint)::bigint' for w in W)}
        from read_csv('{box}/acs/psam_hus[abcd].csv', all_varchar=true, header=true) where TYPEHUGQ = '1' and NP::int > 0 group by 1, 2, 3, 4, 5 order by 1, 2, 3, 4, 5""").fetchall()
    put('survey_2020_2024_homes_weighted.tsv', [['bedrooms', 'persons_6_is_6_or_more', 'own_children_under_18_5_is_5_or_more', 'alone_and_65_or_older', 'owner', 'homes_in_the_sample', 'homes'] + [f'replicate_{i}' for i in range(1, 81)]] + [list(x) for x in r])
if __name__ == '__main__':
    for f in (census_1980, census_1990, census_2000, surveys, survey_2020_2024): f(sys.argv[1])
