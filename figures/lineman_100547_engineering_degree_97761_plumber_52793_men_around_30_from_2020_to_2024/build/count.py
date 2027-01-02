#!/usr/bin/env python3
"""What men around 30 earn by degree and trade, from the small files in sources/ (Python 3 alone, a few seconds).
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables, the page and the cards' numbers; exit 1 on any difference
  python3 build/count.py --rows    prints the rows of the page"""
import csv, gzip, hashlib, os, sys
from collections import defaultdict
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); SRC = f'{ROOT}/sources'
ADJ = {2020: 1.222017, 2021: 1.193241, 2022: 1.117193, 2023: 1.049470, 2024: 1.015250}   # the Bureau's factors to dollars of 2024
NAME = {'lineman': "Lineman, no bachelor's", 'software_developer_no_bachelors': "Software developer, no bachelor's", 'any_engineering_degree': "Bachelor's in engineering, all kinds", 'mechanical_engineering_degree': "Bachelor's in mechanical engineering", 'elevator_mechanic': "Elevator mechanic, no bachelor's",
        'bachelors_or_higher': "Bachelor's or higher, any subject", 'bachelors': "Bachelor's only, any subject", 'firefighter': "Firefighter, no bachelor's", 'electrician': "Electrician, no bachelor's", 'heating_and_air_mechanic': "Heating and air mechanic, no bachelor's", 'plumber': "Plumber or pipefitter, no bachelor's",
        'welder': "Welder, no bachelor's", 'truck_driver': "Truck driver, no bachelor's", 'carpenter': "Carpenter, no bachelor's", 'high_school_only': 'High school only, any job', 'roofer': "Roofer, no bachelor's",
        'nurse_woman': "Registered nurse, no bachelor's", 'bachelors_woman': "Bachelor's only, any subject", 'high_school_only_woman': 'High school only, any job'}
