#!/usr/bin/env python3
"""The child care credit of 2026 for a married couple, who can be paid for care, and what mothers say about work and do.
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again and compares with the tables and with the numbers of the page; exit 1 on any difference"""
from kit import rows, main
W = rows('what_mothers_want_and_do.tsv'); P = rows('who_can_be_paid.tsv'); g = lambda q, a, y, grp='married mothers with a child under five': next(int(r['percent']) for r in W if (r['question'], r['answer'], r['year'], r['group']) == (q, a, str(y), grp))
WANT, HAVE, HAD = g('ideal arrangement', 'full-time work', 2025), g('work', 'works full time', 2025), g('work', 'works full time', 2000); M = 'mothers with a child under 18'; HOME, JOB = g('free to do either', 'homemaker', 2019, M), g('free to do either', 'job outside the home', 2019, M)
L = {r['rule']: int(r['value']) for r in rows('credit_rules_2026.tsv')}
def percent(income):
    a = max(L['floor of the first step'], L['highest percent'] - max(0, -(-(income - L['first step begins at income']) // L['first step, income for one point'])))
    return max(L['floor of the second step'], a - max(0, -(-(income - L['second step begins at income, joint return']) // L['second step, income for one point, joint return'])))
credit = lambda income, spent: percent(income) * min(spent, L['expenses that count, one child']) // 100
I = (30000, 45000, 60000, 100000, 150000, 180000, 210000)
def tables(): return {'2_credit_for_one_child_2026.tsv': [['income_of_a_married_couple', 'percent', 'largest_credit_one_child']] + [[i, percent(i), credit(i, 3000)] for i in I], '1_want_and_have.tsv': [['group', 'percent', 'points']] + [['want a full-time job, 2025', WANT, ''], ['have one, 2025', HAVE, HAVE - WANT], ['had one, 2000', HAD, '']]}
def check(ok):
    ok('credit at $100,000', (percent(100000), credit(100000, 3000)), (35, 1050)); ok('the same from $45,000 to $150,000', {percent(i) for i in range(43001, 150001, 1000)}, {35}); ok('nothing paid, nothing back', credit(100000, 0), 0)
    ok('want, have, had', (WANT, HAVE, HAD), (39, 55, 47)); ok('gap, points', HAVE - WANT, 16); ok('part time and none', (g('ideal arrangement', 'part-time work', 2025), g('ideal arrangement', 'no work for pay', 2025)), (40, 20)); ok('Gallup 2019', (HOME, JOB), (50, 45)); ok('the parent is the only one who can\'t be paid', [r['who'] for r in P if r['child_care_fund'] == 'no'], ['the parent of the child, at home'])
if __name__ == '__main__': main(tables, check)
