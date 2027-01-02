#!/usr/bin/env python3
"""Men and women found guilty of the same felony: makes the tables from the groups in sources/ (Python 3 alone).
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables, the page and the numbers of the cards; exit 1 on any difference
The groups come out of the whole official files with from_county_file.py and from_houston_file.py."""
import collections, csv, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FILES = {'cook': ('cook_groups.tsv', 'class', 'defendants', 'to_prison'), 'houston': ('houston_groups.tsv', 'level', 'people', 'behind_bars')}
def read(place):
    """{way: {(charge, class): [women locked up, women, men locked up, men]}}, and shoplifting of class 3 by year"""
    f, lv, n, j = FILES[place]; W, Y = collections.defaultdict(lambda: collections.defaultdict(lambda: [0, 0, 0, 0])), collections.defaultdict(lambda: [0, 0, 0, 0])
    with open(f'{ROOT}/sources/{f}', encoding='utf-8') as h:
        for r in csv.DictReader(h, delimiter='\t'):
            i = 0 if r['sex'][0] == 'F' else 2; to = [W[r['way']][r['charge'], r[lv]]]
            if place == 'cook' and r['way'] == 'main' and (r['charge'], r[lv]) == ('RETAIL THEFT', '3'): to.append(Y[r['year']])
            for t in to: t[i] += int(r[j]); t[i + 1] += int(r[n])
    return W, Y
COOK, SHOP = read('cook'); HOUS, _ = read('houston')
def w(t): return 100 * t[0] / t[1]
def m(t): return 100 * t[2] / t[3]
def big(T, least): return {k: t for k, t in sorted(T.items(), key=lambda x: (-m(x[1]) if x[1][3] else 0, x[0])) if t[1] >= least and t[3] >= least}
def higher(T, least): b = big(T, least); return sum(m(t) > w(t) for t in b.values()), len(b)
def mix(T):
    """charges with both sexes: women, men, percent of the women locked up, percent of the men if they had had the women's mix of charges"""
    u = [t for t in T.values() if t[1] and t[3]]; n = sum(t[1] for t in u); return n, sum(t[3] for t in u), sum(t[0] for t in u) / n * 100, sum(m(t) * t[1] for t in u) / n
def rows(T, least=30): return [[k[0], k[1], t[0], t[1], f'{w(t):.1f}', t[2], t[3], f'{m(t):.1f}', 'yes' if min(t[1], t[3]) >= 50 else 'no'] for k, t in big(T, least).items()]
def ways(W):
    o = []
    for k, T in W.items():
        n, x, a, b = mix(T); o.append([k, n, x, f'{a:.1f}', f'{b:.1f}'] + [f'{h} of {c}' for h, c in (higher(T, l) for l in (30, 50, 100))])
    return sorted(o, key=lambda r: (r[0] != 'main', r[0]))
WH = [['way_of_counting', 'women', 'men', 'women_percent', 'men_percent_on_womens_mix', 'men_higher_at_least_30_of_each', 'at_least_50_of_each', 'at_least_100_of_each']]
def tables():
    T = {'1_cook_county_charges.tsv': [['charge', 'class', 'women_to_prison', 'women', 'women_percent', 'men_to_prison', 'men', 'men_percent', 'at_least_50_of_each']] + rows(COOK['main']),
         '2_cook_county_ways_of_counting.tsv': WH + ways(COOK),
         '3_houston_charges.tsv': [['charge', 'level', 'women_behind_bars', 'women', 'women_percent', 'men_behind_bars', 'men', 'men_percent', 'at_least_50_of_each']] + rows(HOUS['main']),
         '4_houston_ways_of_counting.tsv': WH + ways(HOUS),
         '5_cook_county_shoplifting_class_3_by_year.tsv': [['year', 'women_to_prison', 'women', 'women_percent', 'men_to_prison', 'men', 'men_percent']] + [[y, t[0], t[1], f'{w(t):.1f}', t[2], t[3], f'{m(t):.1f}'] for y, t in sorted(SHOP.items())]}
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in T.items()}
def page_rows(T): return [f'| {k[0].capitalize()} | {k[1]} | {t[0]:,} of {t[1]:,} | {t[2]:,} of {t[3]:,} | {w(t):.0f}% | {m(t):.0f}% |' for k, t in big(T, 50).items()]
def way_rows(W): return [f'| {r[0].replace("_", " ")} | {r[1]:,} | {r[2]:,} | {r[3]}% | {r[4]}% | {r[5]} | {r[6]} | {r[7]} |' for r in ways(W)]
def year_rows(): return [f'| {y} | {t[0]} of {t[1]} | {t[2]} of {t[3]} | {w(t):.0f}% | {m(t):.0f}% |' for y, t in sorted(SHOP.items())]
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    with open(f'{ROOT}/README.md', encoding='utf-8') as f: page = f.read().splitlines()
    want = page_rows(COOK['main']) + way_rows(COOK) + year_rows() + page_rows(HOUS['main']) + way_rows(HOUS)
    ok('every counted row stands on the page, and no other', sorted(l for l in page if l.startswith('| ') and l[2:6] not in ('Char', 'Year', 'Way ')) == sorted(want))
    c, h = COOK['main'], HOUS['main']
    ok('Cook County, men higher, at least 30, 50, 100 of each', [higher(c, l) for l in (30, 50, 100)], [(66, 67), (49, 49), (32, 32)])
    ok('the one charge where men are not higher', [(k[0], t) for k, t in big(c, 30).items() if m(t) <= w(t)], [('UNAUTHORIZED POSSESSION OF PRESCRIPTION FORM', [7, 30, 9, 40])])
    ok('at 50 men are higher in every way of counting Cook County', all(a == b for a, b in (higher(T, 50) for T in COOK.values())))
    ok('Cook County women, men, percent', [round(x) for x in mix(c)], [26106, 201329, 29, 52])
    ok('Cook County defendants in all', sum(t[1] + t[3] for t in c.values()), 232095)
    ok('defendants behind the 49 charges', [sum(t[i] for t in big(c, 50).values()) for i in (1, 3)], [22453, 164474])
    for n, k, x in (('shoplifting', ('RETAIL THEFT', '3'), [19, 48]), ('burglary', ('BURGLARY', '2'), [22, 54]), ('drug possession', ('POSSESSION OF A CONTROLLED SUBSTANCE', '4'), [27, 54])): ok(n, [round(w(c[k])), round(m(c[k]))], x)
    ok('charges where the men share is at least twice the women share', sum(m(t) >= 2 * w(t) for t in big(c, 50).values()), 20)
    ok('shoplifting, men higher, years', sum(m(t) > w(t) for t in SHOP.values()), 14)
    ok('Houston, men higher, at least 30, 50, 100 of each', [higher(h, l) for l in (30, 50, 100)], [(52, 52), (35, 35), (29, 29)])
    ok('Houston women, men, percent', [round(x) for x in mix(h)], [13419, 45943, 23, 41])
    ok('Houston misdemeanors, men higher', higher(HOUS['misdemeanors'], 50), (61, 72))
    p = HOUS['misdemeanors']['PROSTITUTION', 'M B']; ok('Houston prostitution', [round(w(p)), round(m(p))], [87, 74])
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
