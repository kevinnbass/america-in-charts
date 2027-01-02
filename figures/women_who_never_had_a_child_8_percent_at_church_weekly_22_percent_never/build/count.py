#!/usr/bin/env python3
"""Women aged 40 to 59 who never had a child, by how often they go to religious services, by decade.
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again and compares with the tables and with the numbers of the page; exit 1 on any difference"""
from kit import rows, main
P = [{k: float(v) if v else None for k, v in r.items()} for r in rows('women_40_to_59.tsv.gz')]; D = (('1972-78', 1972, 1978), ('1980-89', 1980, 1989), ('1990-98', 1990, 1998), ('2000-08', 2000, 2008), ('2010-18', 2010, 2018), ('2021-24', 2021, 2024))
G = {n: {w: [r for r in P if a <= r['year'] <= b and r['wtssps'] is not None and (r['attend'] >= 7 if w == 'weekly' else r['attend'] == 0 if w == 'never' else 0 < r['attend'] < 7)] for w in ('weekly', 'never', 'between')} for n, a, b in D}
mean = lambda g, f: sum(r['wtssps'] * f(r) for r in g) / sum(r['wtssps'] for r in g); none = lambda g: 100 * mean(g, lambda r: r['childs'] == 0); of_mothers = lambda g: mean([r for r in g if r['childs'] > 0], lambda r: r['childs']); married = lambda g: 100 * mean([r for r in g if r['marital'] is not None], lambda r: r['marital'] == 1)
def margin(g): p = none(g) / 100; n = sum(r['wtssps'] for r in g) ** 2 / sum(r['wtssps'] ** 2 for r in g); return 196 * (p * (1 - p) / n) ** .5
def tables(): return {'2_married_women_40_to_59_who_never_had_a_child.tsv': [['surveys', 'goes', 'women', 'no_children_percent', 'margin_points']] + [[n, w, len(m), f'{none(m):.1f}', f'{margin(m):.1f}'] for n in G for w, g in G[n].items() for m in [[r for r in g if r['marital'] == 1]]],
                     '1_women_40_to_59_who_never_had_a_child.tsv': [['surveys', 'goes', 'women', 'no_children_percent', 'margin_points', 'children_of_mothers', 'married_now_percent']] + [[n, w, len(g), f'{none(g):.1f}', f'{margin(g):.1f}', f'{of_mothers(g):.2f}', f'{married(g):.0f}'] for n in G for w, g in G[n].items()]}
def check(ok):
    a, b = G['1980-89'], G['2021-24']; r = lambda g: round(none(g)); ok('women asked', [len(x[w]) for x in (a, b) for w in ('weekly', 'never')], [826, 226, 323, 528]); ok('no children, 1980s', (r(a['weekly']), r(a['never'])), (8, 9)); ok('no children, 2021 to 2024', (r(b['weekly']), r(b['never'])), (8, 22))
    ok('children of mothers', (f'{of_mothers(b["weekly"]):.2f}', f'{of_mothers(b["never"]):.2f}'), ('2.62', '2.59')); ok('married, percent', (round(married(b['weekly'])), round(married(b['never']))), (69, 49)); ok('the rise of those who never go is beyond chance', none(b['never']) - none(a['never']) > (margin(b['never']) ** 2 + margin(a['never']) ** 2) ** .5, True)
    ok('married women asked', [sum(x['marital'] == 1 for x in b[s]) for s in ('weekly', 'never')], [177, 214]); M = [r for g in b.values() for r in g]; ok('between weekly and never, percent', round(100 * mean(M, lambda r: 0 < r['attend'] < 7)), 54); ok('no children among those between', r(b['between']), BETW); W = lambda s: [x for x in b[s] if x['marital'] == 1]; ok('married women with no children', (r(W('weekly')), r(W('never'))), WED)
BETW, WED = 12, (4, 20)
if __name__ == '__main__': main(tables, check)
