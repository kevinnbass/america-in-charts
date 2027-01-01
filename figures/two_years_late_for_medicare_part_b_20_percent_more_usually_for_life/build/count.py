#!/usr/bin/env python3
"""The Part B late enrollment penalty: makes the tables from the rows and passages in sources/ (Python 3 alone).
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables and the page; exit 1 on any difference"""
import csv, os, sys
from decimal import Decimal as D, ROUND_HALF_UP
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PREMIUM = D('209.40')  # standard monthly Part B premium in 2027, Medicare.gov
MONTHS = 'January February March April May June July August September October November December'.split()
AGES = ['65-74 Years', '75-84 Years', '85-94 Years', '95 Years and Over']
def tsv(n):
    with open(f'{ROOT}/sources/{n}.tsv', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
ROWS = {(r['table'], r['group']): r for r in tsv('cms_part_b_penalty_rows')}
def payers(t, g): return int(ROWS[t, g]['penalty_person_years'])
def dollars(t, g): return int(ROWS[t, g]['penalty_dollars'])
def everyone(t, g): return int(ROWS[t, g]['part_b_person_years'])
def share(t, g): return 100 * payers(t, g) / everyone(t, g)
def bill(years): return (PREMIUM * (100 + 10 * years) / 100).quantize(D('0.1'), ROUND_HALF_UP)
def window(m, first):
    a = m - 3 - first; return MONTHS[a % 12], MONTHS[(a + 6) % 12]
def tables():
    T = {'1_bill_by_full_years_late_2027.tsv': [['full_years_late', 'percent_more', 'monthly_bill_2027_dollars', 'more_a_month_dollars']] + [[y, 10 * y, f'{bill(y):.2f}', f'{bill(y) - PREMIUM:.2f}'] for y in range(0, 11)],
         '2_seven_months_by_birth_month.tsv': [['month_you_turn_65', 'born_on_the_2nd_or_later_first_month', 'last_month', 'born_on_the_1st_first_month', 'last_month_1st']] + [[n, *window(i, 0), *window(i, 1)] for i, n in enumerate(MONTHS)],
         '3_who_paid_by_age_2024.tsv': [['age', 'paid_the_penalty_person_years', 'of_all_in_part_b_percent', 'penalty_dollars', 'dollars_each']] + [[g, payers('5', g), f'{share("5", g):.1f}', dollars('5', g), round(dollars('5', g) / payers('5', g))] for g in ['Under 65 Years', '65 Years and Over'] + AGES],
         '4_who_paid_by_year_2019_2024.tsv': [['year', 'paid_the_penalty_person_years', 'of_all_in_part_b_percent', 'penalty_dollars_of_that_year', 'dollars_each']] + [[y, payers('4', str(y)), f'{share("4", str(y)):.1f}', dollars('4', str(y)), round(dollars('4', str(y)) / payers('4', str(y)))] for y in range(2019, 2025)]}
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in T.items()}
def page_rows():
    o = [f'| {y} | {10 * y}% | ${bill(y):.2f} | ${bill(y) - PREMIUM:.2f} |' for y in range(1, 11)]
    o += [f'| {n} | {" to ".join(window(i, 0))} | {" to ".join(window(i, 1))} |' for i, n in enumerate(MONTHS)]
    o += [f'| {g} | {payers("5", g):,} | {share("5", g):.1f}% | ${dollars("5", g):,} | ${dollars("5", g) / payers("5", g):,.0f} |' for g in ['Under 65 Years', '65 Years and Over'] + AGES]
    return o + [f'| {y} | {payers("4", str(y)):,} | {share("4", str(y)):.1f}% | ${dollars("4", str(y)):,} | ${dollars("4", str(y)) / payers("4", str(y)):,.0f} |' for y in range(2019, 2025)]
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    with open(f'{ROOT}/README.md', encoding='utf-8') as f: page = f.read().splitlines()
    ok('every row of the tables stands on the page', [r for r in page_rows() if r not in page], [])
    ok('two full years late in 2027, dollars', str(bill(2)), '251.3')
    ok('65 and over, who paid and dollars, 2024', [payers('5', '65 Years and Over'), dollars('5', '65 Years and Over')], [759490, 449624656])
    ok('dollars each, 65 and over', round(dollars('5', '65 Years and Over') / payers('5', '65 Years and Over')), 592)
    ok('95 and over', payers('5', '95 Years and Over'), 16189)
    ok('the four ages add up to 65 and over, within 2', abs(sum(payers('5', g) for g in AGES) - payers('5', '65 Years and Over')) <= 2)
    ok('both tables have the same total', [payers('4', '2024'), dollars('4', '2024')], [payers('5', 'Total'), dollars('5', 'Total')])
    ok('standard premium of 2024 out of the rows, dollars a month', round(int(ROWS['4', '2024']['standard_premium_dollars']) / int(ROWS['4', '2024']['standard_premium_person_years']) / 12, 2), 174.7)
    ok("the handbook's own examples, June", [window(5, 0), window(5, 1)], [('March', 'September'), ('February', 'August')])
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
