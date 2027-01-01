#!/usr/bin/env python3
"""Free or reduced-cost school meals by family income: makes the tables from sources/ and checks the numbers of the page.
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables and the page; exit 1 on any difference"""
import csv, os, sys
from collections import defaultdict
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
YEARS, VERSIONS, AGES, TOP, POOR = range(2016, 2026), range(1, 7), range(6, 18), ('400_or_more',), ('under_100',)
BANDS = (POOR, ('100_to_199',), ('200_to_399',), TOP, ('under_100', '100_to_199', '200_to_399', '400_or_more'))
def tsv(n):
    with open(f'{ROOT}/sources/{n}', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t'))
W, N = defaultdict(float), defaultdict(int)
for q in tsv('survey_sums_2016_2025.tsv'):
    k = int(q['year']), int(q['income_version']), q['income_percent_of_poverty_line'], q['answer']
    for age in (int(q['age']), 'all'): W[k + (age,)] += float(q['sum_of_weights']); N[k + (age,)] += int(q['children_asked'])
ERR = {(int(q['year']), q['income_percent_of_poverty_line']): float(q['standard_error_points']) for q in tsv('standard_errors.tsv')}
def mean(f): return sum(f(v) for v in VERSIONS) / 6          # the Census Bureau gives six versions of every income
def total(y, v, band, answer, age='all', of=W): return sum(of[y, v, g, answer, age] for g in band)
def rate(y, v, band, age='all'): a, b = (total(y, v, band, k, age) for k in ('yes', 'no')); return 100 * a / (a + b)
def share(y, band=TOP): return mean(lambda v: rate(y, v, band))
def children(y, *answers, of=W): return mean(lambda v: sum(total(y, v, TOP, a, of=of) for a in answers))
def silent(y): return mean(lambda v: 100 * total(y, v, TOP, 'no_answer') / sum(total(y, v, TOP, a) for a in ('yes', 'no', 'no_answer')))
def ages_of_2016(y):
    def one(v): w = {a: total(2016, v, TOP, 'yes', a) + total(2016, v, TOP, 'no', a) for a in AGES}; return sum(w[a] * rate(y, v, TOP, a) for a in AGES) / sum(w.values())
    return mean(one)
def tables():
    T = {'1_at_least_four_times_the_poverty_line_2016_2025.tsv': [['year', 'percent_of_children_6_to_17_whose_family_got_free_or_reduced_cost_school_meals', 'standard_error_points', 'children_asked_with_an_answer', 'children_in_the_group_estimate', 'of_them_family_got_the_meals_estimate', 'percent_without_an_answer']] + [[y, f'{share(y):.2f}', f"{ERR[y, '400_or_more']:.2f}", f"{children(y, 'yes', 'no', of=N):.0f}", f"{children(y, 'yes', 'no'):.0f}", f"{children(y, 'yes'):.0f}", f'{silent(y):.2f}'] for y in YEARS],
         '2_by_family_income_2016_2025.tsv': [['year', 'below_the_poverty_line', '1_to_under_2_times', '2_to_under_4_times', '4_times_or_more', 'all_incomes']] + [[y] + [f'{share(y, b):.2f}' for b in BANDS] for y in YEARS]}
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in T.items()}
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    def text(n):
        with open(f'{ROOT}/{n}', encoding='utf-8') as f: return f.read()
    for n, x in tables().items(): ok('table ' + n, text('tables/' + n) == x)
    s = {y: share(y) for y in YEARS}; page = text('README.md') + text('LIMITS.md')
    ok('2016 to 2025, four times the poverty line or more', [f'{s[y]:.2f}' for y in YEARS], '6.07 6.31 6.34 5.87 8.77 16.84 22.21 14.52 17.06 18.16'.split())
    ok('the two numbers of the title', [f'{s[y]:.0f}' for y in (2016, 2025)], ['6', '18'])
    ok('years in which it went down', [y for y in YEARS if y > 2016 and s[y] < s[y - 1]], [2019, 2023]); ok('highest year', max(s, key=s.get), 2022)
    ok('below the poverty line', [f'{share(y, POOR):.1f}' for y in (2016, 2025)], ['77.6', '71.7']); ok('all incomes', [f'{share(y, BANDS[4]):.1f}' for y in (2016, 2025)], ['39.8', '42.0'])
    ok('2025 with the ages of 2016', f'{ages_of_2016(2025):.1f}', '18.0'); ok('standard errors', [f"{ERR[y, '400_or_more']:.1f}" for y in (2016, 2025)], ['0.6', '0.8'])
    ok('without an answer', [f'{silent(y):.1f}' for y in (2016, 2025)], ['2.0', '2.9'])
    for y in YEARS: row = f'| {y} | ' + ' | '.join(f'{share(y, b):.1f}%' for b in (TOP, POOR, BANDS[4])) + ' |'; ok(f'line {y} of the page', row in page)
    for want in (f'{s[2016]:.1f}% in 2016', f'{s[2025]:.1f}% in 2025', f'{s[2022]:.1f}% in 2022', f"{children(2016, 'yes', 'no', of=N):,.0f}", f"{children(2025, 'yes', 'no', of=N):,.0f}"): ok('on the page: ' + want, want in page)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
