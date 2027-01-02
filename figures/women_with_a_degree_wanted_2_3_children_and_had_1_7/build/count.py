#!/usr/bin/env python3
"""Women aged 45 and older: how many children they would have liked, and how many they had.
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again and compares with the tables and with the numbers of the page; exit 1 on any difference"""
from kit import rows, main
P = [r for r in ({k: float(v) if v else None for k, v in q.items()} for q in rows('women_45_and_older_wanted_and_had.tsv')) if r['chldpref_next'] <= 7 and r['childs'] is not None and r['degree'] is not None]     # 8 is "as many as I want"
BA, NO = [r for r in P if r['degree'] >= 3], [r for r in P if r['degree'] < 3]; w = lambda r: r['wtssnrps_next']; mean = lambda g, f: sum(w(r) * f(r) for r in g) / sum(w(r) for r in g); want = lambda r: r['chldpref_next']; had = lambda r: r['childs']; gap = lambda r: want(r) - had(r)
def margin(g, f): m = mean(g, f); W = sum(w(r) for r in g); return 1.96 * sum((w(r) * (f(r) - m) / W) ** 2 for r in g) ** .5
def tables(): return {'1_wanted_and_had.tsv': [['women', 'asked', 'wanted', 'had', 'short_by', 'margin', 'had_fewer_than_wanted_percent', 'had_as_many_percent', 'had_more_percent']] + [[n, len(g), f'{mean(g, want):.2f}', f'{mean(g, had):.2f}', f'{mean(g, gap):.2f}', f'{margin(g, gap):.2f}', *(f'{100 * mean(g, f):.0f}' for f in (lambda r: gap(r) > 0, lambda r: gap(r) == 0, lambda r: gap(r) < 0))] for n, g in (('bachelor\'s degree or more', BA), ('no bachelor\'s degree', NO))]}
def check(ok):
    ok('women', (len(P), len(BA), len(NO)), (342, 159, 183)); ok('wanted', (f'{mean(NO, want):.2f}', f'{mean(BA, want):.2f}'), ('2.47', '2.31')); ok('had', (f'{mean(NO, had):.2f}', f'{mean(BA, had):.2f}'), ('2.31', '1.72')); ok('short by more than half a child, less than a fifth', (mean(BA, gap) > .5, mean(NO, gap) < .2), (True, True))
    ok('with a degree, fewer than wanted, percent', round(100 * mean(BA, lambda r: gap(r) > 0)), 44); d = mean(BA, gap) - mean(NO, gap); m = (margin(BA, gap) ** 2 + margin(NO, gap) ** 2) ** .5; ok('the difference between the two gaps is beyond chance', d > m, True); ok('that difference and its margin', (f'{d:.2f}', f'{m:.2f}'), DIFF); ok('without a degree, fewer than wanted, percent', round(100 * mean(NO, lambda r: gap(r) > 0)), FEW)
    AGE = lambda g, lo, hi: [r for r in g if lo <= r['age'] <= hi]; ok('by age: women, short by, percent with fewer', [(len(g), f'{mean(g, gap):.2f}', round(100 * mean(g, lambda r: gap(r) > 0))) for g in (AGE(BA, 60, 120), AGE(BA, 45, 59), AGE(NO, 45, 59))], [(93, '0.83', 56), (66, '0.35', 31), (76, '0.14', 37)])
DIFF, FEW = ('0.42', '0.34'), 35
if __name__ == '__main__': main(tables, check)
