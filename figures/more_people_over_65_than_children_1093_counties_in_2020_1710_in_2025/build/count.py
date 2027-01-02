#!/usr/bin/env python3
"""People aged 65 and older against everybody under 18, in every American county.
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again and compares with the tables and with the numbers of the page; exit 1 on any difference"""
from kit import rows, main
C = {}
for r in rows('counties_2020_and_2025.tsv.gz'): C.setdefault(r['date'], {})[r['fips']] = (r['county'], r['state'], int(r['under_18']), int(r['aged_65_plus']))
A, B = '2020-04-01', '2025-07-01'
older = lambda d, f: C[d][f][3] > C[d][f][2]
def states(d):
    S = {}
    for n, s, k, o in C[d].values(): v = S.setdefault(s, [0, 0]); v[0] += k; v[1] += o
    return S
def tables():
    S, T = states(A), states(B); usa = lambda d, i: sum(v[i] for v in C[d].values())
    return {'1_counties_with_more_people_over_65_than_children.tsv': [['date', 'counties', 'with_more_aged_65_plus_than_under_18', 'percent', 'under_18_in_the_country', 'aged_65_plus_in_the_country']] + [[d, len(C[d]), sum(older(d, f) for f in C[d]), f'{100 * sum(older(d, f) for f in C[d]) / len(C[d]):.1f}', usa(d, 2), usa(d, 3)] for d in (A, B)],
            '2_states.tsv': [['state', 'under_18_2020', 'aged_65_plus_2020', 'more_old_2020', 'under_18_2025', 'aged_65_plus_2025', 'more_old_2025']] + [[s, *S[s], 'yes' if S[s][1] > S[s][0] else 'no', *T[s], 'yes' if T[s][1] > T[s][0] else 'no'] for s in sorted(S)],
            '3_every_county.tsv': [['fips', 'county', 'state', 'under_18_2020', 'aged_65_plus_2020', 'under_18_2025', 'aged_65_plus_2025', 'more_old_2020', 'more_old_2025']] + [[f, *C[B][f][:2], *C[A][f][2:], *C[B][f][2:], 'yes' if older(A, f) else 'no', 'yes' if older(B, f) else 'no'] for f in sorted(C[B])]}
def check(ok):
    n = lambda d: sum(older(d, f) for f in C[d]); s = lambda d: sorted(k for k, v in states(d).items() if v[1] > v[0]); usa = lambda d, i: sum(v[i] for v in C[d].values())
    ok('counties', (len(C[A]), len(C[B])), (3144, 3144)); ok('more old people than children', (n(A), n(B)), (1093, 1710)); ok('more than half', n(B) > len(C[B]) / 2, True); ok('percent', (round(100 * n(A) / 3144), round(100 * n(B) / 3144)), (35, 54))
    ok('states 2020', s(A), ['Florida', 'Maine', 'New Hampshire', 'Vermont', 'West Virginia']); ok('states 2025', len(s(B)), 17); ok('among them', [x in s(B) for x in ('Pennsylvania', 'Michigan', 'Wisconsin', 'Massachusetts')], [True] * 4)
    ok('the 17', s(B), ['Connecticut', 'Delaware', 'Florida', 'Hawaii', 'Maine', 'Massachusetts', 'Michigan', 'Montana', 'New Hampshire', 'New Mexico', 'Oregon', 'Pennsylvania', 'Rhode Island', 'South Carolina', 'Vermont', 'West Virginia', 'Wisconsin'])
    ok('now Queens, Honolulu and the county around Cleveland, and not in 2020', [(C[B][f][0], older(A, f), older(B, f)) for f in ('36081', '15003', '39035')], [('Queens County', False, True), ('Honolulu County', False, True), ('Cuyahoga County', False, True)])
    ok('aged 65 and older, more', usa(B, 3) - usa(A, 3), 8988997); ok('under 18, fewer', usa(A, 2) - usa(B, 2), 1800879); ok('children still more in the country', (usa(B, 2), usa(B, 3)), (72021348, 64617088))
    ok('as many of one as of the other', [(C[d][f][0], C[d][f][1], d) for d in (A, B) for f in C[d] if C[d][f][2] == C[d][f][3]], TIES)
    ok('back the other way since 2020', sum(older(A, f) and not older(B, f) for f in C[B]), BACK)
    ok('share of all Americans who live in the 1,710 counties, percent', round(100 * sum(P[f] for f in C[B] if older(B, f)) / sum(P.values())), SHARE)
P = {r['fips']: int(r['people']) for r in rows('counties_2020_and_2025.tsv.gz') if r['date'] == B}
BACK, SHARE = 7, 30
TIES = [('Valley County', 'Montana', '2020-04-01'), ('Divide County', 'North Dakota', '2020-04-01'), ('Cimarron County', 'Oklahoma', '2020-04-01'), ('Baylor County', 'Texas', '2020-04-01'), ('Sutton County', 'Texas', '2025-07-01')]
if __name__ == '__main__': main(tables, check)
