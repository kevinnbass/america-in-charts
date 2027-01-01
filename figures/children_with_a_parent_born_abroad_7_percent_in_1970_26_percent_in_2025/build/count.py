#!/usr/bin/env python3
"""Children in the United States with a parent born in another country (1970: or born there themselves): makes the tables from sources/ and checks every number of the post.
  python3 build/count.py           writes tables/*.tsv, then checks
  python3 build/count.py --check   writes nothing; exit 1 when a number or a table has changed
Python 3, standard library only."""
import csv, os, sys
sys.dont_write_bytecode = True
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/sources/{n}', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t'))
I = lambda r, k: int(r[k])
def census1970():
    """percent of the children under 15, and under 20, who were born in another country or had a parent who was"""
    R = tsv('census_1970_table_1_young_ages.tsv'); K = ('native_of_native_parentage', 'native_of_foreign_or_mixed_parentage', 'foreign_born')
    assert all(I(r, 'all') == sum(I(r, k) for k in K) for r in R)
    part = lambda R: (sum(I(r, K[1]) + I(r, K[2]) for r in R), sum(I(r, 'all') for r in R))
    return part(R[:3]), part(R)
def census():
    o = {}
    for r in tsv('census_1990_2000_table_2.tsv'): c = I(r, 'foreign_born_children_with_a_foreign_born_parent') + I(r, 'native_children_with_a_foreign_born_parent'); o[I(r, 'year')] = (c, c + I(r, 'children_with_native_parents'))
    return o
def survey():
    """{year: (children with a parent born abroad, all who live with a parent, margin of the share in points, those who were citizens at birth or None)} from table B05009"""
    o = {}
    for r in tsv('acs_b05009_united_states.tsv'):
        e, m = lambda i: I(r, f'E{i:03}'), lambda i: I(r, f'M{i:03}'); old = r['cells'] == '25'
        fb, nat, own = ((5, 8, 11, 17, 20, 23), (4, 10, 16, 22), None) if old else ((7, 10, 17, 25, 28, 35), (6, 16, 24, 34), (8, 11, 18, 26, 29, 36))
        t = sum(e(i) for i in fb + nat); assert t == e(1) or (r['year'] == '2013' and e(1) - t == 109509), r['year']  # 2013: the printed total is 0.2% above its own cells
        o[I(r, 'year')] = (sum(e(i) for i in fb), t, 100 * sum(m(i) ** 2 for i in fb) ** .5 / t, own and sum(e(i) for i in own))
    return o
(C70, C70_20), CEN, ACS = census1970(), census(), survey()
SHARE = {1970: 100 * C70[0] / C70[1]} | {y: 100 * v[0] / v[1] for y, v in CEN.items()} | {y: 100 * v[0] / v[1] for y, v in ACS.items()}
def states():
    """{state: (1990, 2000, 2025, margin 2025)}, percent of all children under 18 in households"""
    o = {}
    for r in tsv('states_1990_2000_2025.tsv'):
        n = I(r, 'B09001_E001_all_children_2025'); c = [k for k in r if k[0] == 'E']
        o[r['state']] = (float(r['printed_percent_1990']), float(r['printed_percent_2000']), 100 * sum(I(r, k) for k in c) / n, 100 * sum(I(r, 'M' + k[1:]) ** 2 for k in c) ** .5 / n)
    return o
ALL = states(); ST = {k: v for k, v in ALL.items() if k not in ('United States', 'District of Columbia')}
def tables():
    T = {'1_children_with_a_parent_born_abroad_1970_to_2025.tsv': [['year', 'children_with_a_parent_born_abroad_in_1970_also_those_born_abroad_themselves', 'children_counted', 'percent', 'margin_in_points', 'who_is_counted']]
         + [[1970, *C70, f'{SHARE[1970]:.2f}', '', 'census, all children under 15; those born abroad themselves are in the count']] + [[y, *v, f'{SHARE[y]:.2f}', '', 'census, children under 18 who live with a parent'] for y, v in CEN.items()]
         + [[y, v[0], v[1], f'{SHARE[y]:.2f}', f'{v[2]:.2f}', 'yearly survey, children under 18 who live with a parent'] for y, v in sorted(ACS.items())],
         '2_states_1990_2000_2025.tsv': [['state', 'percent_1990', 'percent_2000', 'percent_2025', 'margin_2025_in_points']] + [[k, v[0], v[1], f'{v[2]:.1f}', f'{v[3]:.1f}'] for k, v in sorted(ALL.items(), key=lambda x: -x[1][2])]}
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in T.items()}
def check():
    bad = []
    def ok(what, got, want): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    s = lambda y: round(SHARE[y])
    ok('percent, 1970, 1990, 2000, 2025', (s(1970), s(1990), s(2000), s(2025)), (7, 13, 19, 26)); ok('1970 under 20, percent', round(100 * C70_20[0] / C70_20[1]), 7)
    d = next(r for r in tsv('acs_b05009_united_states.tsv') if r['year'] == '2025'); own = sum(I(d, f'E{i:03}') for i in (5, 15, 23, 33)) - sum(I(d, f'E{i:03}') for i in (9, 12, 19, 27, 30, 37))  # born abroad themselves, parents not
    ok('2025 counted as in 1970, with the children born abroad themselves, percent', round(100 * (ACS[2025][0] + own) / ACS[2025][1], 1), 26.2)
    ok('million children in 2025', round(ACS[2025][0] / 1e6, 1), 17.7); ok('of them citizens at birth, percent', round(100 * ACS[2025][3] / ACS[2025][0]), 85)
    ok('every survey from 2006 to 2025 but 2020', sorted(ACS), [y for y in range(2006, 2026) if y != 2020])
    late = [SHARE[y] for y in ACS if y >= 2018]; ok('2018 to 2025, lowest and highest', (round(min(late), 1), round(max(late), 1)), (25.7, 26.5))
    for j, (y, n) in enumerate(((1990, 3), (2000, 9), (2025, 21))): ok(f'states with at least 1 in 5 children, {y}', sum(v[j] >= 20 for v in ST.values()), n)
    ok('states counted', len(ST), 50); ok('the three of 1990', sorted(k for k, v in ST.items() if v[0] >= 20), ['California', 'Hawaii', 'New York'])
    ok('Maryland, 1990 and 2025', (round(ALL['Maryland'][0]), round(ALL['Maryland'][2])), (10, 33)); ok('Minnesota, 1990 and 2025', (round(ALL['Minnesota'][0]), round(ALL['Minnesota'][2])), (4, 22))
    for r in tsv('census_1990_2000_table_2.tsv'): ok('printed for the country, ' + r['year'], float(r['printed_percent_of_all_children']), ALL['United States'][0 if r['year'] == '1990' else 1])
    h = {r['year']: r['percent_of_all_children'] for r in tsv('hernandez_note_4.tsv')}; ok('1910 and 1960, percent', (h['1910'], h['1960']), ('28', '6'))
    c = {r['age']: float(r['percent']) for r in tsv('march_2026_survey_our_count.tsv')}; ok('March 2026, counted as in 1970: under 15 and under 18', (round(c['under 15']), round(c['under 18'])), (27, 28))
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x, True)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' not in sys.argv:
        os.makedirs(f'{ROOT}/tables', exist_ok=True)
        for n, x in tables().items():
            with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
    sys.exit(check())
