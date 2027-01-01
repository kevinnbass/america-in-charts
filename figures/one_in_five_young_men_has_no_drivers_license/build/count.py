#!/usr/bin/env python3
"""Young men without a driver's license: makes the tables from sources/ and checks every number of the post.
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables and with the numbers in the post; exit 1 on any difference"""
import csv, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/sources/{n}', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t'))
LIC, POP = {}, {}
for r in tsv('licensed_drivers.tsv'): LIC[int(r['year']), int(r['age'])] = {'men': int(r['men_thousands']), 'women': int(r['women_thousands'])}
for r in tsv('population.tsv'): POP[int(r['year']), int(r['age'])] = {'men': int(r['men']) / 1000, 'women': int(r['women']) / 1000}
YEARS = range(1963, 2025)
def both(y, sex, ages=range(20, 25)): return sum(LIC[y, a][sex] for a in ages), sum(POP[y, a][sex] for a in ages)
def without(y, sex='men', ages=range(20, 25)): l, p = both(y, sex, ages); return 100 * (1 - l / p)
def survey(who='all', sex='men', age='20 to 24'): return {int(r['year']): 100 * float(r['weighted_who_do_not_drive']) / float(r['weighted_people']) for r in tsv('travel_survey_our_count.tsv') if (r['who'], r['sex'], r['age']) == (who, sex, age)}
def other(): return {r['base']: {s: 100 * (1 - both(2024, s)[0] * 1000 / int(r[s])) for s in ('men', 'women')} for r in tsv('population_2024_other_bases_20_to_24.tsv')}
def tables():
    T = {'1_without_a_license_at_20_to_24_1963_2024.tsv': [['year', 'men_percent', 'women_percent', 'men_thousands', 'women_thousands']] + [[y, f'{without(y):.1f}', f"{without(y, 'women'):.1f}"] + [f'{both(y, s)[1] - both(y, s)[0]:.0f}' for s in ('men', 'women')] for y in YEARS]}
    m, w = survey(), survey(sex='women'); T['2_do_not_drive_at_20_to_24_travel_survey.tsv'] = [['year', 'men_percent', 'women_percent']] + [[y, f'{m[y]:.1f}', f'{w[y]:.1f}'] for y in m]
    b, r = survey('born in America'), survey('rural'); T['3_born_in_america_and_rural_men_who_do_not_drive.tsv'] = [['year', 'born_in_america_percent', 'rural_percent']] + [[y, f'{b[y]:.1f}', f'{r[y]:.1f}'] for y in b]
    T['4_men_without_a_license_2024_by_population_base.tsv'] = [['base', 'men_percent', 'women_percent'], ['estimates of 2025 (used here)', f'{without(2024):.1f}', f"{without(2024, 'women'):.1f}"]] + [[k, f"{v['men']:.1f}", f"{v['women']:.1f}"] for k, v in other().items()]
    return {k: '\n'.join('\t'.join(map(str, x)) for x in v) + '\n' for k, v in T.items()}
def check():
    bad = []
    def ok(what, got, want): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x, True)
    W = {y: without(y) for y in YEARS}; O = other()
    ok('men 20 to 24 without a license, 1980 and 2024', (round(W[1980], 1), round(W[2024], 1)), (6.6, 21.9)); ok('1980 is 1 in', round(100 / W[1980]), 15)
    ok('2024 rounds to 1 in 5 on all three population bases', [round(100 / x) for x in [W[2024]] + [v['men'] for v in O.values()]], [5, 5, 5])
    ok('2024 on the other two bases', [round(v['men'], 1) for v in O.values()], [19.4, 18.9])
    low = [int(r['men']) - both(2024, 'men')[0] * 1000 for r in tsv('population_2024_other_bases_20_to_24.tsv')]; ok('men without a license in 2024: over 2 million on every base', min(low + [(both(2024, 'men')[1] - both(2024, 'men')[0]) * 1000]) > 2e6, True)
    ok('men without a license in 1980, thousands', round(both(1980, 'men')[1] - both(1980, 'men')[0]), 704)
    ok('1963 to 1983, never above 9 percent', round(max(W[y] for y in range(1963, 1984)), 1), 8.7); ok('1995 more than double 1980', (round(W[1995], 1), W[1995] > 2 * W[1980]), (14.0, True))
    ok('worst year', max((round(p, 1), y) for y, p in W.items()), (24.6, 2014)); ok('women 1980 and 2024', (round(without(1980, 'women'), 1), round(without(2024, 'women'), 1)), (15.4, 24.1))
    s = survey(); ok('travel survey, men who do not drive', [round(s[y]) for y in (1983, 1990, 1995, 2001, 2009, 2017, 2022, 2025)], [7, 10, 10, 12, 14, 18, 18, 21]); w = survey(sex='women'); ok('travel survey, women 1983 and 2025', (round(w[1983], 1), round(w[2025], 1)), (14.1, 18.4))
    b, r = survey('born in America'), survey('rural'); ok('men born in America 2001 and 2017', (round(b[2001]), round(b[2017])), (9, 16)); ok('rural men 2001 and 2017', (round(r[2001]), round(r[2017])), (6, 14))
    gap = {int(x['year']): (int(x['men']) / 1000 / both(int(x['year']), 'men')[0] - 1) * 100 for x in tsv('sum_of_the_states_20_to_24.tsv')}; print('    widest gap of the two tables, percent:', max((abs(g), y) for y, g in gap.items())); ok('the states added up agree with the national table in 1994, 2014 and 2024 within half a percent', all(abs(gap[y]) < .5 for y in (1994, 2014, 2024)), True)
    t = lambda y: round(100 - without(y, 'men', range(16, 20)), 1); ok('left out of the post: boys 16 to 19 with a license in the same table, 1980 and 2024', (t(1980), t(2024)), (71.3, 50.6))
    q = survey(age='16 to 19'); ok('left out of the post: boys 16 to 19 who drive in the survey, 1983 and 2025', (round(100 - q[1983], 1), round(100 - q[2025], 1)), (69.6, 62.5))
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
