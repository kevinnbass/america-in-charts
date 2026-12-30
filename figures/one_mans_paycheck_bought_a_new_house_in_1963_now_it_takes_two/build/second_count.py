#!/usr/bin/env python3
"""second_count.py: every number of the texts and cards a second time, by another table or another way. Exit 1 when one differs."""
import csv, os, re, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H); sys.dont_write_bytecode = True
from xlsx_read import sheets
S = os.path.join(H, 'src', ''); T = os.path.join(H, '..', 'tables', ''); bad = 0
def ok(what, a, b, tol):
    global bad; good = abs(a - b) <= tol; bad += not good; print('ok  ' if good else 'DIFF', what, '|', round(a, 3), 'against', round(b, 3))
rows = lambda f: {r[k]: r for r in csv.DictReader(open(T + f), delimiter='\t') for k in [list(r)[0]]}
t1, t2, t3, t4 = (rows(f) for f in ('1_years_of_pay_1963_2025.tsv', '2_monthly_payment_1971_2025.tsv', '3_states_1960_2025.tsv', '4_other_measures.tsv'))
# 1. prices: the older file of the Bureau (to 2023) and this month's release
old = {r['year']: int(r['median_price']) for r in csv.DictReader(open(S + 'usprice_annual_older_copy.tsv'), delimiter='\t')}
diff = [y for y in old if old[y] != int(t1[y]['median_price_new_house'])]; print('years in both price files', len(old), 'that differ', diff)
ok('price 1963', int(t1['1963']['median_price_new_house']), old['1963'], 0); ok('price 1971', int(t1['1971']['median_price_new_house']), old['1971'], 0); ok('price 1981', int(t1['1981']['median_price_new_house']), old['1981'], 0)
for r in sheets(S + 'newressales.xlsx')['Table 1 - Sold and For Sale']:
    if r and isinstance(r[0], str) and r[0].startswith('2025 Annual'): ok('price 2025, release of Dec. 23, 2026', int(t1['2025']['median_price_new_house']), r[12], 0)
# 2. pay: Table P-38 prints 2025 dollars too; the two columns must give one deflator for men and women; P-43 (both sexes) must lie between them
p38 = {int(m[0]): r for r in list(sheets(S + 'p38ar.xlsx').values())[0] if r and r[0] for m in [re.findall(r'^\d{4}', str(r[0]))] if m and isinstance(r[2], float)}
for y in (1963, 1971, 1981): ok(f'deflator {y}, men and women', p38[y][3] / p38[y][2], p38[y][6] / p38[y][5], .03)
sec = None
for r in list(sheets(S + 'p43ar.xlsx').values())[0]:
    if r and r[0] == 'Worked Full-Time, Year-Round': sec = 1
    if sec and r and str(r[0]).startswith('2025'): both = r[2]; n = r[1]; break
assert p38[2025][5] < both < p38[2025][2]; ok('workers full time 2025 in thousands, men + women against P-43', p38[2025][1] + p38[2025][4], n, 100); print('     both sexes 2025', both, '-> years', round(417400 / both, 2))
# 3. years of pay by hand
ok('one man 1963', 3.0, 18000 / 5980, .05); ok('one man 2025', 5.8, 417400 / 72380, .05); ok('two 2025', 3.1, 417400 / (72380 + 60760), .05)
# 4. payment: a loan paid off month by month must end at zero
for y, rate, share in (('1971', None, 18), ('1981', None, 46), ('2025', None, 35)):
    w = [r[1] for r in list(sheets(S + 'pmms_weekly.xlsx').values())[0] if r and isinstance(r[0], float) and r[0] > 20000 and len(r) > 1 and isinstance(r[1], float) and int((r[0] - 1) / 365.25) + 1900 == int(y)]
    rate = sum(w) / len(w); ok(f'rate {y} ({len(w)} weeks)', float(t2[y]['mortgage_rate_30_year']), rate, .02)
    p = int(t1[y]['median_price_new_house']) * .8; lo, hi = 0, p
    for _ in range(60):
        m = (lo + hi) / 2; b = p
        for _ in range(360): b += b * rate / 1200 - m
        lo, hi = (m, hi) if b > 0 else (lo, m)
    ok(f'payment {y}', int(t2[y]['monthly_payment_20_percent_down']), m, 1); ok(f'percent of a man\'s pay {y}', share, 1200 * m / p38[int(y)][2], .5)
    ok(f'percent of both pays {y}', float(t2[y]['percent_of_both_pays']), 1200 * m / (p38[int(y)][2] + p38[int(y)][5]), .1)
# 5. states: counted again from the printed table
s = {k: r for k, r in t3.items() if k not in ('United States', 'D.C.')}
up = [k for k, r in s.items() if int(r['median_home_value_2025']) * int(r['median_family_income_1959']) > int(r['median_home_value_1960']) * int(r['median_family_income_2025'])]
ok('states', len(s), 50, 0); ok('states up', len(up), 49, 0); print('     not up:', sorted(set(s) - set(up)))
u = t3['United States']; ok('U.S. 1960', 2.1, 11900 / 5660, .05); ok('U.S. 2025', 3.5, int(u['median_home_value_2025']) / int(u['median_family_income_2025']), .05)
# 6. same houses: first against last printed quarter
q = [float(r[3]) for r in csv.reader(open(S + 'hpi_at_us_and_census.csv')) if r[0] == 'USA' and r[1] in ('1975', '2025')]
a, b = sum(q[:4]) / 4, sum(q[4:8]) / 4; ok('same houses 1975 to 2025, times', 11.5, b / a, .05); ok('man\'s pay 1975 to 2025, times', 5.7, p38[2025][2] / p38[1975][2], .05); print('     last quarter against first:', round(q[7] / q[0], 2))
print('sq ft', t4['1978']['median_square_feet_new_house'], t4['2025']['median_square_feet_new_house'])
print('ALL OK' if not bad else f'{bad} DIFFER'); sys.exit(bool(bad))
