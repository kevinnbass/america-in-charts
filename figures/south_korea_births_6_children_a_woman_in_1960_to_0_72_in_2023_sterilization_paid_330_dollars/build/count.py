#!/usr/bin/env python3
"""South Korea's births and the money paid to stop them: every number of this page.
  python3 build/count.py           writes tables/*.tsv from sources/
  python3 build/count.py --check   makes the tables again, compares them and tests the numbers of README.md
Needs nothing but Python."""
import os, sys
sys.dont_write_bytecode = True
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
read = lambda p: open(f'{ROOT}/{p}', encoding='utf-8').read()
rows = lambda p: [r.split('\t') for r in read(p).split('\n')[1:] if r]
BIRTHS = {int(r[0]): float(r[1]) for r in rows('sources/fertility.tsv')}
BUDGET = {int(r[0]): (float(r[1]), float(r[2])) for r in rows('sources/budget.tsv')}
OTHERS = [(r[0], float(r[1]), float(r[2])) for r in rows('sources/others.tsv')]
N = {r[0]: float(r[1]) for r in rows('sources/numbers.tsv')}
PAY = [('three or more', N['pay_three']), ('two', N['pay_two']), ('one', N['pay_one'])]
real = lambda d, y: d * N['cpi_2024'] / N[f'cpi_{y}']
share = lambda a, b: 100 * sum(BUDGET[y][1] for y in range(a, b + 1)) / sum(BUDGET[y][0] for y in range(a, b + 1))
below = min(y for y in BIRTHS if BIRTHS[y] < 2.1)
def tables():
    low = min(BIRTHS, key=BIRTHS.get)
    return {'1_births.tsv': [['year', 'children_for_each_woman']] + [[str(y), f'{v:.2f}'] for y, v in BIRTHS.items()],
        '2_payments.tsv': [['children_the_person_had', 'dollars_as_paid', 'dollars_of_2024_if_paid_in_1987', 'dollars_of_2024_if_paid_in_1988']] + [[k, f'{v:.0f}', f'{real(v, 1987):.0f}', f'{real(v, 1988):.0f}'] for k, v in PAY],
        '3_budget.tsv': [['year', 'all_money_million_won', 'foreign_money_million_won', 'foreign_percent']] + [[str(y), f'{a:.1f}', f'{b:.1f}', f'{100 * b / a:.1f}'] for y, (a, b) in BUDGET.items()],
        '4_other_places.tsv': [['place', '1960', '2024', 'fall_percent']] + [[p, f'{a:.2f}', f'{b:.2f}', f'{100 * (1 - b / a):.0f}'] for p, a, b in [('South Korea', BIRTHS[1960], BIRTHS[2024])] + OTHERS],
        '5_every_answer.tsv': [['what', 'number'], ['first year below 2.1 children', str(below)], ['year with the fewest children', str(low)], ['children in that year', f'{BIRTHS[low]:.2f}'],
            ['percent of the program paid from abroad, 1961 to 1978, won of each year', f'{share(1961, 1978):.1f}'], ['the same, 1962', f'{share(1962, 1962):.1f}'], ['the same, 1968', f'{share(1968, 1968):.1f}'],
            ['percent by which births for each woman fell from 2015 to 2023', f'{100 * (1 - BIRTHS[2023] / BIRTHS[2015]):.0f}'],
            ['Council grant of 1970 in dollars of 2024', f"{real(N['grant_1970'], 1970):.0f}"], ['won for each dollar in the grant of 2027', f"{N['first_child_2027_won'] / N['first_child_2027_dollars']:.0f}"]]}
text = lambda t: '\n'.join('\t'.join(r) for r in t) + '\n'
def check():
    bad = [n for n, t in tables().items() if read(f'tables/{n}') != text(t)]; m = read('README.md')
    want = [f'| {y} | {BIRTHS[y]:.2f} |' for y in (1960, 1967, 1970, 1983, 1996, 2007, 2023, 2024, 2025)] + [f'| ${v:.0f} | ${real(v, 1987):,.0f} |' for _, v in PAY]
    want += [f'{share(1961, 1978):.0f}% of the money', f'{share(1962, 1962):.1f}% in 1962', f'{share(1968, 1968):.0f}% in 1968', f"${real(N['grant_1970'], 1970) / 1e6:.1f} million", f"{N['loops_to_1966']:,.0f}", f"{N['townships']:,.0f}", f"{N['reservists_1984']:,.0f}", f"${N['first_child_2027_dollars']:,.0f}", f"${N['reversal_dollars']:.0f}", f'below 2.1 in {below}', f"{N['births_2025']:,.0f}"]
    want += [f'another {100 * (1 - BIRTHS[2023] / BIRTHS[2015]):.0f}% from 2015 to 2023']
    want += [f'{p} from {a:.2f} to {b:.2f}' for p, a, b in OTHERS if p in ('Brazil', 'Thailand')]
    bad += [f'README.md lacks {s}' for s in want if s not in m]
    print('ok, every table and number' if not bad else 'FAULT ' + '; '.join(bad)); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    for n, t in tables().items(): open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8').write(text(t))
