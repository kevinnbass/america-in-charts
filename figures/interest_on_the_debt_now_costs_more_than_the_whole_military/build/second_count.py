#!/usr/bin/env python3
"""second_count.py: every number of the texts and the picture a second time, from another table or by another sum. Exit 1 when one differs."""
import csv, json, os, re, subprocess, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H); sys.dont_write_bytecode = True
from xlsx_read import sheets
S = os.path.join(H, 'src', ''); T = os.path.join(H, '..', 'tables', ''); bad = 0; out = []
def ok(what, a, b, tol=0):
    global bad; g = abs(a - b) <= tol; bad += not g; out.append((what, round(a, 3), round(b, 3), 'ok' if g else 'DIFFERENT')); print('ok  ' if g else 'DIFF', what, '|', round(a, 3), 'against', round(b, 3))
rows = lambda f: {r[k]: r for r in csv.DictReader(open(T + f), delimiter='\t') for k in [list(r)[0]]}
t1, t2, t3, t4, t5, t6 = (rows(f) for f in sorted(os.listdir(T)) if f[0] in '123456')
F = float
# 1. fiscal 2026: the sum of the twelve monthly statements against the final one, and the printed statement (PDF)
mon = {'National Defense': 0, 'Net Interest': 0}
for r in json.load(open(S + 'mts_table_9.json'))['data']:
    if r['record_fiscal_year'] == '2026' and r['classification_desc'] in mon: mon[r['classification_desc']] += F(r['current_month_rcpt_outly_amt']) / 1e9
ok('military 2026, twelve months', F(t3['National Defense']['fiscal_2026_billion']), mon['National Defense'], 6); ok('interest 2026, twelve months', F(t3['Net Interest']['fiscal_2026_billion']), mon['Net Interest'], 6)
pdf = subprocess.run(['pdftotext', '-layout', S + 'mts_2026_09.pdf', '-'], capture_output=True, text=True).stdout
def line(name, n=1): return [int(x.replace(',', '')) for x in re.findall(r'-?[\d,]{4,}', re.findall(r'^ *' + re.escape(name) + r' .*\d.*$', pdf, re.M)[-1])]
d, i = line('National Defense'), line('Net Interest'); ok('military 2026, printed', F(t3['National Defense']['fiscal_2026_billion']), d[1] / 1e3, .06); ok('interest 2026, printed', F(t3['Net Interest']['fiscal_2026_billion']), i[1] / 1e3, .06)
ok('all lines add to the printed total outlays', sum(F(r['fiscal_2026_billion']) for r in t3.values()), 7395.8, .6)
ok('two lines that bring in money', -sum(F(r['fiscal_2026_billion']) for r in t3.values() if F(r['fiscal_2026_billion']) < 0), 170, .6)
ok('interest for every 100 dollars of military', F(t1['2026']['interest_for_every_100_dollars_of_military']), 100 * i[1] / d[1], .06)
ok('million dollars of interest a minute', i[1] / (365 * 24 * 60), 2.0, .01)
# 2. the Treasury's own September statements against the budget office, 2015 to 2025
for y in range(2015, 2026):
    ok(f'military {y}, Treasury', F(t2[str(y)]['military_billion']), [F(r['current_fytd_rcpt_outly_amt']) / 1e9 for r in json.load(open(S + 'mts_table_9.json'))['data'] if r['record_date'] == f'{y}-09-30' and r['classification_desc'] == 'National Defense'][0], F(t2[str(y)]['military_billion']) * .06)
    ok(f'interest {y}, Treasury', F(t2[str(y)]['interest_billion']), [F(r['current_fytd_rcpt_outly_amt']) / 1e9 for r in json.load(open(S + 'mts_table_9.json'))['data'] if r['record_date'] == f'{y}-09-30' and r['classification_desc'] == 'Net Interest'][0], 3)
# 3. before 1940: the other Census table (by function, 1916 to 1939)
c2 = {r['year']: r for r in csv.DictReader(open(S + 'census_y466_471_read_from_scan.tsv'), delimiter='\t')}
for y, r in c2.items(): assert abs(int(r['total']) - sum(int(r[k]) for k in list(r)[2:])) <= 2, r
dept = {y for y, r in t1.items() if r['interest_higher'] == 'yes' and 1916 <= int(y) <= 1939}; fun = {y for y, r in c2.items() if int(r['interest']) > int(r['major_national_security'])}
print('interest higher, by department', sorted(dept)); print('interest higher, by function  ', sorted(fun))
ok('1936 to 1939: years with interest higher, either table', len([y for y in dept | fun if y >= '1936']), 0); ok('1934 in both tables', ('1934' in dept) + ('1934' in fun), 2)
ok('1936 to 2023: years with interest higher', sum(t1[str(y)]['interest_higher'] == 'yes' for y in range(1936, 2024)), 0); ok('years from 1936 to 2023', len(range(1936, 2024)), 88)
r = [x for x in list(sheets(S + 'omb_hist03z1.xlsx').values())[0] if x[0]]; o = dict(zip(r[1], zip([x for x in r if x[0] == 'National Defense'][0], [x for x in r if x[0] == 'Net interest'][0])))
ok('largest interest share of the military, 1940 to 2023, percent', max(100 * b / a for y, (a, b) in list(o.items())[1:] if y != 'TQ' and int(y[:4]) < 2024), max(F(t1[str(y)]['interest_for_every_100_dollars_of_military']) for y in range(1940, 2024)), .06)
# 4. after inflation: the defense index of table 10.1 in place of the general one. The Cold War claim must hold with both
g = {str(x[0])[:4]: x for x in list(sheets(S + 'omb_hist10z1.xlsx').values())[0] if x[0] and str(x[0])[:2] in ('19', '20')}
for name, c in (('general price index', 2), ('defense price index', 4)):
    m = {y: o[str(y)][0] / 1e3 / g[str(y)][c] * g['2026'][c] for y in range(1946, 1992)}; y = max(m, key=m.get); print('dearest military year 1946 to 1991,', name, y, round(m[y])); ok('interest 2026 above it', int(i[1] / 1e3 > m[y]), 1)
