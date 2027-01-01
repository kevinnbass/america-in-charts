#!/usr/bin/env python3
"""Babies born to unmarried mothers: makes the tables from sources/ and checks every number of the post.
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables and with the numbers in the post; exit 1 on any difference"""
import csv, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/sources/{n}', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t'))
def col(n, c, kind=float): return {int(r['year']): kind(r[c]) for r in tsv(n)}
CRS, KIDS, NEW, ALL = 'congress_research_1940_2013.tsv', 'childstats_1980_2023.tsv', 'unmarried_births_2023_2025.tsv', 'all_births_1960_2025.tsv'
YEARS = range(1940, 2026)
def share():
    s = col(KIDS, 'percent_of_births'); s.update(col(CRS, 'percent_of_births')); s.update(col(NEW, 'percent_of_births')); return dict(sorted(s.items()))
def married():
    """babies with a married mother since 1960: all births minus births to unmarried women; 2013 to 2022 by the printed percent (the 2013 count in the report to Congress is a preliminary one)"""
    a, u, s = col(ALL, 'births', int), col(CRS, 'births_to_unmarried_women', int), share(); u.pop(2013); u.update(col(NEW, 'births_to_unmarried_women', int))
    return {y: (a[y] - u[y], 'counted') if y in u else (round(a[y] * (1 - s[y] / 100), -3), 'from the printed percent') for y in a}
def tables():
    s, m, a = share(), married(), col(ALL, 'births', int)
    T = {'1_share_of_babies_born_to_unmarried_mothers_1940_2025.tsv': [['year', 'percent_of_births']] + [[y, f'{s[y]:.1f}'] for y in YEARS],
         '2_babies_with_a_married_mother_1960_2025.tsv': [['year', 'all_births', 'with_a_married_mother', 'how']] + [[y, a[y], int(m[y][0]), m[y][1]] for y in sorted(m)]}
    return {k: '\n'.join('\t'.join(map(str, x)) for x in v) + '\n' for k, v in T.items()}
def check():
    bad = []
    def ok(what, got, want): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x, True)
    s, m, a, u, k = share(), married(), col(ALL, 'births', int), col(CRS, 'births_to_unmarried_women', int), col(KIDS, 'percent_of_births'); u.pop(2013); u.update(col(NEW, 'births_to_unmarried_women', int))
    ok('every year from 1940 to 2025 is there', list(s), list(YEARS)); ok('1940, 1960, 2025', (s[1940], s[1960], s[2025]), (3.8, 5.3, 38.3))
    ok('1940 and 1960 are 1 in', (round(100 / s[1940]), round(a[1960] / u[1960])), (26, 19))
    ok('highest year', max((p, y) for y, p in s.items()), (41.0, 2009)); ok('1996', s[1996], 32.4); ok('1997 is level with 1996', s[1997], 32.4)
    ok('higher than 1996 in every year since 1998', all(s[y] > s[1996] for y in range(1998, 2026)), True); ok('never half', max(s.values()) < 50, True)
    ok('last year as low as 2025', max(y for y in s if s[y] <= 38.3 and y < 2025), 2005)
    ok('millions of babies with a married mother, 1960 and 2025', (round(m[1960][0] / 1e6, 1), round(m[2025][0] / 1e6, 1)), (4.0, 2.2)); ok('  to the unit', (int(m[1960][0]), int(m[2025][0])), (4033550, 2227732))
    ok('  highest and lowest year since 1960', (max(m, key=lambda y: m[y][0]), min(m, key=lambda y: m[y][0])), (1960, 2020))
    ok('second count: number divided by all births gives the printed percent, 1960 to 2012 and 2023 to 2025, widest gap under 0.06', max(abs(100 * u[y] / a[y] - s[y]) for y in u if y >= 1960) < .06, True)
    c = col(CRS, 'percent_of_births'); ok('two printed tables agree in all 34 shared years', [y for y in k if y in c and k[y] != c[y]], [])
    h = col('historical_statistics_1940_1970.tsv', 'births_to_unmarried_women_thousands', int); ok('third table, 1950 to 1970, same thousands', [y for y in h if abs(h[y] - u[y] / 1000) > .51], [])
    g = {r['age_of_mother']: int(r['births_to_unmarried_women']) for r in tsv('unmarried_births_by_age_2025.tsv')}; ok('2025 by age adds up', sum(g.values()), u[2025]); ok('2025, percent with a mother of 20 or older', round(100 * (1 - (g['under 15'] + g['15-19']) / u[2025])), 92)
    b = tsv('births_by_union_bowling_green.tsv')[-1]; x, y = int(b['percent_of_births_mother_cohabiting']), int(b['percent_of_births_mother_single']); ok('2014 to 2018, of 10 unmarried mothers, lived with a partner', round(10 * x / (x + y)), 6)
    f = {r['at_the_birth']: r for r in tsv('unmarried_parents_after_five_years.tsv')}; ok('lived together at the birth, not together after five years', f['living together']['not_together_percent'], '45')
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
