#!/usr/bin/env python3
"""Latter-day Saint women aged 40 to 59 who go to services every week, by number of children.
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again and compares with the tables and with the numbers of the page; exit 1 on any difference"""
from kit import rows, main
P = [{k: float(v) for k, v in r.items()} for r in rows('latter_day_saint_women_40_to_59.tsv')]; PEW = {r['group']: r for r in rows('pew_children_ever_had_2023_2024.tsv')}
WEEK = [r for r in P if r['attend'] >= 7]; EARLY, LATE = [r for r in WEEK if r['year'] <= 1998], [r for r in WEEK if r['year'] >= 2000]
mean = lambda g, f: sum(r['wtssps'] * f(r) for r in g) / sum(r['wtssps'] for r in g); four = lambda g: 100 * mean(g, lambda r: r['childs'] >= 4); mothers = lambda g: [r for r in g if r['childs'] > 0]; kids = lambda r: r['childs']
def margin(g):
    """95 percent margin of the share with four or more, points, from the weights"""
    p = four(g) / 100; n = sum(r['wtssps'] for r in g) ** 2 / sum(r['wtssps'] ** 2 for r in g); return 196 * (p * (1 - p) / n) ** .5
def tables(): return {'1_weekly_latter_day_saint_women_by_survey_years.tsv': [['surveys', 'first', 'last', 'women', 'four_or_more_percent', 'margin_points', 'children', 'no_children_percent', 'mothers', 'children_of_mothers']] + [[n, int(min(r['year'] for r in g)), int(max(r['year'] for r in g)), len(g), f'{four(g):.1f}', f'{margin(g):.1f}', f'{mean(g, kids):.2f}', f'{100 * mean(g, lambda r: r["childs"] == 0):.1f}', len(mothers(g)), f'{mean(mothers(g), kids):.2f}'] for n, g in (('to 1998', EARLY), ('since 2000', LATE))],
                     '2_number_of_children.tsv': [['children', 'women_to_1998', 'percent', 'women_since_2000', 'percent']] + [[i, *(x for g in (EARLY, LATE) for x in (sum(r['childs'] == i for r in g), f'{100 * mean(g, lambda r: r["childs"] == i):.1f}'))] for i in range(9)]}
def check(ok):
    ok('women', (len(EARLY), len(LATE)), (47, 45)); ok('survey years', [int(f(r['year'] for r in g)) for g in (EARLY, LATE) for f in (min, max)], [1972, 1996, 2000, 2022]); ok('four or more, percent', (round(four(EARLY)), round(four(LATE))), (71, 37)); ok('children of the mothers', (f'{mean(mothers(EARLY), kids):.1f}', f'{mean(mothers(LATE), kids):.1f}'), ('4.6', '3.4'))
    ok('the drop is beyond chance', four(EARLY) - four(LATE) > (margin(EARLY) ** 2 + margin(LATE) ** 2) ** .5, True); ok('no children, percent', (round(100 * mean(EARLY, lambda r: r['childs'] == 0)), round(100 * mean(LATE, lambda r: r['childs'] == 0))), (9, 3)); ok('Pew, four or more, percent', (PEW['Latter-day Saint (Mormon)']['four_or_more'], PEW['All U.S. adults']['four_or_more']), ('35', '13'))
    ok('the drop and its margin, points', (round(four(EARLY) - four(LATE)), round((margin(EARLY) ** 2 + margin(LATE) ** 2) ** .5)), DROP)
DROP = (34, 23)
if __name__ == '__main__': main(tables, check)
