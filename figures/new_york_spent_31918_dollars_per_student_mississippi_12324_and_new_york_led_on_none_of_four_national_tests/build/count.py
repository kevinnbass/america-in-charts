#!/usr/bin/env python3
"""New York and Mississippi: makes the tables from sources/ and checks the numbers of the page and the cards.
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables and with the numbers in words; exit 1 on any difference"""
import csv, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/sources/{n}', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t'))
TESTS = ['fourth grade math', 'fourth grade reading', 'eighth grade math', 'eighth grade reading']
MONEY = {r['state']: float(r['current_spending_total']) for r in tsv('census_2024_table_8_current_spending_per_pupil.tsv')}
CODE = {r['state']: r['code'] for r in tsv('naep_2024_fourth_grade_math_all_states.tsv')}
MATH4 = {r['state']: float(r['score']) for r in tsv('naep_2024_fourth_grade_math_all_states.tsv')}
PAIRS = {(r['test'], r['group']): r for r in tsv('naep_2024_mississippi_against_new_york.tsv')}
YEARS = [(int(r['year']), float(r['mississippi']), float(r['new_york']), float(r['nation_public'])) for r in tsv('naep_fourth_grade_math_2003_to_2024.tsv')]
SINCE = tsv('naep_2024_against_earlier_years.tsv')
STATES = [s for s in MONEY if s not in ('United States', 'District of Columbia')]
NY, MS = MONEY['New York'], MONEY['Mississippi']
def total(t): r = PAIRS[t, 'All students']; return float(r['mississippi']), float(r['new_york']), r['mississippi_is']
def num(x): return x if x == 'not shown' else f'{float(x):.1f}'
def corr(x, y):
    a, b = sum(x) / len(x), sum(y) / len(y); return sum((p - a) * (q - b) for p, q in zip(x, y)) / (sum((p - a) ** 2 for p in x) * sum((q - b) ** 2 for q in y)) ** .5
def rank(d, s): return 1 + sum(d[x] > d[s] for x in STATES)
PRICE = {(r['year'], r['state']): float(r['price_level_us_100']) for r in tsv('bea_price_levels_by_state.tsv')}
def tables():
    t = {'1_four_tests_2024.tsv': [['test', 'mississippi', 'new_york', 'mississippi_is']] + [[t, f'{a:.0f}', f'{b:.0f}', v] for t in TESTS for a, b, v in [total(t)]],
         '2_spending_and_fourth_grade_math_by_state.tsv': [['state', 'spending_per_pupil_fiscal_2024', 'fourth_grade_math_2024', 'rank_spending', 'rank_score']] + [[s, f'{MONEY[s]:.0f}', f'{MATH4[s]:.1f}', rank(MONEY, s), rank(MATH4, s)] for s in sorted(STATES, key=lambda s: -MONEY[s])],
         '3_fourth_grade_math_2003_to_2024.tsv': [['year', 'mississippi', 'new_york', 'nation_public']] + [[y, f'{a:.0f}', f'{b:.0f}', f'{c:.0f}'] for y, a, b, c in YEARS],
         '4_groups_2024.tsv': [['test', 'group', 'mississippi', 'new_york', 'mississippi_is']] + [[r['test'], r['group'], num(r['mississippi']), num(r['new_york']), r['mississippi_is']] for r in PAIRS.values()],
         '5_2024_against_earlier_years.tsv': [['test', 'state', 'earlier_year', 'score_then', 'score_2024', '2024_is']] + [[r['test'], r['state'], r['earlier_year'], num(r['score_then']), num(r['score_2024']), r['2024_is']] for r in SINCE]}
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in t.items()}
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    ok('50 states with money and score', (len(STATES), all(s in MATH4 for s in STATES)), (50, True))
    ok('spending, New York and Mississippi', (f'{NY:.0f}', f'{MS:.0f}'), ('31918', '12324')); ok('New York is the highest of all states and D.C.', max((s for s in MONEY if s != 'United States'), key=MONEY.get), 'New York')
    ok('Mississippi from the top, of 50', rank(MONEY, 'Mississippi'), 46)
    ok('the four tests', [(f'{a:.0f}', f'{b:.0f}', v) for a, b, v in map(total, TESTS)], [('239', '234', 'HIGHER'), ('219', '215', 'EQUAL'), ('269', '271', 'EQUAL'), ('253', '257', 'EQUAL')])
    ok('difference a child, 13 years', (round(NY) - round(MS), 13 * (round(NY) - round(MS))), (19594, 254722)); ok('New York against Mississippi', f'{NY / MS:.2f}', '2.59')
    m = {y: (a, b) for y, a, b, _ in YEARS}; ok('2003 and 2024, and 2007 in New York', [f'{x:.0f}' for x in (*m[2003], *m[2024], m[2007][1])], ['223', '236', '239', '234', '243'])
    ok('gap 2003 and 2024', (f'{m[2003][0] - m[2003][1]:.0f}', f'{m[2024][0] - m[2024][1]:.0f}'), ('-13', '5'))
    ok('the two gaps by the office\'s test', [(r['year'], r['mississippi_is']) for r in tsv('naep_fourth_grade_math_mississippi_against_new_york_2003_and_2024.tsv')], [('2003', 'LOWER'), ('2024', 'HIGHER')])
    ok('2024 against 2003', [(r['state'][:1], r['2024_is']) for t in TESTS for r in SINCE if r['test'] == t and r['earlier_year'] == '2003'], [('M', 'HIGHER'), ('N', 'EQUAL'), ('M', 'HIGHER'), ('N', 'LOWER'), ('M', 'HIGHER'), ('N', 'LOWER'), ('M', 'EQUAL'), ('N', 'LOWER')])
    ok('boys in eighth grade math', PAIRS['eighth grade math', 'Male']['mississippi_is'], 'LOWER')
    ok('groups in which New York is ahead', [k for k, r in PAIRS.items() if r['mississippi_is'] == 'LOWER'], [('eighth grade math', 'Male')])
    ok('correlation of spending and fourth grade math', f'{corr([MONEY[s] for s in STATES], [MATH4[s] for s in STATES]):.2f}', '-0.04'); ok('ranks in fourth grade math, Mississippi and New York', (rank(MATH4, 'Mississippi'), rank(MATH4, 'New York')), (16, 38))
    ok('prices: dearest state over Mississippi 2024, over the third lowest 2025, in percent', (f"{100 * (PRICE['2024', 'California'] / PRICE['2024', 'Mississippi'] - 1):.0f}", f"{100 * (PRICE['2025', 'California'] / PRICE['2025', 'third lowest state'] - 1):.0f}"), ('27', '27'))
    ok("Mississippi's sum at the country's prices", f"{round(MS) / PRICE['2024', 'Mississippi'] * 100:.0f}", '14166')
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