WOMEN = ('nurse_woman', 'bachelors_woman', 'high_school_only_woman'); MEN = [k for k in NAME if k not in WOMEN]; FOUR = ('lineman', 'any_engineering_degree', 'bachelors', 'plumber')
def rows(name):
    with (gzip.open if name.endswith('.gz') else open)(f'{SRC}/{name}', 'rt', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t'))
D = defaultdict(list)
for r in rows('men_and_women_28_to_32_full_time.tsv.gz'): D[r['group']].append((int(r['earnings_as_printed']) * ADJ[int(r['year'])], int(r['weight']), int(r['people_asked']), r['usual_hours'], int(r['year'])))
A = defaultdict(list)
for r in rows('men_by_age_full_time.tsv.gz'): A[r['age'], r['group']].append((int(r['earnings_2024_dollars']), int(r['weight']), int(r['people_asked'])))
REP = {(r['group'], r['usual_hours']): [int(r['median'])] + [int(r[f'r{i}']) for i in range(1, 81)] for r in rows('replicate_medians_28_to_32.tsv')}
AGES = list(dict.fromkeys(a for a, _ in A)); ALL = {r['job']: int(r['workers_yearly_average_2020_2024']) for r in rows('all_workers.tsv')}
def point(v, q=.5):
    v = sorted(v); t, c = sum(x[1] for x in v), 0
    for x in v:
        c += x[1]
        if c >= q * t: return round(x[0])
def asked(v): return sum(x[2] for x in v)
def people(v): return sum(x[1] for x in v)
def part(v, f): return 100 * sum(x[1] for x in v if f(x)) / people(v)
def margin(g, h='all'): m, *r = REP[g, h]; return round(1.645 * (4 / 80 * sum((x - m) ** 2 for x in r)) ** .5)   # the Bureau's formula for 80 replicate weights, 90 percent
def short(g): return [x for x in D[g] if x[3] == '35-44']
def line(g): v = D[g]; return [NAME[g], point(v), margin(g), point(v, .25), point(v, .75), point(short(g)), margin(g, '35-44'), f"{part(v, lambda x: x[3] == '50+'):.0f}", asked(v)]
def by_age(g): return [(a, point(A[a, g]), asked(A[a, g])) for a in AGES]
MEN.sort(key=lambda g: -point(D[g])); MONEY = {r['what']: int(r['dollars']) for r in rows('money_2024.tsv')}
def tables():
    h = ['who', 'median_2024_dollars', 'margin_90', 'lower_quarter', 'upper_quarter', 'median_at_35_to_44_hours', 'margin_90_at_35_to_44_hours', 'percent_50_hours_or_more', 'people_asked']
    T = {'1_men_28_to_32_full_time_2020_2024.tsv': [h] + [line(g) for g in MEN], '2_women_28_to_32_full_time_2020_2024.tsv': [h] + [line(g) for g in WOMEN],
         '3_men_by_age_2020_2024.tsv': [['age'] + [f'{g}_{k}' for g in FOUR for k in ('median', 'asked')]] + [[a] + [x for g in FOUR for x in (point(A[a, g]), asked(A[a, g]))] for a in AGES],
         '4_men_28_to_32_year_by_year.tsv': [['year'] + [f'{g}_{k}' for g in FOUR for k in ('median_2024_dollars', 'asked')]] + [[y] + [x for g in FOUR for v in [[z for z in D[g] if z[4] == y]] for x in (point(v), asked(v))] for y in ADJ]}
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in T.items()}
d = lambda v: f'${v:,}'
def page_rows():
    pay = lambda G: [f'| {n} | {d(m)} | {e:,} | {d(a)} | {d(b)} | {d(s)} | {p}% | {k:,} |' for g in G for n, m, e, a, b, s, _, p, k in [line(g)]]
    o = pay(MEN) + ['| ' + a.replace('-', ' to ') + ' | ' + ' | '.join(d(point(A[a, g])) for g in FOUR) + ' |' for a in AGES]
    return o + pay(WOMEN) + [f'| {y} | ' + ' | '.join(d(point([z for z in D[g] if z[4] == y])) for g in FOUR) + f" | {asked([z for z in D['lineman'] if z[4] == y])} |" for y in ADJ]
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, '' if got == want else f'{got}, wanted {want}'); got == want or bad.append(what)
    for s in rows('../sources.tsv'):
        if s['sha256_of_the_file_here'] and s['file_here']:
            with open(f"{SRC}/{s['file_here']}", 'rb') as f: ok('file ' + s['file_here'], hashlib.sha256(f.read()).hexdigest(), s['sha256_of_the_file_here'])
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    with open(f'{ROOT}/README.md', encoding='utf-8') as f: page = f.read().splitlines()
    want = page_rows(); ok('rows on the page, in order', [l for l in page if l in set(want)], want); ok('number of rows with dollars on the page', sum(l.startswith('| ') and '$' in l for l in page), len(want))
    m = {g: point(D[g]) for g in D}; ok('the page\'s and the cards\' medians', [m[g] for g in ('lineman', 'any_engineering_degree', 'mechanical_engineering_degree', 'bachelors', 'electrician', 'plumber', 'high_school_only', 'nurse_woman')], [100547, 97761, 97601, 78204, 58657, 52793, 46387, 65991])
    ok('medians agree with the first column of the replicate file', all(REP[g, 'all'][0] == m[g] and REP[g, '35-44'][0] == point(short(g)) for g in D)); ok('35 to 44 hours: lineman, engineering, bachelor\'s, plumber', [point(short(g)) for g in FOUR], [85541, 94452, 73321, 50762])
    ok('lineman ahead of the typical bachelor\'s by', m['lineman'] - m['bachelors'], 22343); ok('50 hours or more: lineman, engineering, bachelor\'s', [round(part(D[g], lambda x: x[3] == '50+')) for g in ('lineman', 'any_engineering_degree', 'bachelors')], [34, 20, 21])
    ok('bachelor\'s men below the lineman, below the plumber, in 100', [round(part(D['bachelors'], lambda x: x[0] < m[g])) for g in ('lineman', 'plumber')], [68, 24])
    ok('around age 40: lineman, bachelor\'s', [point(A['38-42', g]) for g in ('lineman', 'bachelors')], [101525, 101525]); ok('both files agree at 28 to 32', all(abs(point(A['28-32', g]) - m[g]) <= 1 for g in FOUR))
    ok('linemen and plumbers in the country, 2020 to 2024', (ALL['linemen'], ALL['plumbers']), (133679, 615528)); ok('linemen of 28 to 32 in the sample, and for how many they stand', (asked(D['lineman']), people(D['lineman'])), (822, 17583))
    ok('money for 2024', list(MONEY.values()), [29274000000, 285000000]); ok('dollars in Pell Grants for each dollar', round(MONEY['Pell Grants, total funding for fiscal 2024'] / 285e6), 103); V = rows('votes_h_r_2882_march_2024.tsv'); ok('votes', [sum(int(r['yes']) for r in V if r['chamber'] == c) for c in ('House', 'Senate')], [286, 74])
    print('ALL OK' if not bad else f'{len(bad)} BAD'); sys.exit(bool(bad))
if __name__ == '__main__':
    if '--check' in sys.argv: check()
    if '--rows' in sys.argv: print('\n'.join(page_rows())); sys.exit()
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
