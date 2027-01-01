#!/usr/bin/env python3
"""Births pushed up and fallen again: makes the tables from sources/ and checks the numbers of the post.
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables and with the numbers in the post; exit 1 on any difference"""
import csv, html, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def read(n):
    with open(f'{ROOT}/sources/{n}', 'rb') as f: b = f.read()
    try: return b.decode('utf-8')
    except UnicodeDecodeError: return b.decode('cp1250', 'replace')  # the Hungarian office's older pages
def cells(n): return [[re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', c))).strip() for c in re.findall(r'<t[dh].*?</t[dh]>', r, re.S)] for r in re.findall(r'<tr.*?</tr>', read(n), re.S)]
num = lambda s: int(s.replace(',', ''))
HU = {int(r[0]): (num(r[1]), float(r[3].split()[0])) for r in cells('ksh_table_22_1_1_6.html') if r and re.fullmatch(r'\d{4}', r[0])}
HU11 = {int(r[0]): (num(r[4]), float(r[6])) for r in cells('ksh_table_22_2_1_1_monthly.html') if len(r) > 6 and r[1].startswith('January') and r[1].endswith('November') and r[4].count(',') == 1}
AGE = {int(r[0]): [float(x) for x in r[1:8]] for r in cells('ksh_table_22_1_1_8_by_age.html') if r and re.fullmatch(r'\d{4}', r[0])}
_l = [l.split('\t') for l in read('eurostat_births_romania.tsv').splitlines()]
RO = {int(y): int(v.split()[0]) for y, v in zip(_l[0][1:], _l[1][1:]) if v.strip() != ':'}
UN = {}
for r in csv.DictReader(read('un_wpp2024_six_countries.tsv').splitlines(), delimiter='\t'): UN.setdefault(r['ISO3_code'], {})[int(r['Time'])] = (float(r['Births_thousands']) * 1000, float(r['TFR']), float(r['NRR']))
TEN = (('France', 'FRA', 1993, 'parental allowance extended to second births, 1994'), ('Australia', 'AUS', 2003, 'baby bonus, 2004'), ('Russia', 'RUS', 2006, 'maternity capital, 2007'))
GFR = {int(r[0]): float(r[8]) for r in cells('ksh_table_22_1_1_8_by_age.html') if r and re.fullmatch(r'\d{4}', r[0])}  # births per 1,000 women aged 15 to 49
women = lambda y: 1000 * HU[y][0] / GFR[y]  # women aged 15 to 49, worked out from births and that rate
def above(c, b): return sum(UN[c][y][0] > UN[c][b][0] and UN[c][y][1] > UN[c][b][1] for y in range(b + 1, b + 11))
def tables():
    T = {'1_hungary_1990_2025.tsv': [['year', 'live_births', 'children_per_woman_at_the_rates_of_the_year']] + [[y, *(HU[y][0], f'{HU[y][1]:.2f}')] for y in range(1990, 2026)],
         '2_iran_2000_2023.tsv': [['year', 'births_estimate', 'children_per_woman_at_the_rates_of_the_year', 'daughters_per_newborn_girl']] + [[y, round(UN['IRN'][y][0]), f"{UN['IRN'][y][1]:.2f}", f"{UN['IRN'][y][2]:.3f}"] for y in range(2000, 2024)],
         '3_romania_1960_1995.tsv': [['year', 'live_births_eurostat', 'births_un_estimate', 'children_per_woman_un', 'daughters_per_newborn_girl_un']] + [[y, RO[y], round(UN['ROU'][y][0]), f"{UN['ROU'][y][1]:.2f}", f"{UN['ROU'][y][2]:.3f}"] for y in range(1960, 1996)],
         '4_ten_years_after_a_new_benefit.tsv': [['country', 'measure', 'year_before', 'children_per_woman_year_before', 'children_per_woman_tenth_year', 'years_of_ten_with_more_births_and_a_higher_rate', 'years_of_ten_at_replacement', 'children_per_woman_2023']] + [[n, m, b, f'{UN[c][b][1]:.2f}', f'{UN[c][b + 10][1]:.2f}', above(c, b), sum(UN[c][y][2] >= 1 for y in range(b + 1, b + 11)), f'{UN[c][2023][1]:.2f}'] for n, c, b, m in TEN],
         '5_hungary_births_per_1000_women_by_age.tsv': [['year', '15-19', '20-24', '25-29', '30-34', '35-39', '40-44', '45-49']] + [[y, *AGE[y]] for y in range(2010, 2026)]}
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in T.items()}
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    ok('Hungary, children per woman, 2010, 2021, 2025', [HU[y][1] for y in (2010, 2021, 2025)], [1.25, 1.61, 1.31])
    ok('Hungary, live births, 2010, 2021, 2025', [HU[y][0] for y in (2010, 2021, 2025)], [90335, 93039, 72017])
    ok('Hungary 2021 is the top since 2010', max(range(2010, 2026), key=lambda y: HU[y][1]), 2021); ok('share of the rise that is gone by 2025, percent', round(100 * (HU[2021][1] - HU[2025][1]) / (HU[2021][1] - HU[2010][1])), 83)
    ok('Hungary stood at 1.31 in 2007, too', HU[2007][1], 1.31)
    ok('Hungary, January to November, 2025 and 2026', (HU11[2025], HU11[2026]), ((65992, 1.31), (63723, 1.28))); ok('fewer births, percent', f'{100 - 100 * HU11[2026][0] / HU11[2025][0]:.1f}', '3.4')
    ok('the release of Dec. 18, 2026 prints the same', '63,723' in read('ksh_release_november_2026.html')); ok('the rate fell in every age group from 15 to 44, 2021 to 2025', all(a > b for a, b in zip(AGE[2021][:6], AGE[2025][:6])))
    sums = [round(5 * sum(AGE[y]) / 1000, 2) for y in (2010, 2021, 2025)]; ok('second way: the rates by age add up to the children per woman, within 0.01', all(abs(s - HU[y][1]) < .0151 for s, y in zip(sums, (2010, 2021, 2025))))
    ok('Hungary has fewer women aged 15 to 49: 2010, 2021, 2025, in millions (births divided by births per 1,000 women)', [f'{women(y) / 1e6:.2f}' for y in (2010, 2021, 2025)], ['2.38', '2.15', '2.05'])
    I = UN['IRN']; ok('Iran, children per woman, 2020, 2021', [f'{I[y][1]:.2f}' for y in (2020, 2021)], ['1.70', '1.71']); ok('Iran, children per woman, 2009, 2014, 2016, 2023', [f'{I[y][1]:.2f}' for y in (2009, 2014, 2016, 2023)], ['1.74', '1.98', '2.05', '1.70']); ok('Iran: 2009 is the low before, 2016 the top after', (min(range(1999, 2017), key=lambda y: I[y][1]), max(range(2009, 2024), key=lambda y: I[y][1])), (2009, 2016)); ok('Iran: 2023 lower than 2009', I[2023][1] < I[2009][1]); ok('Iran: below replacement even in 2016', I[2016][2] < 1)
    ok('Romania, births, 1966, 1967, 1983, 1989, 1991', [RO[y] for y in (1966, 1967, 1983, 1989, 1991)], [273678, 527764, 321498, 369544, 275275]); ok('times', f'{RO[1967] / RO[1966]:.2f}', '1.93')
    ok('Romania: lowest year under the ban, highest year after it', (min(range(1967, 1990), key=RO.get), max(range(1984, 1990), key=RO.get), RO[1987]), (1983, 1987, 383199)); ok('fall from 1967 to 1983, percent', round(100 - 100 * RO[1983] / RO[1967]), 39)
    R = UN['ROU']; ok('Romania at or above one daughter per newborn girl', [y for y in range(1966, 1992) if R[y][2] >= 1], [*range(1967, 1983), *range(1984, 1990)]); ok('1967 to 1982, years', len(range(1967, 1983)), 16); ok('largest gap between Eurostat and the UN estimate, 1960 to 1995, percent', f'{max(abs(100 * RO[y] / R[y][0] - 100) for y in range(1960, 1996)):.1f}', '5.1'); ok('the UN estimate has the same jump, times', f'{R[1967][0] / R[1966][0]:.2f}', '1.93')
    for n, c, b, m in TEN: ok(f'{n}: years of the ten after {b} with more births and a higher rate', above(c, b), 10); ok(f'{n}: years of those at replacement', sum(UN[c][y][2] >= 1 for y in range(b + 1, b + 11)), 0)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
