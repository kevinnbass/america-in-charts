#!/usr/bin/env python3
"""A home in years of a young man's income: makes the tables from sources/ and checks the numbers of the page and the cards.
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables and with the numbers in words; exit 1 on any difference"""
import csv, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/sources/{n}', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t'))
HOMES = tsv('home_values.tsv')
ONE = {int(r['year']): int(r['median_value_dollars']) for r in HOMES if r['homes'] == 'single-family homes'}
ALL = {int(r['year']): int(r['median_value_dollars']) for r in HOMES if r['homes'] == 'all owner homes'}
P8 = {int(r['year']): {k: int(v) for k, v in r.items() if k.endswith('dollars')} for r in tsv('incomes_p8.tsv') if r['used'] == 'yes'}
HE, SHE = 'men_25_34_dollars', 'women_25_34_dollars'
HE25, SHE25, OLD25 = 'men_25_34_2025_dollars', 'women_25_34_2025_dollars', 'men_65_2025_dollars'
def alone(y, kind): return kind[y] / P8[y][HE]
def both(y, kind): return kind[y] / (P8[y][HE] + P8[y][SHE])
SERIES_ONE = {y: alone(y, ONE) for y in sorted(ONE) if y in P8}
SERIES_ALL = {y: alone(y, ALL) for y in sorted(ALL)}
REAL = range(1970, 2026)
def change(k, a=1970, b=2025): return 100 * (P8[b][k] / P8[a][k] - 1)
def tables():
    h = ['year', 'homes_counted', 'median_home_value', 'middle_income_men_25_34', 'middle_income_women_25_34', 'years_of_his_income', 'years_of_both_incomes']
    line = lambda y, k, n: [y, n, k[y], P8[y][HE], P8[y][SHE], f'{alone(y, k):.2f}', f'{both(y, k):.2f}']
    t = {'1_home_in_years_of_income_1950_2025.tsv': [h] + [line(y, ONE, 'single-family homes') for y in SERIES_ONE] + [line(y, ALL, 'all owner homes') for y in SERIES_ALL],
         '2_middle_income_in_2025_dollars_1947_2025.tsv': [['year', 'men_25_34', 'women_25_34', 'men_65_and_older']] + [[y, P8[y][HE25], P8[y][SHE25], P8[y][OLD25]] for y in sorted(P8)]}
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in t.items()}
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    ok('surveys from 2005 to 2025, only 2020 missing', [y for y in range(2005, 2026) if y not in ALL], [2020])
    ok('years of his income, 1970 and 2025', (f'{SERIES_ONE[1970]:.2f}', f'{SERIES_ALL[2025]:.2f}'), ('2.06', '6.44'))
    ok('1970 is the lowest of all counts', min({**SERIES_ALL, **SERIES_ONE}.items(), key=lambda q: q[1])[0], 1970)
    ok('1950, 1960, 1980, 1990, 2000', [f'{SERIES_ONE[y]:.2f}' for y in (1950, 1960, 1980, 1990, 2000)], ['2.48', '2.43', '3.03', '3.70', '3.95'])
    ok('2000, all homes', f'{SERIES_ALL[2000]:.2f}', '3.70'); ok('2007, 2012, 2014, 2024', [f'{SERIES_ALL[y]:.2f}' for y in (2007, 2012, 2014, 2024)], ['5.91', '5.04', '5.02', '6.50'])
    ok('years of both incomes, 1970 and 2025', (f'{both(1970, ONE):.2f}', f'{both(2025, ALL):.2f}'), ('1.48', '3.53'))
    ok('his income in 2025 dollars, 1970 and 2025', (P8[1970][HE25], P8[2025][HE25], P8[2025][HE25] - P8[1970][HE25]), (57180, 57600, 420))
    ok('men 65 and older in 2025 dollars', (P8[1970][OLD25], P8[2025][OLD25]), (21310, 44720)); ok('women 25 to 34', (P8[1970][SHE25], P8[2025][SHE25]), (22340, 47380))
    ok('change in percent, young men, old men, young women', [f'{change(k):.1f}' for k in (HE25, OLD25, SHE25)], ['0.7', '109.9', '112.1'])
    ok('change in percent since 1973, young men and old men', [f'{change(k, 1973):.1f}' for k in (HE25, OLD25)], ['-5.7', '79.8'])
    ok('young men, best and worst year since 1970', (max(REAL, key=lambda y: P8[y][HE25]), P8[1973][HE25], min(REAL, key=lambda y: P8[y][HE25]), P8[2011][HE25]), (1973, 61110, 2011, 44960))
    tax = {int(r['year']): r for r in tsv('payroll_tax.tsv')}
    ok('payroll tax adds up', all(round(100 * float(r['social_security_percent'])) + round(100 * float(r['medicare_percent'])) == round(100 * float(r['worker_total_percent'])) for r in tax.values()))
    ok('payroll tax, 1970 and 2026', (tax[1970]['worker_total_percent'], tax[2026]['worker_total_percent']), ('4.80', '7.65'))
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
