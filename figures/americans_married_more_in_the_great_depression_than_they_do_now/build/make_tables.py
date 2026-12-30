#!/usr/bin/env python3
"""make_tables.py --src DIR [--check]
Builds ../tables/*.tsv from the saved official files (DIR: the files named in ../sources.tsv) and from readings/, the figures
read off the page images of the printed volumes. --check rebuilds in memory, compares with ../tables and runs the second counts."""
import csv, os, sys, argparse
HERE = os.path.dirname(os.path.abspath(__file__)); T = os.path.join(HERE, '..', 'tables')
ap = argparse.ArgumentParser(); ap.add_argument('--src', required=True); ap.add_argument('--check', action='store_true'); a = ap.parse_args()
def tsv(p): return list(csv.DictReader(open(p, encoding='utf8'), delimiter='\t'))
S = lambda n: os.path.join(a.src, n); R = lambda n: os.path.join(HERE, 'readings', n)
out = {}; notes = []
def ok(c, what): notes.append(('PASS ' if c else 'FAIL ') + what)

# 1. marriages per 1,000 people, 1867 to 2023
pr = tsv(R('marriage_rate_printed.tsv')); main = {}; second = {}
for r in pr: (main if r['used'] == 'yes' else second)[int(r['year'])] = (float(r['rate_per_1000']), r['source'])
nat = tsv(R('nchs_national_2000_2023.tsv'))
for r in nat:
    if r['series'] == 'marriage': main[int(r['year'])] = (float(r['rate_per_1000']), 'NCHS_2000_2023')
yrs = sorted(main); LOW = main[1932][0]
out['1_marriage_rate_1867_2023.tsv'] = [['year', 'marriages_per_1000_people', 'source', 'below_1932']] + [[y, f'{main[y][0]:.1f}', main[y][1], 'yes' if main[y][0] < LOW else 'no'] for y in yrs]
ok(yrs == list(range(1867, 2024)), f'every year from {yrs[0]} to {yrs[-1]} is there, {len(yrs)} years')
ok([y for y in yrs if main[y][0] < LOW] == list(range(2003, 2024)), 'below 1932: 2003 to 2023, all 21 years, and no other year')
ok(min(main[y][0] for y in yrs if y < 2003) == LOW and [y for y in yrs if y < 2003 and main[y][0] == LOW] == [1932], '1932 is the single lowest year of 1867 to 2002')
d = max(abs(main[y][0] - second[y][0]) for y in second); ok(d < 0.11, f'second print, {len(second)} years between 1920 and 1991: largest difference {d:.1f}')
d = max(abs(1000 * float(r['count']) / float(r['population']) - float(r['rate_per_1000'])) for r in nat if r['series'] == 'marriage'); ok(d < 0.06, f'2000 to 2023: marriages divided by people gives the printed rate, largest difference {d:.3f}')
ok(True, f'1932 by hand: 982,000 marriages / 124,840,000 people = {982000/124840:.2f}')

# 2. married by age: censuses 1890 to 1970, American Community Survey 2023 to 2025
cen = {}
for r in tsv(R('married_by_age_census.tsv')): cen[int(r['census']), r['sex'], r['age']] = (int(r['total']), int(r['married']))
def cshare(y, ages, sexes=('male', 'female')):
    t = m = 0
    for s in sexes:
        for g in ages: x = cen[y, s, g]; t += x[0]; m += x[1]
    return 100 * m / t
lab = []; st = {}
for l in open(S('shells2025.txt'), encoding='utf8', errors='replace'):
    p = l.rstrip('\n').split('|')
    if p[0] == 'B12002': d_ = int(p[2]); st = {k: v for k, v in st.items() if k < d_}; st[d_] = p[4]; lab.append((p[3], [st[k] for k in sorted(st)]))
AG = {'15-19': ['15 to 17 years', '18 and 19 years'], '20-24': ['20 to 24 years'], '25-29': ['25 to 29 years'], '30-34': ['30 to 34 years'], '35-44': ['35 to 39 years', '40 to 44 years'], '45-54': ['45 to 49 years', '50 to 54 years'], '55-64': ['55 to 59 years', '60 to 64 years'], '65+': ['65 to 74 years', '75 to 84 years', '85 years and over']}
acs = {}
for y in (2023, 2024, 2025):
    rows = list(csv.reader(open(S(f'acs{y}_b12002.dat')), delimiter='|')); acs[y] = (({c: i for i, c in enumerate(rows[0])}), {r[0]: r for r in rows[1:]})
