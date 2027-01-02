#!/usr/bin/env python3
"""What people expect from friends and from society at the next baby, by number of children.
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again and compares with the tables and with the numbers of the page; exit 1 on any difference"""
from kit import rows, main
T = rows('friends_and_discrimination_by_number_of_children.tsv'); F = {r['children']: int(r['friends_would_tell_me_not_to_have_more_percent']) for r in T}; S = {r['children']: int(r['worried_that_society_would_discriminate_percent']) for r in T}
def tables(): return {'1_friends_against_and_fear_of_discrimination.tsv': [['children', 'friends_percent', 'discrimination_percent', 'friends_times_the_childless']] + [[k, F[k], S[k], f'{F[k] / F["none"]:.1f}'] for k in F]}
def check(ok): ok('friends', list(F.values()), [7, 8, 17, 21, 32, 19, 25]); ok('society', list(S.values()), [6, 8, 9, 11, 11, 11, 15]); ok('the highest is at four', max(F, key=F.get), '4'); ok('times', f'{F["4"] / F["none"]:.1f}', '4.6')
if __name__ == '__main__': main(tables, check)
