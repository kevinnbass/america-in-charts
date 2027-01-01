#!/usr/bin/env python3
"""Men who served: makes the tables from sources/ and checks every number of the post.
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables and with the numbers in the post; exit 1 on any difference"""
import csv, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GROUPS = {'18 to 34': ('18 and 19', '20 to 24', '25 to 29', '30 to 34'), '35 to 54': ('35 to 39', '40 to 44', '45 to 49', '50 to 54'), '55 to 64': ('55 to 59', '60 to 64'), '65 to 74': ('65 to 69', '70 to 74'), '75 and over': ('75 and over',)}
def tsv(n):
    with open(f'{ROOT}/sources/{n}', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t'))
def old(year, ages=None):
    """(men who served, civilian men) in 1960 or 1970; civilian men = all men less the Armed Forces (labor force less civilian labor force)"""
    r = [x for x in tsv('census_1960_1970_by_age.tsv') if int(x['year']) == year and (ages is None or x['age'] in ages)]; t = lambda k: sum(int(x[k]) for x in r)
    return t('civilian_men_who_served'), t('all_men') - t('men_in_labor_force_with_armed_forces') + t('men_in_civilian_labor_force')
def later():
    d = {(int(r['year']), r['what']): int(r['men']) for r in tsv('census_1980_1990_2000.tsv')}; g = lambda y, k: d[y, k]
    c90 = g(1990, 'all persons 16 and over') - g(1990, 'women 16 and over') - g(1990, 'armed forces') + g(1990, 'women in armed forces')
    return {1980: (g(1980, 'civilian men who served'), g(1980, 'civilian men 16 and over') - g(1980, 'men aged 16') - g(1980, 'men aged 17')),
            1990: (g(1990, 'civilian men who served'), c90 - g(1990, 'men aged 16') - g(1990, 'men aged 17')),
            2000: (g(2000, 'civilian men 18 to 64 who served') + g(2000, 'civilian men 65 and over who served'), g(2000, 'civilian men 18 to 64') + g(2000, 'civilian men 65 and over'))}, g(1980, 'civilian men 16 and over'), c90
def survey(year, ages=None, sex='men'):
    r = [x for x in tsv('american_community_survey_b21001.tsv') if int(x['year']) == year and x['sex'] == sex and (ages is None or x['age'] in ages)]; return sum(int(x['served']) for x in r), sum(int(x['civilians']) for x in r)
def years(): return sorted({int(r['year']) for r in tsv('american_community_survey_b21001.tsv')})
def series():
    """year -> (men who served, civilian men 18 and over)"""
    s = {1960: old(1960), 1970: old(1970)}; s.update(later()[0]); s.update({y: survey(y) for y in years()}); return dict(sorted(s.items()))
def pct(x): return 100 * x[0] / x[1]
def by_age(y): return {g: old(y, a) if y < 1980 else survey(y, (g,)) for g, a in GROUPS.items()}
def tables():
    how = lambda y: 'census' if y <= 2000 else 'yearly survey, households only' if y == 2005 else 'yearly survey'
    out = {'1_men_18_and_over_who_served_1960_2025.tsv': [['year', 'percent', 'men_who_served', 'civilian_men_18_and_over', 'source']] + [[y, f'{pct(x):.1f}', *x, how(y)] for y, x in series().items()]}
    out['2_by_age_1960_1970_2025.tsv'] = [['age', 'percent_1960', 'percent_1970', 'percent_2025']] + [[g] + [f'{pct(by_age(y)[g]):.1f}' for y in (1960, 1970, 2025)] for g in GROUPS]
    out['3_men_under_35_who_served.tsv'] = [['year', 'percent_of_men_18_to_34']] + [[y, f"{pct(by_age(y)['18 to 34']):.1f}"] for y in (1960, 1970, *years())]
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in out.items()}
def check():
    bad = []
    def ok(what, got, want): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x, True)
    s = series(); p = {y: pct(x) for y, x in s.items()}; r1 = lambda y: round(p[y], 1)
    ok('men who served, 1960, 1970, 1980, 1990, 2000', [r1(y) for y in (1960, 1970, 1980, 1990, 2000)], [42.8, 45.8, 36.1, 30.2, 24.8]); ok('men who served, 2025', (r1(2025), s[2025]), (10.7, (13957992, 129997403)))
    ok('million men who served, 1970 and 2025', (round(s[1970][0] / 1e6, 1), round(s[2025][0] / 1e6, 1)), (28.1, 14.0)); ok('civilian men in 2025 for each one in 1970', round(s[2025][1] / s[1970][1], 1), 2.1)
    a, b = by_age(1960), by_age(2025); ok('by age, 1960', [round(pct(x), 1) for x in a.values()], [49.2, 50.8, 25.3, 28.4, 8.1]); ok('by age, 1970', [round(pct(x), 1) for x in by_age(1970).values()], [34.2, 71.2, 29.8, 26.4, 25.8]); ok('by age, 2025', [round(pct(x), 1) for x in b.values()], [2.7, 7.3, 12.4, 15.6, 39.2])
    ok('men aged 35 to 39 in 1960', round(pct(old(1960, ('35 to 39',))), 1), 75.8); ok('men under 55 in 2025', round(pct(survey(2025, ('18 to 34', '35 to 54'))), 1), 5.1)
    ok('lower in every later year of the series', all(p[y] < p[q] for q, y in zip(list(p)[1:], list(p)[2:])), True)
    ok('women who served, 2025', round(pct(survey(2025, sex='women')), 1), 1.3)
    # second way: the shares the Census Bureau printed
    P = {(int(r['year']), r['of_whom']): float(r['percent']) for r in tsv('census_bureau_printed_shares.tsv')}; L, c80, c90 = later(); k = 'civilian men 16 and over'
    ok('printed for 16 and over, 1980 and 1990', (round(100 * L[1980][0] / c80, 1), round(100 * L[1990][0] / c90, 1)), (P[1980, k], P[1990, k])); ok('printed for 18 and over, 1980, 1990, 2000, 2010, 2018, within one point', all(abs(p[y] - P[y, 'men 18 and over']) < 1 for y in (1980, 1990, 2000, 2010, 2018)), True)
    everybody = sum(int(r['all_men']) for r in tsv('census_1960_1970_by_age.tsv') if r['year'] == '1970'); ok('1970 with the men then in uniform in the base, as the Bureau prints it', round(100 * s[1970][0] / everybody), P[1970, 'men 18 and over']); ok('1940, printed', P[1940, 'men 18 and over'], 9.0)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
