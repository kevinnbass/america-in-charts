#!/usr/bin/env python3
"""Pay lost by Swedish mothers and children per woman: makes the tables from sources/ and checks the numbers of the post.
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables and with the numbers in the post; exit 1 on any difference"""
import csv, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/sources/{n}', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t'))
rate = lambda n: {int(q['year']): float(q['children_per_woman']) for q in tsv(n)}
EU, WB, SCB = (rate(f'{n}_total_fertility_rate.tsv') for n in ('eurostat', 'world_bank', 'statistics_sweden'))
def loss(q, who):
    """height of the marker on the graph, measured between the lines of 0 and 70 percent"""
    z, t = float(q['height_of_0_percent']), float(q['height_of_70_percent']); return 70 * (z - float(q['height_' + who])) / (z - t)
def mean(r, a): v = [r.get(y) for y in range(a, a + 5)]; return None if None in v else sum(v) / 5
def groups():
    """(first year, women's loss, men's loss, children per woman in the same five years)"""
    return [(int(q['first_birth_from']), loss(q, 'women'), loss(q, 'men'), mean(EU, int(q['first_birth_from'])) or mean(WB, int(q['first_birth_from']))) for q in tsv('study_figure_4_marker_heights.tsv')]
def yearly(): return {**WB, 2025: SCB[2025]}
def tables():
    T = {'1_pay_lost_and_children_per_woman.tsv': [['first_births', 'pay_lost_by_mothers_percent', 'pay_lost_by_fathers_percent', 'children_per_woman_same_years', 'rate_from']] + [[f'{a}-{a + 4}', f'{w:.1f}', f'{m:.1f}', f'{c:.2f}', 'Eurostat' if mean(EU, a) else 'World Bank'] for a, w, m, c in groups()],
         '2_children_per_woman_every_year.tsv': [['year', 'children_per_woman', 'from']] + [[y, f'{v:.2f}', 'Statistics Sweden' if y == 2025 else 'World Bank'] for y, v in sorted(yearly().items())]}
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in T.items()}
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    g = {a: (w, m, c) for a, w, m, c in groups()}
    ok('our ruler gives what the study prints in words: 63, 43 and 34 percent', [round(g[a][0]) for a in (1961, 1981, 2011)], [63, 43, 34])
    ok('pay lost, first births 1976 to 1980 and 2011 to 2015', [round(g[a][0]) for a in (1976, 2011)], [48, 34])
    ok('children per woman, 1976 to 1980 and 2011 to 2015', [f'{g[a][2]:.2f}' for a in (1976, 2011)], ['1.65', '1.89'])
    ok('single years in the post, Eurostat', [f'{EU[y]:.2f}' for y in (1974, 1978, 1990, 1999, 2010)], ['1.87', '1.60', '2.13', '1.50', '1.98'])
    ok('in between: 1996 to 2000 and 2006 to 2010', [f'{g[a][2]:.2f}' for a in (1996, 2006)], ['1.53', '1.91'])
    ok('the same by Statistics Sweden, 2011 to 2015', f'{mean(SCB, 2011):.2f}', '1.88')
    ok('2025', SCB[2025], 1.42); ok('2025 is the lowest year since 1960', min(yearly(), key=yearly().get), 2025); ok('every year from 1960 to 2025 is there', sorted(yearly()) == list(range(1960, 2026)))
    ok('largest gap between Eurostat and World Bank, 1968 to 2024, under 0.005', max(abs(EU[y] - WB[y]) for y in EU) < .005); ok('largest gap between World Bank and Statistics Sweden, 2000 to 2024, at most 0.01', round(max(abs(WB[y] - SCB[y]) for y in range(2000, 2025)), 3) <= .01)
    ok('1961 to 1965: children per woman', f'{g[1961][2]:.2f}', '2.33')
    s = {q['country']: q for q in tsv('six_countries_kleven_2019.tsv')}; ok('Denmark and Austria', [(s[c]['pay_lost_by_mothers_years_5_to_10_percent'], s[c]['children_per_parent_ten_years_after_the_first']) for c in ('Denmark', 'Austria')], [('21', '2.2'), ('51', '1.7')])
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
