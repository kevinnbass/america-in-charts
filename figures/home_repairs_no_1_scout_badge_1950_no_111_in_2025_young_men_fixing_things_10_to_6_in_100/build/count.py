#!/usr/bin/env python3
"""Scout badges, repairs and games: makes the tables from sources/ and checks the numbers of the page and the cards.
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables and with the numbers in words; exit 1 on any difference"""
import csv, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/sources/{n}', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t'))
D = tsv('diaries_by_year_sex_age.tsv'); MORE = tsv('diaries_men_15_to_34_more_groups.tsv')
B = {}
for q in tsv('badges_by_year.tsv'): B.setdefault(q['badge'], {})[int(q['year'])] = tuple(int(q[k]) if q[k] else None for k in ('earned', 'rank', 'of'))
HOME = B['Home Repairs']; LIST = tsv('badges_ranked_2025.tsv'); OWN = tsv('home_ownership_under_35.tsv')
AGES = ['15-19', '20-24', '25-29', '30-34', '35-39', '40-44', '45-49', '50-54', '55-59', '60-64', '65-69', '70-74', '75-79', '80+']
SPAN = {'15 to 24': (0, 2), '15 to 34': (0, 4), '35 to 64': (4, 10), '65 and older': (10, 14), '65 to 74': (10, 12), 'all': (0, 14)}
STEPS = [(2003, 2005), (2006, 2008), (2009, 2011), (2012, 2014), (2015, 2017), (2018, 2019), (2021, 2022), (2023, 2025)]   # 2020 is left out
def pct(hw, w, s2): p = hw / w; return 100 * p, 196 * (p * (1 - p) * s2 / w ** 2) ** .5   # share and an approximate 95% margin from the weights
def share(what, years, age='15 to 34', sex='men'):
    a, b = SPAN[age]; q = [r for r in D if years[0] <= int(r['year']) <= years[1] and r['year'] != '2020' and r['sex'] == sex and r['age'] in AGES[a:b]]
    add = lambda k: sum(float(r[k]) for r in q); p, m = pct(add('weight_' + what), add('weight'), add('sum_of_squared_weights'))
    return p, m, int(add('diaries_' + what)), int(add('diaries'))
def own(a, b): v = [float(r['percent_of_householders_under_35_who_own']) for r in OWN if a <= int(r['year']) <= b]; return sum(v) / len(v)
def tables():
    T = {}; n = lambda y: f'{y[0]}-{y[1]}'
    T['1_repairs_and_games_men_15_to_34.tsv'] = [['years', 'repairs_percent', 'margin', 'games_percent', 'margin', 'diaries_repairs', 'diaries_games', 'diaries']]
    for y in STEPS: r, g = share('repairs', y), share('games', y); T['1_repairs_and_games_men_15_to_34.tsv'].append([n(y), f'{r[0]:.1f}', f'{r[1]:.1f}', f'{g[0]:.1f}', f'{g[1]:.1f}', r[2], g[2], r[3]])
    T['2_by_age_and_sex.tsv'] = [['what', 'who', 'years', 'percent', 'margin', 'diaries_with_it', 'diaries']]
    for w in ('repairs', 'games'):
        for s, ages in (('men', ('15 to 34', '35 to 64', '65 and older', 'all')), ('women', ('15 to 34', 'all'))):
            for a in ages:
                for y in ((2003, 2005), (2023, 2025)): p = share(w, y, a, s); T['2_by_age_and_sex.tsv'].append([w, f'{s} {a}', n(y), f'{p[0]:.1f}', f'{p[1]:.1f}', p[2], p[3]])
    T['3_work_on_a_car.tsv'] = [['who', 'years', 'percent', 'margin', 'diaries_with_it', 'diaries']]
    for a in ('15 to 24', '65 to 74', 'all'):
        for y in ((2003, 2005), (2021, 2025), (2023, 2025)): p = share('car', y, a); T['3_work_on_a_car.tsv'].append(['men ' + a, n(y), f'{p[0]:.1f}', f'{p[1]:.1f}', p[2], p[3]])
    T['4_home_repairs_badge_every_year.tsv'] = [['year', 'earned', 'rank', 'of']] + [[y, *('' if v is None else v for v in HOME[y])] for y in sorted(HOME)]
    T['5_every_single_year_men_15_to_34.tsv'] = [['year', 'repairs_percent', 'margin', 'games_percent', 'margin', 'diaries']]
    for y in range(2003, 2026):
        if y != 2020: r, g = share('repairs', (y, y)), share('games', (y, y)); T['5_every_single_year_men_15_to_34.tsv'].append([y, f'{r[0]:.1f}', f'{r[1]:.1f}', f'{g[0]:.1f}', f'{g[1]:.1f}', r[3]])
    T['6_more_groups_men_15_to_34.tsv'] = [['group', 'years', 'percent', 'margin', 'diaries_with_it', 'diaries']]
    for r in MORE: p = pct(float(r['weight_hit']), float(r['weight']), float(r['sum_of_squared_weights'])); T['6_more_groups_men_15_to_34.tsv'].append([r['group'], r['years'], f'{p[0]:.1f}', f'{p[1]:.1f}', r['diaries_hit'], r['diaries']])
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in T.items()}
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    ok('diaries in all', sum(int(r['diaries']) for r in D), 258954)
    ok('men 15 to 34, repairs', [round(share('repairs', y)[0]) for y in STEPS], [10, 9, 9, 7, 8, 6, 6, 6]); ok('men 15 to 34, games', [round(share('games', y)[0]) for y in STEPS], [16, 17, 19, 22, 24, 25, 33, 34])
    E = ((2003, 2005), (2023, 2025)); ok('men 35 to 64, repairs', [round(share('repairs', y, '35 to 64')[0]) for y in E], [17, 11]); ok('men 65 and older, repairs', [round(share('repairs', y, '65 and older')[0]) for y in E], [18, 18])
    c = {(a, y): share('car', y, a)[0] for a in ('15 to 24', '65 to 74') for y in ((2003, 2005), (2021, 2025))}; ok('car, the ages', [f'{v:.1f}' for v in c.values()], ['4.5', '2.0', '4.9', '5.8'])
    ok('car, more than twice', c['65 to 74', (2021, 2025)] > 2 * c['15 to 24', (2021, 2025)])
    ok('years with Home Repairs at number one', [y for y in sorted(HOME) if HOME[y][1] == 1], list(range(1946, 1958))); ok('1950', HOME[1950], (54297, 1, 111)); ok('2025', HOME[2025], (None, 111, 141))
    ok('1950, ahead of First Aid, Cooking, Swimming', [B[k][1950][0] for k in ('First Aid', 'Cooking', 'Swimming')], [38102, 33439, 32047])
    req = [r['required_for_eagle_april_1950'] for r in tsv('eagle_badges_april_1950.tsv')]; ok('required for Eagle in April 1950', [k in req for k in ('First Aid', 'Cooking', 'Swimming', 'Home Repairs')], [True, True, True, False])
    ok('badges on the list of 2025', len(LIST), 141); ok('the first 14 are on the Eagle list', all(r['on_the_eagle_list'] for r in LIST[:14])); ok('number 15', (LIST[14]['badge'], LIST[14]['rank_2025'], LIST[14]['on_the_eagle_list']), ('Fingerprinting', '15', ''))
    ok('Home Repairs in the list', [(r['rank_2025'], r['rank_2024']) for r in LIST if r['badge'] == 'Home Repairs'], [('111', '112')])
    ok('owners under 35, mean of the quarters', [f'{own(*y):.1f}' for y in E], ['42.5', '37.6'])
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
