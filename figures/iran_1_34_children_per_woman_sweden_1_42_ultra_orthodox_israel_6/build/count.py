#!/usr/bin/env python3
"""Children per woman in Iran, Sweden and among Jewish women in Israel; the Iranian government's survey on religion and the state.
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again and compares with the tables and with the numbers of the page; exit 1 on any difference"""
from kit import rows, main
T = rows('children_per_woman.tsv'); V = {(r['who'], r['period'][:17] if r['who'] == 'Iran' else ''): float(r['children_per_woman']) for r in T}; I = [V[k] for k in V if k[0] == 'Iran']; g = lambda s: next(v for k, v in V.items() if k[0].startswith(s)); S = {int(r['survey']): float(r['percent_who_agree_that_religion_must_be_separated_from_the_state']) for r in rows('religion_and_state.tsv')}
SW, SEC, HAR = g('Sweden'), g('Israel, secular'), g('Israel, ultra-Orthodox women, adm')
def tables(): return {'1_children_per_woman.tsv': [['who', 'period', 'children_per_woman', 'times_iran_now']] + [[r['who'], r['period'], r['children_per_woman'], f"{float(r['children_per_woman']) / I[-1]:.1f}"] for r in T]}
def check(ok):
    ok('Iran, three years', I, [1.54, 1.44, 1.34]); ok('Iran is below Sweden', I[-1] < SW == 1.42, True); ok('Israel', (SEC, HAR), (1.85, 6.04)); ok('ultra-Orthodox against Iran, times', round(HAR / I[-1], 1), 4.5); ok('religion separated from the state', [round(S[y]) for y in (2015, 2023)], [31, 73])
if __name__ == '__main__': main(tables, check)
