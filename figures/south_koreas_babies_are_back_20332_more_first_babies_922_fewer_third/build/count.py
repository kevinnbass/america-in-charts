#!/usr/bin/env python3
"""Births in South Korea by order of birth, 1981 to 2025.
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again and compares with the tables and with the numbers of the page; exit 1 on any difference"""
from kit import rows, main
K = {int(r['year']): {k: float(v) if k == 'children_per_woman' else int(v or 0) for k, v in r.items()} for r in rows('births_by_order_south_korea.tsv')}
O = {r['months']: int(r['births']) for r in rows('births_january_to_october_2026.tsv')}; A, B = K[2023], K[2025]; big = lambda y: 100 * K[y]['third_or_higher'] / K[y]['births']
def tables(): return {'1_births_by_order_1981_2025.tsv': [['year', 'births', 'first', 'second', 'third_or_later', 'order_unknown', 'third_or_later_percent', 'children_per_woman']] + [[y, v['births'], v['first'], v['second'], v['third_or_higher'], v['order_unknown'], f'{big(y):.1f}', v['children_per_woman']] for y, v in sorted(K.items())],
                     '2_change_from_2023_to_2025.tsv': [['order', '2023', '2025', 'change', 'change_percent']] + [[n, A[k], B[k], B[k] - A[k], f'{100 * (B[k] / A[k] - 1):.1f}'] for n, k in (('all', 'births'), ('first', 'first'), ('second', 'second'), ('third or later', 'third_or_higher'), ('unknown', 'order_unknown'))]}
def check(ok):
    ok('every year adds up', all(v['first'] + v['second'] + v['third_or_higher'] + v['order_unknown'] == v['births'] for v in K.values()), True); ok('years', (min(K), max(K), len(K)), (1981, 2025, 45)); ok('births', (A['births'], B['births']), (230028, 254341))
    ok('change by order', [B[k] - A[k] for k in ('first', 'second', 'third_or_higher')], [20332, 4838, -922]); ok('first babies, percent of the gain', round(100 * (B['first'] - A['first']) / (B['births'] - A['births'])), 84); ok('third and later, one in', (f'{100 / big(1981):.1f}', f'{100 / big(2025):.1f}'), ('3.9', '15.6'))
    ok('children per woman', (A['children_per_woman'], K[2024]['children_per_woman'], B['children_per_woman']), (.72, .75, .8)); o = list(O.values()); ok('ten months', (o, round(100 * (o[1] / o[0] - 1))), ([213587, 243312], 14)); ok('third and later, 2024 to 2025', B['third_or_higher'] - K[2024]['third_or_higher'], 86)
if __name__ == '__main__': main(tables, check)
