#!/usr/bin/env python3
"""Makes sources/*.tsv from the official files after you have downloaded them (addresses: sources.tsv).
  python3 build/read_sources.py FOLDER
FOLDER holds: dl220.csv dl22.csv pe11_1963.csv ... pe11_1979.csv e8081.zip ... e8990.zip i907.csv us00.csv int20.csv nc2025.csv nc2024.csv acs24.dat
and the travel survey as n/YEAR/person file (1983 1990 1995 2001 2009 2017 2022 2025)."""
import collections, csv, glob, io, os, re, sys, zipfile
S = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'sources'); A = range(16, 25); SEX = ('men', 'women')
def write(name, head, rows):
    with open(f'{S}/{name}', 'w', encoding='utf-8') as f: f.write('\n'.join('\t'.join(map(str, r)) for r in [head] + rows) + '\n')
def population(d):
    p, num = {}, lambda x: int(x.replace(',', ''))
    def put(y, a, m, w, s):
        if a in A: p[y, a] = (m, w, s)
    for y in range(1963, 1980):
        for r in csv.reader(open(f'{d}/pe11_{y}.csv')):
            if r and r[0].strip().isdigit(): put(y, int(r[0]), num(r[2]), num(r[3]), 'estimates 1900 to 1979, with Armed Forces overseas')
    for z in sorted(glob.glob(f'{d}/e8*.zip')):
        with zipfile.ZipFile(z) as q:
            for l in q.read(q.namelist()[0]).decode('latin-1').splitlines():
                if l[:2] == '2I' and l[2:4].strip() == '7': v = l[9:].split(); put(1900 + int(l[4:6]), int(l[6:9]), int(v[1]), int(v[2]), 'estimates of the 1980s')
    for r in csv.reader(open(f'{d}/i907.csv')):
        if len(r) == 5 and r[0].startswith('July 1') and r[1].strip().isdigit(): put(int(r[0][-4:]), int(r[1]), int(r[3]), int(r[4]), 'between the censuses of 1990 and 2000')
    for r in csv.DictReader(open(f'{d}/us00.csv')):
        if r['MONTH'] == '7' and int(r['YEAR']) < 2010: put(int(r['YEAR']), int(r['AGE']), int(r['TOT_MALE']), int(r['TOT_FEMALE']), 'between the censuses of 2000 and 2010')
    for f, ys, s in (('int20.csv', range(2010, 2020), 'between the censuses of 2010 and 2020'), ('nc2025.csv', range(2020, 2025), 'estimates of 2025')):
        t = {(r['SEX'], int(r['AGE'])): r for r in csv.DictReader(open(f'{d}/{f}'))}
        for y in ys:
            for a in A: put(y, a, int(t['1', a][f'POPESTIMATE{y}']), int(t['2', a][f'POPESTIMATE{y}']), s)
    write('population.tsv', ['year', 'age', 'men', 'women', 'series'], [[y, a, *v] for (y, a), v in sorted(p.items())])
def other_bases(d):
    t = [r for r in csv.DictReader(open(f'{d}/nc2024.csv')) if 20 <= int(r['AGE']) <= 24]; rows = [['estimates of 2024'] + [sum(int(r['POPESTIMATE2024']) for r in t if r['SEX'] == s) for s in '12']]
    for l in open(f'{d}/acs24.dat'):
        if l.startswith('GEO_ID'): h = l.strip().split('|')
        if l.startswith('0100000US|'): r = dict(zip(h, l.strip().split('|'))); rows.append(['American Community Survey 2024, table B01001'] + [sum(int(r[f'B01001_E{i:03d}']) for i in k) for k in ((8, 9, 10), (32, 33, 34))])
    write('population_2024_other_bases_20_to_24.tsv', ['base', 'men', 'women'], rows)
def licenses(d):
    t = {(int(r['year']), r['cohort'], r['sex']): int(r['drivers']) for r in csv.DictReader(open(f'{d}/dl220.csv')) if r['drivers']}
    write('licensed_drivers.tsv', ['year', 'age', 'men_thousands', 'women_thousands'], [[y, a, t[y, str(a), 'Male'], t[y, str(a), 'Female']] for y in range(1963, 2025) for a in A])
    c = collections.Counter()
    for r in csv.DictReader(open(f'{d}/dl22.csv')):
        if r['cohort'] in ('20', '21', '22', '23', '24') and r['drivers'] and r['state'] != 'Puerto Rico': c[int(r['year']), r['sex'].strip()] += int(float(r['drivers']))
    write('sum_of_the_states_20_to_24.tsv', ['year', 'men', 'women'], [[y, c[y, 'Male'], c[y, 'Female']] for y in sorted({k[0] for k in c})])
def survey(d):
    F = {1983: ('person.csv', 'AGE', 'SEX', 'PERWGT_A', 'DRIVER'), 1990: ('Person.asc', 'R_AGE', 'R_SEX', 'WTPERFIN', 'LIC_DRVR'), 2001: ('PERPUB.csv',), 2009: ('PERV2PUB.CSV',), 2017: ('perpub.csv',), 2022: ('perv2pub.csv',), 2025: ('perpub.csv',)}; rows = []
    def people(y):
        if y == 1995:
            pos, n = {}, 0
            for l in open(f'{d}/n/1995/pers95_2.lst'):
                m = re.match(r'\s*\d+\s+(\S+)\s+(?:Character|Numeric)\s+(\d+)', l)
                if m: pos[m[1]] = slice(n, n + int(m[2])); n += int(m[2])
            for l in open(f'{d}/n/1995/PERS95_2.TXT', encoding='latin-1'): yield [l[pos[k]] for k in ('R_AGE', 'R_SEX', 'WTPERFIN', 'DRIVER')] + ['', '']
            return
        k = F[y][1:] or ('R_AGE', 'R_SEX', 'WTPERFIN', 'DRIVER')
        for r in csv.DictReader(open(f'{d}/n/{y}/{F[y][0]}', encoding='latin-1')): yield [r[x] for x in k] + ([r.get('BORNINUS') or '', r.get('URBRUR') or ''] if y in (2001, 2009, 2017) else ['', ''])
    for y in sorted([*F, 1995]):
        T = collections.defaultdict(lambda: [0, 0., 0., 0.])
        for a, s, w, dr, b, u in people(y):
            try: a, s, dr, w = int(float(a)), int(s), int(dr), float(w)
            except ValueError: continue
            if s not in (1, 2) or dr not in (1, 2) or not 15 <= a <= 24: continue
            g = '20 to 24' if a > 19 else '16 to 19' if a > 15 else '15'
            for who in ['all'] + (['born in America'] if b.strip().lstrip('0') == '1' else []) + (['rural'] if u.strip().lstrip('0') == '2' else []):
                t = T[g, SEX[s - 1], who]; t[0] += 1; t[1] += w; t[2] += w * (dr == 2); t[3] += w * w
        rows += [[y, *k, v[0], round(v[1]), round(v[2]), round(v[1] ** 2 / v[3])] for k, v in sorted(T.items())]
    write('travel_survey_our_count.tsv', ['year', 'age', 'sex', 'who', 'people_asked', 'weighted_people', 'weighted_who_do_not_drive', 'effective_sample'], rows)
if __name__ == '__main__':
    d = sys.argv[1]; population(d); other_bases(d); licenses(d); survey(d)
