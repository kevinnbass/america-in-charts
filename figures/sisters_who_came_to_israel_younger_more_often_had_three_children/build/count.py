#!/usr/bin/env python3
"""Sisters who came to Israel from the Soviet Union at different ages (Arellano-Bover, Mizrahi and San, draft of June 4, 2025).
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again and compares with the tables and with the numbers of the page; exit 1 on any difference"""
from kit import rows, main
R0 = rows('arrival_age_and_family.tsv'); SIS = {r['outcome_by_age_35']: (-10 * float(r['change_for_each_year_older_at_arrival']), 10 * float(r['standard_error'])) for r in R0 if r['who'].startswith('sisters')}
K3, NAT, AGE, NUM = (SIS[k] for k in ('three or more children', 'married to somebody born in Israel', 'age at the first child', 'number of children')); rng = lambda v, d: (round(v[0] - 1.96 * v[1], d), round(v[0] + 1.96 * v[1], d))
def tables(): return {'1_ten_years_younger_at_arrival.tsv': [['outcome', 'who', 'where', 'ten_years_younger', 'from', 'to']] + [[r['outcome_by_age_35'], r['who'], r['where'], f"{-10 * float(r['change_for_each_year_older_at_arrival']):.3f}"] + ([f"{-10 * float(r['change_for_each_year_older_at_arrival']) + z * 19.6 * float(r['standard_error']):.3f}" for z in (-1, 1)] if r['standard_error'] else ['', '']) for r in R0]}
def check(ok):
    ok('three or more children, points', round(100 * K3[0]), 9); ok('its range, points', tuple(round(100 * x) for x in rng(K3, 4)), (5, 14)); ok('married to somebody born in Israel, points', round(100 * NAT[0]), 33); ok('its range, points', tuple(round(100 * x) for x in rng(NAT, 4)), (29, 37)); ok('first child later, years', round(AGE[0], 1), 1.7); ok('children', (round(NUM[0], 2), rng(NUM, 2)), (.21, (.11, .31)))
if __name__ == '__main__': main(tables, check)
