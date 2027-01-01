#!/usr/bin/env python3
"""Where federal revenue came from, 1934 to 2026: makes the tables from the official files in sources/ and checks every number of the page and the cards.
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables and with the printed numbers; exit 1 on any difference
Needs Python 3 and nothing else."""
import csv, os, re, sys, zipfile
from xml.etree import ElementTree as ET
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def book(name):
    """an official workbook as {cell: text}"""
    with zipfile.ZipFile(f'{ROOT}/sources/hist{name}.xlsx') as z:
        words = [''.join(e.itertext()) for e in ET.fromstring(z.read('xl/sharedStrings.xml'))]
        root = ET.fromstring(z.read('xl/worksheets/sheet1.xml'))
    return {c.get('r'): words[int(c.findtext('{*}v'))] if c.get('t') == 's' else c.findtext('{*}v') for c in root.findall('.//{*}c') if c.findtext('{*}v') is not None}
def num(x): return 0.0 if x is None or x.startswith('..') else float(x)
def down(d, cols):
    """tables with a year in column A: {year: [numbers]}, actual full years only"""
    return {int(v): [num(d.get(c + k[1:])) for c in cols] for k, v in d.items() if re.fullmatch(r'A\d+', k) and re.fullmatch(r'\d{4}', v)}
def tsv(n):
    with open(f'{ROOT}/sources/{n}', encoding='utf-8') as f: return list(csv.reader(f, delimiter='\t'))[1:]
NAMES = ['individual_income_tax', 'corporate_income_tax', 'social_insurance_and_retirement', 'excise_taxes', 'other']
MONEY = down(book('02z1'), 'BCDGHI'); PRINTED = down(book('02z2'), 'BCDGH')
CS = {r[0]: int(r[1]) for r in tsv('treasury_combined_statement_fy2026_receipts.tsv')}; CS25 = {r[0]: int(r[2]) for r in tsv('treasury_combined_statement_fy2026_receipts.tsv')}
MONEY[2026] = [float(CS[k]) for k in ('Individual Income Taxes', 'Corporation Income Taxes', 'Total Social Insurance and Retirement Receipts', 'Excise Taxes', 'Total Other', 'Total Receipts')]
YEARS = list(range(1934, 2027)); OWN = {y: [100 * v / MONEY[y][5] for v in MONEY[y][:5]] for y in YEARS}
SHARE = {y: PRINTED.get(y, OWN[y]) for y in YEARS}  # the Budget Office's printed shares to 2025, our own division for 2026
INCOME = {y: SHARE[y][0] for y in YEARS}; EXCISE = {y: SHARE[y][3] for y in YEARS}; BOTH = {y: OWN[y][0] + OWN[y][2] for y in YEARS}
def excises():
    """table 2.4 has the years in row 3: {year: (alcohol, tobacco, all excise taxes)}"""
    d = book('02z4'); col = {int(v): k[:-1] for k, v in d.items() if re.fullmatch('[A-Z]+3', k) and re.fullmatch(r'\d{4}', v)}
    row = {d[k]: k[1:] for k in sorted(d, key=lambda k: -int(re.sub('[A-Z]', '', k))) if re.fullmatch(r'A\d+', k)}
    return {y: tuple(num(d.get(c + row[n])) for n in ('Alcohol', 'Tobacco', 'Total, Excise Taxes')) for y, c in sorted(col.items())}
