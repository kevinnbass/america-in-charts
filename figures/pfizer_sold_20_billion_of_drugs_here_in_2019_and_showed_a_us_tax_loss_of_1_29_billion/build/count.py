#!/usr/bin/env python3
"""Pfizer's 2019 sales and taxable income: makes the tables from the passages in sources/ and checks every number of the page and the cards.
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables and with the printed numbers; exit 1 on any difference
Needs Python 3 and nothing else."""
import csv, os, re, sys
from decimal import Decimal as D
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/sources/{n}', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
PASS = {r['key']: r for r in tsv('passages.tsv')}
def words(k): return PASS[k]['exact_words']
def bn(k): return [D(x) for x in re.findall(r'\$([\d.]+) billion', words(k))]
def row(k):
    """the numbers of a printed table row in millions; brackets are losses"""
    return [int(x.replace(',', '').replace('(', '-')) for x in re.findall(r'\(?\d[\d,]*', words(k))]
SALES = bn('sales')[0]
LOSS = dict(zip((2018, 2019, 2020), (-x for x in bn('three_years'))))
PARTS = dict(zip(('GILTI', 'Subpart F', 'Section 78 gross-up', 'Foreign income exempt from tax'), bn('foreign_parts')))
FOREIGN = sum(PARTS.values())
PAID_2019 = int(re.search(r'\$(\d+) million', words('paid_2019'))[1]); PAID_2025 = row('paid_2025')[0]; PAID_2024, PAID_2023 = row('paid_before')
ABB = [(r['tax_year'], D(r['taxable_income_billion']), D(r['taxable_income_without_foreign_companies_billion'])) for r in tsv('abbvie_table_a.tsv')]
def tables():
    T = {'1_sales_and_taxable_income_2019.tsv': [['what', 'billion_dollars', 'paper', 'place'],
            ['prescription drugs sold in the United States (more than)', SALES, PASS['sales']['paper'], PASS['sales']['place']],
            ['U.S. taxable income without the foreign companies that Pfizer controls', LOSS[2019], PASS['whose_figures']['paper'], PASS['whose_figures']['place']]]
            + [[f'foreign companies: {k}', v, PASS['foreign_parts']['paper'], PASS['foreign_parts']['place']] for k, v in PARTS.items()]
            + [['foreign companies, the four parts together', FOREIGN, 'staff_2025', 'printed page 7, chart']],
         '2_us_taxable_income_2018_2020.tsv': [['tax_year', 'us_taxable_income_without_foreign_companies_billion']] + [[y, v] for y, v in LOSS.items()],
         '3_income_tax_paid_in_the_united_states.tsv': [['year', 'million_dollars_of_that_year', 'what'],
            [2019, PAID_2019, 'first installment of the tax on older foreign earnings, not all tax paid in the year'],
            [2023, PAID_2023, 'United States, net of refunds'], [2024, PAID_2024, 'United States, net of refunds'], [2025, PAID_2025, 'U.S. federal, net of refunds']],
         '4_abbvie_2018_2021.tsv': [['tax_year', 'taxable_income_billion', 'without_foreign_companies_billion', 'foreign_companies_billion']] + [[y, a, b, a - b] for y, a, b in ABB]}
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in T.items()}
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    ok('sales in the United States, more than, billion', SALES, D('20')); ok('"more than" is in the passage', 'more than $20 billion' in words('sales'))
    ok('U.S. taxable income 2018, 2019, 2020', [str(v) for v in LOSS.values()], ['-7.97', '-1.29', '-0.62'])
    ok('2019 in both passages', bn('whose_figures')[0], -LOSS[2019]); ok('the loss leaves the foreign companies out', 'excluding income from controlled foreign corporations' in words('whose_figures'))
    ok('the four foreign parts', [str(v) for v in PARTS.values()], ['16.94', '1.12', '2.65', '0.57']); ok('together', str(FOREIGN), '21.28'); ok('share of GILTI, percent', round(100 * PARTS['GILTI'] / FOREIGN), 80)
    ok('rates', ['21 percent' in words('rate_home'), '10.5 percent' in words('rate_foreign')], [True, True])
    ok('tax paid, million', [PAID_2019, PAID_2023, PAID_2024, PAID_2025], [750, 1923, 2593, 2729])
    us, world = row('revenue_2019')[0], row('revenue_world_2019')[0]; ok('all sales 2019, United States and world, million', [us, world], [23852, 51750]); ok('share of the United States, percent', f'{100 * us / world:.1f}', '46.1')
    book = row('book_2019'); ok('income before taxes in the accounts 2019, United States and abroad, million', [book[0], book[3]], [7931, 9751])
    ok('AbbVie', [[y, str(a), str(b)] for y, a, b in ABB], [['2018', '25.5', '1.1'], ['2019', '6.6', '-1.1'], ['2020', '9.5', '0.1'], ['2021 (estimate)', '12.7', '1.6']]); ok('AbbVie 2020, share of the foreign companies, percent', round(100 * (ABB[2][1] - ABB[2][2]) / ABB[2][1]), 99)
    ok('patents', ['always been owned outside the United States' in words('merck'), 'legal domicile is Bermuda' in words('abbvie_patents'), 'did not have a requirement for employees in Bermuda' in words('abbvie_people')], [True] * 3)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