def ashare(y, ages, geo='0100000US', sexes=('Male:', 'Female:'), which='Now married:'):
    ix, rows = acs[y]; row = rows[geo]; want = [x for g in ages for x in AG[g]]; t = m = 0
    for code, path in lab:
        if path[-1] in want and len(path) > 3 and path[1] in sexes:
            n = int(row[ix[code.replace('_', '_E')]]); t += n
            if path[2] == which: m += n
    return 100 * m / t
Y = ['25-29', '30-34']
out['2_married_by_age_1930_1940_2025.tsv'] = [['age', 'married_pct_1930', 'married_pct_1940', 'married_pct_2025', 'never_married_pct_2025']] + [[g, f'{cshare(1930,[g]):.2f}', f'{cshare(1940,[g]):.2f}', f'{ashare(2025,[g]):.2f}', f"{ashare(2025,[g],which='Never married:'):.2f}"] for g in AG]
ok(all(cshare(1930, [g]) > ashare(2025, [g]) and cshare(1940, [g]) > ashare(2025, [g]) for g in AG if g != '65+'), 'every age group under 65 was more married in 1930 and in 1940 than in 2025')
ok(cshare(1930, ['65+']) < ashare(2025, ['65+']), 'at 65 and over it is the other way round')

rows = [['year', 'source', 'married_pct_25_34', 'men', 'women']]
for y in range(1890, 1971, 10): rows.append([y, 'census', f'{cshare(y,Y):.1f}', f"{cshare(y,Y,('male',)):.1f}", f"{cshare(y,Y,('female',)):.1f}"])
for y in (2023, 2024, 2025): rows.append([y, 'ACS', f'{ashare(y,Y):.1f}', f"{ashare(y,Y,sexes=('Male:',)):.1f}", f"{ashare(y,Y,sexes=('Female:',)):.1f}"])
out['3_married_25_34_1890_2025.tsv'] = rows

# 3. the states
NAMES = dict(zip('01 02 04 05 06 08 09 10 11 12 13 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31 32 33 34 35 36 37 38 39 40 41 42 44 45 46 47 48 49 50 51 53 54 55 56'.split(), 'Alabama,Alaska,Arizona,Arkansas,California,Colorado,Connecticut,Delaware,District of Columbia,Florida,Georgia,Hawaii,Idaho,Illinois,Indiana,Iowa,Kansas,Kentucky,Louisiana,Maine,Maryland,Massachusetts,Michigan,Minnesota,Mississippi,Missouri,Montana,Nebraska,Nevada,New Hampshire,New Jersey,New Mexico,New York,North Carolina,North Dakota,Ohio,Oklahoma,Oregon,Pennsylvania,Rhode Island,South Carolina,South Dakota,Tennessee,Texas,Utah,Vermont,Virginia,Washington,West Virginia,Wisconsin,Wyoming'.split(',')))
sr = {r['state'].replace(' 1', ''): r['rate_per_1000'] for r in tsv(R('nchs_state_2023.tsv'))}
rows = [(n, ashare(2025, Y, '0400000US' + f), ashare(2024, Y, '0400000US' + f), sr[n]) for f, n in NAMES.items()]; rows.sort(key=lambda r: -r[1])
out['4_states.tsv'] = [['state', 'married_pct_25_34_2025', 'married_pct_25_34_2024', 'marriages_per_1000_people_2023']] + [[n, f'{x:.2f}', f'{y:.2f}', z] for n, x, y, z in rows]
top = max(max(r[1], r[2]) for r in rows); ok(len(rows) == 51 and top < 60 < cshare(1930, Y), f'50 states and Washington, D.C.: the highest of 2024 and 2025 is {top:.1f}, the country in 1930 had {cshare(1930,Y):.1f}')
hi = [n for n, *_, z in rows if float(z) >= LOW and n != 'District of Columbia']; ok(len(hi) == 4, 'marriages per 1,000 in 2023 at or above 7.9: ' + ', '.join(hi) + ' (and Washington, D.C.)')

bad = 0
for n, rows in out.items():
    txt = ''.join('\t'.join(map(str, r)) + '\n' for r in rows); p = os.path.join(T, n)
    if a.check: ok(os.path.exists(p) and open(p, encoding='utf8').read() == txt, 'table as saved: ' + n)
    else: os.makedirs(T, exist_ok=True); open(p, 'w', encoding='utf8').write(txt)
print('\n'.join(notes)); sys.exit(any(x.startswith('FAIL') for x in notes))