DRINK = excises(); IR34 = {r[0]: float(r[1]) for r in tsv('commissioner_of_internal_revenue_1934.tsv')}
CUSTOMS = {y: v[0] for y, v in down(book('02z5'), 'D').items()}; CUSTOMS[2026] = float(CS['Customs Duties'])
RET = {r[0]: [int(x) for x in r[1:]] for r in tsv('irs_returns_tax_year_2023.tsv')}
def tables():
    f = lambda v: f'{v:.1f}'
    T = {'1_shares_of_federal_receipts_1934_2026.tsv': [['fiscal_year'] + [n + '_percent' for n in NAMES] + ['individual_income_tax_plus_social_insurance_percent']] + [[y] + [f(v) for v in SHARE[y]] + [f(BOTH[y])] for y in YEARS],
         '2_million_dollars_of_the_year_1934_2026.tsv': [['fiscal_year'] + NAMES + ['total_receipts']] + [[y] + [f'{v:.0f}' for v in MONEY[y]] for y in YEARS],
         '3_alcohol_and_tobacco_taxes_1940_2025.tsv': [['fiscal_year', 'alcohol_million_dollars', 'tobacco_million_dollars', 'individual_income_tax_million_dollars', 'alcohol_and_tobacco_percent_of_all_receipts']] + [[y, f'{a:.0f}', f'{t:.0f}', f'{MONEY[y][0]:.0f}', f(100 * (a + t) / MONEY[y][5])] for y, (a, t, _) in DRINK.items()],
         '4_customs_duties_1940_2026.tsv': [['fiscal_year', 'customs_duties_million_dollars', 'percent_of_all_receipts']] + [[y, f'{v:.0f}', f(100 * v / MONEY[y][5])] for y, v in sorted(CUSTOMS.items())]}
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in T.items()}
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    r = lambda v: round(v, 1)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    ok('every year from 1934 to 2026 is there', sorted(MONEY) == YEARS)
    ok('the five kinds add up to the total, every year, to 3 million', all(abs(sum(v[:5]) - v[5]) <= 3 for v in MONEY.values()))
    ok('own shares against the printed shares of table 2.2, 1934 to 2025', all(abs(a - b) <= .06 for y in PRINTED for a, b in zip(OWN[y], PRINTED[y])) and sorted(PRINTED) == YEARS[:-1])
    ok('five kinds, 1934', [r(v) for v in SHARE[1934]], [14.2, 12.3, 1.0, 45.8, 26.7]); ok('five kinds, 2026', [r(v) for v in SHARE[2026]], [52.7, 7.1, 33.5, 2.0, 4.8])
    ok('individual income tax, other years', [r(INCOME[y]) for y in (1937, 1940, 1943, 1944, 1948, 1949, 2000, 2019, 2022, 2023, 2024, 2025)], [20.3, 13.6, 27.1, 45.0, 46.5, 39.5, 49.6, 49.6, 53.7, 49.0, 49.3, 50.7])
    step = {y: INCOME[y] - INCOME[y - 1] for y in YEARS[1:]}; ok('largest yearly step', max((r(v), y) for y, v in step.items()), (17.9, 1944))
    ok('lowest since 1944', min((r(INCOME[y]), y) for y in YEARS if y >= 1944), (39.5, 1949)); ok('highest', max((r(INCOME[y]), y) for y in YEARS), (53.7, 2022))
    ok('years above half', [y for y in YEARS if INCOME[y] > 50], [2018, 2021, 2022, 2025, 2026])
    ok('yearly steps down, printed shares', sum(r(INCOME[y]) < r(INCOME[y - 1]) for y in YEARS[1:]), 37)
    ok('largest of the five in every year since 1944', all(INCOME[y] == max(SHARE[y]) for y in YEARS if y >= 1944))
    ok('the largest of the five, 1934 to 1943', [max(range(5), key=lambda i: SHARE[y][i]) for y in range(1934, 1944)], [3] * 8 + [1] * 2)
    ok('with social insurance, 1934, 2026 and 1944', [r(BOTH[y]) for y in (1934, 1944, 2026)], [15.2, 53.0, 86.2])
    ok('2026 without retirement contributions of federal workers', r(100 * (CS['Individual Income Taxes'] + CS['Employment and General Retirement'] + CS['Unemployment Insurance']) / CS['Total Receipts']), 86.0)
    ok('1934, dollars: tobacco, individual income tax, liquor', [IR34[k] for k in ('Tobacco taxes, total', 'Income tax, individual', 'Liquor taxes, total')], [425168897.04, 419509487.78, 258911332.62])
    ok('1934, the two income taxes add up', round(IR34['Income tax, corporation'] + IR34['Income tax, individual'], 2) == IR34['Income tax, total'])
    ok('1941 and 1942, alcohol and tobacco against the individual income tax', [(sum(DRINK[y][:2]), MONEY[y][0]) for y in (1941, 1942)], [(1509.0, 1314.0), (1825.0, 3263.0)])
    ok('excise taxes of table 2.4 are those of table 2.1', all(DRINK[y][2] == MONEY[y][3] for y in DRINK)); ok('excise taxes, million dollars', [MONEY[y][3] for y in (1934, 2026)], [1354.0, 105995.0])
    ok('customs duties, percent', [r(100 * CUSTOMS[y] / MONEY[y][5]) for y in (1940, 2025, 2026)], [5.1, 3.7, 3.2]); ok('fiscal 2025 in both books', MONEY[2025][0] == CS25['Individual Income Taxes'])
    a, t = RET['All returns'], RET['Adjusted gross income of $200,000 or more']; ok('2023, returns of $200,000 or more: percent of returns, of the tax', [r(100 * t[i] / a[i]) for i in (0, 1)], [8.4, 68.3])
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