# 5. debt and rate
h = {int(k): F(r['debt_end_of_year_billion']) for k, r in t5.items()}
p = {r['record_date']: F(r['debt_held_public_amt']) + F(r['intragov_hold_amt']) for r in json.load(open(S + 'debt_to_penny.json'))['data']}
ok('debt Sept. 30, 2026, trillion, daily table, two parts added', h[2026] / 1e3, p['2026-09-30'] / 1e12, .001); ok('debt Sept. 30, 2025, trillion, daily table', h[2025] / 1e3, p['2025-09-30'] / 1e12, .001); ok('added in fiscal 2026, trillion', (h[2026] - h[2025]) / 1e3, 2.5, .05); ok('debt 2000, trillion', h[2000] / 1e3, 5.7, .05)
omb7 = {x[0]: x[1] for x in list(sheets(S + 'omb_hist07z1.xlsx').values())[0] if x[0] and isinstance(x[1], float)}
ok('debt 2000 against the budget office, trillion', h[2000] / 1e3, omb7['2000'] / 1e6, .06); ok('debt 2025 against the budget office, trillion', h[2025] / 1e3, omb7['2025'] / 1e6, .3)
ok('years since 1957 in which the debt fell', sum(h[y] < h[y - 1] for y in range(1958, 2027)), 0); ok('1957 itself fell', int(h[1957] < h[1956]), 1)
ok('interest 2026 over 2021', i[1] / 1e3 / F(t2['2021']['interest_billion']), 3, .02)
pub = {x[0]: x[3] / 1e3 for x in list(sheets(S + 'omb_hist07z1.xlsx').values())[0] if x[0] and isinstance(x[1], float)}
print('debt held by the public, billion', {y: round(pub[str(y)]) for y in range(1996, 2003)})
ok('fiscal years 1998 to 2001 in which debt held by the public fell', sum(pub[str(y)] < pub[str(y - 1)] for y in range(1998, 2002)), 4)
# 6. gross interest: table 3.2 against table 3.1, the printed statement, and the years
q = [x for x in list(sheets(S + 'omb_hist03z2.xlsx').values())[0] if x[0]]; yr = next(x for x in q if x[0] == 'Function and Subfunction'); row = lambda n: dict(zip(yr[1:], next(x for x in q if x[0].startswith(n))[1:]))
g32, m32, n32 = row('901 '), row('Total, National Defense'), row('Total, Net Interest')
yy = [str(y) for y in range(1962, 2026)]
ok('table 3.2 and table 3.1 agree on the military, 1962 to 2025, years apart', sum(abs(m32[y] - o[y][0]) > .5 for y in yy), 0); ok('the same for net interest', sum(abs(n32[y] - o[y][1]) > .5 for y in yy), 0)
gl = line('Total--Interest on Treasury Debt Securities (Gross)'); ok('gross interest 2026, printed, table 5', F(t6['2026']['gross_interest_billion']), gl[2] / 1e3 if gl[1] < 1e5 else gl[1] / 1e3, .06)
up = [int(y) for y in yy if g32[y] > m32[y]]; print('gross interest above the military', up); ok('gross above the military before 2024: 1991, 1993 to 2001, 2023', int([y for y in up if y < 2024] == [1991, *range(1993, 2002), 2023]), 1)
ok('years of the 1990s with gross above the military', len([y for y in up if 1990 <= y <= 1999]), 8)
# 7. veterans and the plan
v = line('Veterans Benefits and Services')[1] / 1e3; ok('veterans 2026, printed', F(t3['Veterans Benefits and Services']['fiscal_2026_billion']), v, .06); ok('military with veterans 2026', 1381, d[1] / 1e3 + v, .6)
ok('plan 2027, military', F(t4['2027']['military_billion']), 1205, .5); ok('plan 2027, interest', F(t4['2027']['interest_billion']), 1065, .5); ok('plan 2031, military', F(t4['2031']['military_billion']), 1369, .5); ok('plan 2031, interest', F(t4['2031']['interest_billion']), 1364, .5)
with open(os.path.join(H, '..', 'second_count.tsv'), 'w') as f: f.write('what\tin_text_or_picture\tsecond_way\tresult\n'); [f.write('\t'.join(map(str, r)) + '\n') for r in out]
print('ALL OK' if not bad else f'{bad} DIFFERENT'); sys.exit(bool(bad))
