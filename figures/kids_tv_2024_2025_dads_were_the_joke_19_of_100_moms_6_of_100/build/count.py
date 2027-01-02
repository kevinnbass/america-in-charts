#!/usr/bin/env python3
"""Dads and moms in children's TV, and sitcom dads by decade: makes the tables from sources/ (Python 3 alone).
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables and the page; exit 1 on any difference"""
import csv, os, sys
from math import erfc, sqrt
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def read(n):
    with open(f'{ROOT}/sources/{n}', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
ROWS = read('childrens_tv_report_rows.tsv'); SIT = read('sitcom_rows.tsv')
NAMES = {'butt_of_the_joke': 'Butt of the joke', 'warm': 'Warm', 'funny': 'Funny', 'fun': 'Fun', 'strict': 'Strict', 'one_caregiving_task_or_more': 'Did at least one task of care'}
PCT = {(r['group'], r['measure']): float(r['percent']) for r in ROWS}
SIZE = {r['group']: int(r['group_size']) for r in ROWS}
def heads(g, m):
    "the only whole number of parents that gives the printed percentage"
    k = [j for j in range(SIZE[g] + 1) if round(100 * j / SIZE[g], 1) == PCT[g, m]]; assert len(k) == 1, (g, m, k); return k[0]
def tables():
    T = {'1_dads_and_moms_in_childrens_tv_2024_2025.tsv': [['measure', 'dads_percent', 'moms_percent', 'dads_of_162', 'moms_of_157']] + [[NAMES[m], PCT['fathers', m], PCT['mothers', m], heads('fathers', m), heads('mothers', m)] for m in NAMES],
         '2_sitcom_dads_foolish_while_parenting.tsv': [['years', 'percent_of_parenting_moments_in_scenes_with_put_down_jokes']] + [[r['years'], r['as_printed']] for r in SIT]}
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in T.items()}
def page_rows(): return ['| ' + ' | '.join(l.split('\t')) + ' |' for x in tables().values() for l in x.splitlines()[1:]]
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    with open(f'{ROOT}/README.md', encoding='utf-8') as f: page = [l for l in f.read().splitlines() if l.startswith('| ') and not l.startswith(('| Measure', '| Years'))]
    ok('rows of both tables on the page', page == page_rows())
    a, b, n, m = heads('fathers', 'butt_of_the_joke'), heads('mothers', 'butt_of_the_joke'), SIZE['fathers'], SIZE['mothers']
    ok('dads and moms, all', [n, m, n + m], [162, 157, 319]); ok('butt of the joke, dads and moms', [a, b], [31, 9])
    ok('times as often', round(a / n / (b / m), 1), 3.3); ok('not the joke, percent', [round(100 - 100 * a / n, 1), round(100 - 100 * b / m, 1)], [80.9, 94.3])
    p = (a + b) / (n + m); z = (a / n - b / m) / sqrt(p * (1 - p) * (1 / n + 1 / m)); ok('chance of such a gap by luck, percent', round(100 * erfc(z / sqrt(2)), 2), 0.03)
    ok('sitcom dads', [int(r['percent_foolish']) for r in SIT], [18, 31, 50])
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
