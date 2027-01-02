#!/usr/bin/env python3
"""The floor under a Social Security check against the poverty line: makes the tables from sources/ (Python 3 alone).
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables, the page and the numbers of the cards; exit 1 on any difference"""
import csv, os, sys
sys.dont_write_bytecode = True
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FLOOR = 9000
def read(n):
    with open(f'{ROOT}/{n}', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
LINE_YEAR = {int(r['year']): int(r['guideline_one_person_48_states_dollars_a_year']) for r in read('sources/poverty_guidelines_one_person.tsv')}
GAO = {r['what']: int(r['number']) for r in read('sources/gao_numbers.tsv')}
BILLS = read('sources/bills_2014_to_2023.tsv')
YEARS = sorted(LINE_YEAR)
def month(y): return LINE_YEAR[y] / 12
def share(y): return 100 * FLOOR / LINE_YEAR[y]
DIS = sum(v for k, v in GAO.items() if k.startswith('disability')); RET = sum(v for k, v in GAO.items() if k.startswith('retirement'))
MONEY = {k: GAO[f'offset for student loans from {k}, 2013'] for k in ('tax refunds', 'Social Security', 'other payments')}; LESS = GAO['less collected in 2013 if the floor had risen with the poverty threshold']
def check_of(b): return min(.15 * b, max(0, b - 750))
def tables():
    T = {'1_floor_and_poverty_line_1996_2026.tsv': [['year', 'floor_dollars_a_month', 'poverty_line_one_person_dollars_a_month', 'floor_percent_of_poverty_line']] + [[y, FLOOR // 12, f'{month(y):.2f}', f'{share(y):.1f}'] for y in YEARS],
         '2_people_2013_by_benefit_and_age.tsv': [['age', 'disability', 'retirement_or_survivor']] + [[a, GAO[f'disability, {a}, 2013'], GAO[f'retirement or survivor, {a}, 2013']] for a in ('younger than 50', '50 to 64', '65 to 74', '75 and older')] + [['all', DIS, RET]],
         '3_what_a_check_loses.tsv': [['check_dollars_a_month', 'most_that_can_be_cut', 'left']] + [[b, f'{check_of(b):.2f}', f'{b - check_of(b):.2f}'] for b in (700, 750, 850, 1000, 1250, 1500, 2000)],
         '4_bills_2014_to_2023.tsv': [['congress', 'bill', 'brought_in', 'repair', 'last_step_on_record', 'day_of_last_step']] + [[r[k] for k in ('congress', 'bill', 'brought_in', 'repair', 'last_step_on_record', 'day_of_last_step')] for r in BILLS]}
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in T.items()}
def page_rows(): return [f'| {y} | $750 | ${month(y):,.0f} | {share(y):.0f}% |' for y in YEARS]
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    with open(f'{ROOT}/README.md', encoding='utf-8') as f: page = f.read()
    ok('rows of the table on the page', [l for l in page.splitlines() if l.startswith(('| 19', '| 20'))] == page_rows())
    ok('31 years, 1996 to 2026', YEARS == list(range(1996, 2027)))
    ok('poverty line a month, 1996 and 2026', [month(1996), month(2026)], [645, 1330])
    ok('floor in percent of the line, 1996 and 2026', [round(share(1996)), round(share(2026))], [116, 56])
    ok('last year above the line, first below', [max(y for y in YEARS if share(y) >= 100), min(y for y in YEARS if share(y) < 100)], [2003, 2004])
    ok('people on disability and on retirement or survivor benefits, 2013', [DIS, RET], [105400, 43800])
    ok('disability, percent of those sorted', round(100 * DIS / (DIS + RET), 1), 70.6)
    ok('not sorted, under 5 percent of 155,000', 0 < 1 - (DIS + RET) / GAO['the same, 2013'] < .05)
    ok('2002, 2013, 65 or older', [GAO['people whose Social Security was offset for a federal student loan, 2002'], GAO['the same, 2013'], GAO['of them 65 or older, 2013']], [31000, 155000, 36000])
    ok('all offsets for student loans, millions', sum(MONEY.values()), 2235)
    ok('94 million, percent of all offsets', round(100 * LESS / sum(MONEY.values()), 1), 4.2)
    ok('would have kept the whole benefit, percent', GAO['would have kept the whole benefit in 2013'], 68)
    ok('a check of $850 loses, a check of $1,250 loses', [check_of(850), check_of(1250)], [100, 187.5])
    ok('bills, different ones, the one brought in most', [len(BILLS), len({r['repair'] for r in BILLS}), max(sum(q['repair'] == r['repair'] for q in BILLS) for r in BILLS)], [16, 6, 10])
    ok('years of the bills', [min(r['brought_in'] for r in BILLS)[:4], max(r['brought_in'] for r in BILLS)[:4]], ['2014', '2023'])
    ok('every last step is a committee', all('ommittee' in r['last_step_on_record'] for r in BILLS))
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
