#!/usr/bin/env python3
"""What a dollar of 1996 bought in each year, and what it would have bought at exactly 2 percent a year (Python 3 alone).
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again and compares with the tables and the page; exit 1 on any difference"""
import csv, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
with open(f'{ROOT}/sources/cpi_yearly_averages.tsv', encoding='utf-8') as f: CPI = {int(r['year']): float(r['cpi_yearly_average']) for r in csv.DictReader(f, delimiter='\t')}
YEARS = list(range(1996, 2026))
def bought(a, b): return 100 * CPI[a] / CPI[b]
def at(rate, years): return 100 * (1 + rate / 100) ** -years
def tables():
    T = {'1_a_dollar_of_1996_by_year.tsv': [['year', 'cpi_yearly_average', 'cents_worth_by_the_cpi', 'cents_worth_at_exactly_2_percent_a_year']] + [[y, CPI[y], f'{bought(1996, y):.1f}', f'{at(2, y - 1996):.1f}'] for y in YEARS],
         '2_single_sums.tsv': [['what', 'result'], ['a dollar of 1996 in 2025, cents', f'{bought(1996, 2025):.1f}'], ['a dollar of 1996 in 2024, cents', f'{bought(1996, 2024):.1f}'], ['a dollar of 1967 in 1996, cents', f'{bought(1967, 1996):.1f}'],
             ['a dollar after 29 years at 2 percent, cents', f'{at(2, 29):.1f}'], ['a dollar after 100 years at 2 percent, cents', f'{at(2, 100):.1f}'], ['average rise of the CPI a year, 1996 to 2025, percent', f'{100 * ((CPI[2025] / CPI[1996]) ** (1 / 29) - 1):.2f}'],
             ['rise of the CPI in 1996, percent', f'{100 * (CPI[1996] / CPI[1995] - 1):.1f}'], ['a pay slip of 1010 dollars in prices of the year before, after a rise of 2 percent, dollars', f'{1010 / 1.02:.0f}'],
             ['average pay after inflation, 2025 against 1996 (OECD: 59030 and 86977 dollars of 2025), percent more', f'{100 * (86977.138 / 59029.74 - 1):.0f}']]}
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in T.items()}
def page_rows(): return [f'| {y} | {CPI[y]} | {bought(1996, y):.1f} | {at(2, y - 1996):.1f} |' for y in YEARS]
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    with open(f'{ROOT}/README.md', encoding='utf-8') as f: page = f.read().splitlines()
    ok('rows of the table on the page', [l for l in page if l.startswith(('| 19', '| 20'))] == page_rows())
    ok('index in 1967, 1996, 2024 and 2025', [CPI[y] for y in (1967, 1996, 2024, 2025)], [33.4, 156.9, 313.7, 321.9])
    ok('1996 dollar in 2025 and 2024, 1967 dollar in 1996, cents', [round(bought(*p)) for p in ((1996, 2025), (1996, 2024), (1967, 1996))], [49, 50, 21])
    ok('at exactly 2 percent, 29 years, cents', round(at(2, 29)), 56)
    ok('every year from 1967 to 2025 is there', sorted(CPI) == list(range(1967, 2026)))
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
