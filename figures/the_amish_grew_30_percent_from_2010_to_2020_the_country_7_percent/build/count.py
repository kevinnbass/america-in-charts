#!/usr/bin/env python3
"""The Amish and everybody in the United States, 2010 and 2020.
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again and compares with the tables and with the numbers of the page; exit 1 on any difference"""
import math
from kit import rows, main
R0 = {r['year']: r for r in rows('amish_and_all_residents_2010_2020.tsv')}; A = [int(R0[y]['amish_adults_and_children']) for y in ('2010', '2020')]; U = [int(R0[y]['people_in_the_united_states_july_1']) for y in ('2010', '2020')]
grow = lambda p: 100 * (p[1] / p[0] - 1); double = lambda p: 10 * math.log(2) / math.log(p[1] / p[0])
def tables(): return {'1_growth_and_doubling.tsv': [['who', '2010', '2020', 'growth_percent', 'years_to_double_at_that_pace'], ['Amish', *A, f'{grow(A):.1f}', f'{double(A):.1f}'], ['United States', *U, f'{grow(U):.1f}', f'{double(U):.1f}']]}
def check(ok): ok('Amish', A, [246377, 320625]); ok('United States', U, [309378227, 331577814]); ok('growth, percent', (f'{grow(A):.1f}', f'{grow(U):.1f}'), ('30.1', '7.2')); ok('years to double', (round(double(A)), round(double(U))), (26, 100)); ok('Amish, one in so many Americans', round(U[1] / A[1], -1), 1030)
if __name__ == '__main__': main(tables, check)
