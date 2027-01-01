#!/usr/bin/env python3
"""How many years less men live than women, 1900 to 2025: makes the table from sources/ and checks every number of the post.
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables and with the numbers in the post; exit 1 on any difference"""
import csv, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def rows(n, d='\t'):
    with open(f'{ROOT}/sources/{n}', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter=d))
def r1(x): return int(float(x) * 10 + 0.5) / 10
M, W, SRC = {}, {}, {}
for r in rows('cdc_w9j2_ggv5_1900_2018_men_and_women.csv', ','):
    y = int(r['year']); (M if r['sex'] == 'Male' else W)[y] = float(r['average_life_expectancy']); SRC[y] = 'CDC dataset w9j2-ggv5'
for r in rows('life_expectancy_2019_2025.tsv'):
    y = int(r['year']); M[y], W[y], SRC[y] = r1(r['men']), r1(r['women']), r['source']
YEARS = sorted(M); GAP = {y: round(W[y] - M[y], 1) for y in YEARS}
def tables():
    T = {'1_every_year_1900_2025.tsv': [['year', 'men', 'women', 'men_live_less_years', 'source']] + [[y, f'{M[y]:.1f}', f'{W[y]:.1f}', f'{GAP[y]:.1f}', SRC[y]] for y in YEARS]}
    T['2_years_gained.tsv'] = [['from', 'to', 'men_gained', 'women_gained', 'gap_at_start', 'gap_at_end']] + [[a, b, f'{M[b]-M[a]:.1f}', f'{W[b]-W[a]:.1f}', GAP[a], GAP[b]] for a, b in ((1900, 1979), (1979, 2010), (2010, 2021), (2010, 2025), (2021, 2025))]
    return {k: '\n'.join('\t'.join(map(str, x)) for x in v) + '\n' for k, v in T.items()}
def check():
    bad = []
    def ok(what, got, want): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x, True)
    ok('every year from 1900 to 2025, men and women', (YEARS == list(range(1900, 2026)), sorted(W) == YEARS), (True, True))
    ok('gap in 1900, 1920, 1933, 1979, 2010, 2021, 2024, 2025', [GAP[y] for y in (1900, 1920, 1933, 1979, 2010, 2021, 2024, 2025)], [2.0, 1.0, 3.4, 7.8, 4.8, 5.8, 4.9, 5.0])
    ok('2025, men and women', (M[2025], W[2025]), (76.8, 81.8)); ok('widest gap and its years', (max(GAP.values()), [y for y in YEARS if GAP[y] == max(GAP.values())]), (7.8, [1975, 1979])); ok('smallest gap and its year', min((GAP[y], y) for y in YEARS), (1.0, 1920))
    ok('1979 to 2010, men and women gained', (round(M[2010] - M[1979], 1), round(W[2010] - W[1979], 1)), (6.2, 3.2)); ok('2010 to 2025, men and women gained', (round(M[2025] - M[2010], 1), round(W[2025] - W[2010], 1)), (0.6, 0.8))
    L = [GAP[y] for y in YEARS if y > 2010]; ok('2011 to 2025, smallest and largest gap', (min(L), max(L)), (4.8, 5.8)); ok('year of the largest gap after 2010', [y for y in YEARS if y > 2010 and GAP[y] == max(L)], [2021])
    ok('2025 is the highest year for men and for women', (all(M[y] < M[2025] for y in YEARS[:-1]), all(W[y] < W[2025] for y in YEARS[:-1])), (True, True)); ok('women live longer in every year', min(GAP.values()) > 0, True)
    for r in rows('life_tables_2010_2018_for_comparison.tsv'): ok('life table of ' + r['year'] + ' gives the same tenths', (r1(r['men']), r1(r['women'])), (M[int(r['year'])], W[int(r['year'])]))
    h = {int(r['year']): float(r['women_minus_men_years']) for r in rows('human_mortality_database_gap_1933_2023.tsv')}; ok('second series, 1946 to 2022: never more than 0.3 away', max(abs(h[y] - GAP[y]) for y in range(1946, 2023)) < 0.3, True); ok('second series, 2010 and 2021', (round(h[2010], 1), round(h[2021], 1)), (4.8, 5.7))
    o = {(r['year'], r['sex']): float(r['deaths_per_100000_adjusted_for_age']) for r in rows('overdose_death_rates_by_sex.tsv')}; ok('overdose deaths 2022, men and women', (o['2022', 'men'], o['2022', 'women']), (45.6, 19.4)); ok('more than twice the rate', o['2022', 'men'] > 2 * o['2022', 'women'], True)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
