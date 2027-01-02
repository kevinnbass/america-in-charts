#!/usr/bin/env python3
"""Toolmakers and bricklayers, 1970 to 2025: makes the tables from the rows in sources/ (Python 3 alone).
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables, the page and the numbers of the cards; exit 1 on any difference"""
import csv, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def rows(n):
    with open(f'{ROOT}/sources/{n}', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t'))
JOBS = ('toolmakers', 'bricklayers'); R80, R70, R90, ACS, P10, P24 = (rows(n) for n in ('census_1980_table_323_rows.tsv', 'census_1970_rows.tsv', 'census_1990_2000_rows.tsv', 'acs_2021_2025_rows.tsv', 'acs_2010_person_file_sums.tsv', 'acs_2024_person_file_toolmakers_men.tsv'))
AGES = [k for k in R70[0] if k[0].isdigit()]; POP = {int(r['year']): int(r['people']) for r in rows('population_rows.tsv')}; BRICK = {int(r['year']): r for r in rows('new_houses_brick_rows.tsv')}
def region(job, col): return sum(int(r[col]) for r in R80 if r['job'] == job)
def old(job, year, sex): return sum(int(r[sex]) for r in R90 if r['job'] == job and int(r['year']) == year and r[sex])
def acs(job, year, t='B24115'): r, = [r for r in ACS if r['job'] == job and r['year'] == str(year) and r['table'] == t]; return int(r['estimate']), int(r['margin_90'])
def margin(x, reps): return 1.645 * (4 / 80 * sum((r - x) ** 2 for r in reps)) ** .5
def p10(job, sexes=('men',)):
    w = [sum(int(r['weight' + s]) for r in P10 if r['job'] == job and r['sex'] in sexes) for s in [''] + [str(i) for i in range(1, 81)]]; return w[0], round(margin(w[0], w[1:]))
def ages(s=''):
    """men at work as toolmakers in 2024: all, under 30, 55 and older, the middle age"""
    d = {}
    for r in P24: d[int(r['age'])] = d.get(int(r['age']), 0) + int(r['weight' + s])
    t = sum(d.values()); c = 0
    for a in sorted(d):
        if c + d[a] >= t / 2: break
        c += d[a]
    return t, sum(w for x, w in d.items() if x < 30), sum(w for x, w in d.items() if x >= 55), a + (t / 2 - c) / d[a]
def ages_margin(): a = ages(); z = [ages(str(i)) for i in range(1, 81)]; return [margin(a[k], [q[k] for q in z]) for k in range(4)]
def young(job='toolmakers'): r, = [r for r in R70 if r['job'] == job]; return sum(int(r[a]) for a in AGES[:4])
def series(job):
    """year, men, 90 percent margin, who is counted, source"""
    o = [(1970, region(job, 'emp70_m'), '', 'men at work', '1980 Census, table 323'), (1980, region(job, 'emp80_m'), '', 'men at work', '1980 Census, table 323'),
         (1990, old(job, 1990, 'men'), '', 'men at work or looking for work', '1990 Census, CP-S-1-1, table 1'), (2010, *p10(job), 'men at work', 'American Community Survey, person file')]
    return o + [(y, *acs(job, y), 'men at work', 'American Community Survey, table B24115') for y in range(2021, 2026)]
def everybody(job, year): return region(job, 'emp70_m') + region(job, 'emp70_f') if year == 1970 else acs(job, 2025, 'B24114')[0]
def per(year): return round(POP[year] / everybody('bricklayers', year))
def tables():
    T = {f'{i}_{j}_men_1970_2025.tsv': [['year', 'men', 'margin_90', 'who_is_counted', 'source']] + [list(r) for r in series(j)] for i, j in enumerate(JOBS, 1)}
    a, m = ages(), ages_margin(); r, = [r for r in R70 if r['job'] == 'toolmakers']
    T['3_toolmakers_by_age.tsv'] = [['year', 'who_is_counted', 'men', 'under_30', '55_and_older', 'middle_age'], [1970, 'men at work or looking for work', r['men'], young(), sum(int(r[x]) for x in AGES[9:]), r['median_age_men']], [2024, 'men at work', *a[:3], f'{a[3]:.1f}'], ['margin_90_of_2024', '', *[round(x) for x in m[:3]], f'{m[3]:.1f}']]
    T['4_bricklayers_and_people.tsv'] = [['year', 'bricklayers_at_work', 'people', 'people_for_each_bricklayer', 'new_houses_with_brick_outside_percent']] + [[y, everybody('bricklayers', y), POP[y], per(y), BRICK[b]['brick_percent'] + (' (1973)' if y == 1970 else '')] for y, b in ((1970, 1973), (2025, 2025))]
    T['5_neighbour_jobs_2025.tsv'] = [['job', 'men_at_work', 'margin_90', 'women_at_work']] + [[j, *acs(j, 2025), acs(j, 2025, 'B24116')[0]] for j in ('toolmakers', 'machinists', 'cnc_operators_and_programmers', 'bricklayers')]
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in T.items()}
def page_rows():
    return [f'| {a[0]} | {a[1]:,}{"*" if a[0] == 1990 else ""} | {format(a[2], ",") if a[2] else ""} | {b[1]:,}{"*" if a[0] == 1990 else ""} | {format(b[2], ",") if b[2] else ""} |' for a, b in zip(series(JOBS[0]), series(JOBS[1]))]
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    with open(f'{ROOT}/README.md', encoding='utf-8') as f: page = f.read()
    ok('rows of the table on the page', [l for l in page.splitlines() if l.startswith(('| 19', '| 20'))] == page_rows())
    t = {r[0]: r[1] for r in series('toolmakers')}; b = {r[0]: r[1] for r in series('bricklayers')}; a = ages()
    ok('toolmakers, men at work', [t[y] for y in (1970, 1980, 1990, 2010, 2025)], [194851, 184253, 141769, 55559, 47549])
    ok('three of four gone, percent', round(100 - 100 * t[2025] / t[1970], 1), 75.6)
    ok('the other 1970 count, men at work or looking for work, percent gone', round(100 - 100 * t[2025] / int(R70[0]['men']), 1), 76.7)
    ok('1970: ages add up to all men', [sum(int(r[x]) for x in AGES) == int(r['men']) for r in R70], [True, True])
    ok('1970: toolmakers under 30', young(), 48224)
    ok('2024: men in the sample, under 30, 55 and older, middle age', [len(P24), a[1], a[2], round(a[3], 1)], [501, 5861, 18437, 52.2])
    ok('men and women add up in the survey', all(acs(j, y, 'B24115')[0] + acs(j, y, 'B24116')[0] == acs(j, y, 'B24114')[0] for j in ('toolmakers', 'bricklayers', 'machinists', 'cnc_operators_and_programmers') for y in range(2021, 2026)))
    ok('bricklayers at work, 1970 and 2025', [everybody('bricklayers', y) for y in (1970, 2025)], [163608, 107062])
    ok('people for each bricklayer', [per(1970), per(2025)], [1242, 3192])
    ok('more people', POP[2025] - POP[1970], 138572933)
    ok('bricklayers, men', [b[y] for y in (1970, 1980, 1990, 2010, 2025)], [161456, 164102, 195165, 136115, 105613])
    ok('figures on the card, 2,000 men each', [round(t[y] / 2000) for y in (1970, 2025)], [97, 24])
    for s in ('48,224', '5,861', '18,437', '52.2', '43.1', '163,608', '107,062', '1,242', '3,192', '121,748', '212,212', '203,655', '76.7%', '75.6%', '71,172', '323,876', '170,000', '56,700'): ok('on the page: ' + s, s in page)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
