#!/usr/bin/env python3
"""Who reaches 65: makes the tables from the official rows in sources/ (Python 3 alone).
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables, the page and the numbers of the text and cards; exit 1 on any difference"""
import csv, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def rows(n, d='sources'):
    with open(f'{ROOT}/{d}/{n}', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t'))
YEARS = range(1960, 2025); PEERS = ['CAN', 'GBR', 'FRA', 'DEU', 'ITA', 'JPN']; THREE = ['DZA', 'ALB', 'CHL']
REACH = {s: {(r['code'], y): float(r[str(y)]) for r in rows(f'world_bank_reaching_65_{s}_1960_2024.tsv') for y in YEARS} for s in ('boys', 'girls')}
NAME = {r['code']: r['country'] for r in rows('world_bank_reaching_65_boys_1960_2024.tsv')}
RICH = {r['code']: r for r in rows('world_bank_people_and_economy_2024.tsv')}
def miss(c, y, s='boys'): return 100 - REACH[s][c, y]
def peers(y, s='boys'): return sum(miss(c, y, s) for c in PEERS) / 6
def gap(y, s='boys'): return miss('USA', y, s) - peers(y, s)
def rank(s, among=None): return 1 + sum(miss(c, 2024, s) < miss('USA', 2024, s) for c in (among or NAME))
BIG = [c for c in NAME if RICH[c]['people'] and float(RICH[c]['people']) >= 1e6]
LOST = {(r['code'], r['sex'], r['cause_code']): float(r['years_lost_per_100000']) for r in rows('oecd_years_of_life_lost_before_75_2023.tsv')}
FIVE = ['CAN', 'GBR', 'FRA', 'ITA', 'JPN']
CAUSES = [('_T', 'All causes'), ('CICDEXTC', 'Everything that is not illness (external causes)'), ('CICDACCD', 'Accidents, all'), ('CICDPOSN', 'of these: accidental poisoning'), ('CICDTRAC', 'of these: transport accidents'), ('CICDHOCD', 'Homicide (assault)'), ('CICDHARM', 'Suicide'), ('CICDCIRC', 'Heart and circulation'), ('CICDNEOP', 'Cancer and other tumors'), ('CICDENDO', 'Diabetes and metabolism'), ('CICDCVID', 'Covid')]
def lost(k, sex='M'):
    """America, mean of the five, times, share of the whole difference in percent"""
    m = lambda q: sum(LOST[c, sex, q] for c in FIVE) / 5; u = LOST['USA', sex, k]; return u, m(k), u / m(k), 100 * (u - m(k)) / (LOST['USA', sex, '_T'] - m('_T'))
def tables():
    R = sorted(NAME, key=lambda c: miss(c, 2024)); f = lambda x: f'{x:.2f}'
    T = {'1_boys_and_girls_who_miss_65_217_countries_2024.tsv': [['place_boys', 'country', 'boys_of_100_who_miss_65', 'girls_of_100_who_miss_65', 'place_girls', 'people', 'gdp_per_person_dollars']] +
         [[1 + sum(miss(d, 2024) < miss(c, 2024) for d in NAME), NAME[c], f(miss(c, 2024)), f(miss(c, 2024, 'girls')), 1 + sum(miss(d, 2024, 'girls') < miss(c, 2024, 'girls') for d in NAME), RICH[c]['people'], RICH[c]['gdp_per_person_current_dollars'] and round(float(RICH[c]['gdp_per_person_current_dollars']))] for c in R],
         '2_boys_who_miss_65_every_year_1960_2024.tsv': [['year', 'United States'] + [NAME[c] for c in THREE + PEERS] + ['average_of_the_six', 'america_behind_the_six', 'girls_america_behind_the_six']] + [[y, f(miss('USA', y))] + [f(miss(c, y)) for c in THREE + PEERS] + [f(peers(y)), f(gap(y)), f(gap(y, 'girls'))] for y in YEARS],
         '3_years_of_life_lost_before_75_by_cause_2023.tsv': [['sex', 'cause', 'america_per_100000', 'average_of_the_five', 'times', 'percent_of_the_difference']] + [[{'M': 'men', 'F': 'women'}[s], n, f'{u:.1f}', f'{m:.1f}', f'{t:.1f}', f'{p:.1f}'] for s in 'MF' for k, n in CAUSES for u, m, t, p in [lost(k, s)]],
         '4_other_life_tables_boys_who_miss_65.tsv': [['who', 'country', 'year', 'boys_of_100_who_miss_65']] + [[r['who'], NAME[r['code']], r['year'], f(100 - float(r['survivors_at_65_of_100000']) / 1000)] for r in rows('other_life_tables_boys_reaching_65.tsv')]}
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in T.items()}
def page_rows():
    o = [f'| {NAME[c]} | {miss(c, 2024):.1f} | {miss(c, 2024, "girls"):.1f} |' for c in ['ITA', 'JPN', 'CAN', 'GBR', 'DEU', 'FRA', 'CHL', 'ALB', 'DZA', 'USA']]
    o += [f'| {y} | {miss("USA", y):.1f} | {miss("DZA", y):.1f} | {miss("ALB", y):.1f} | {miss("CHL", y):.1f} | {peers(y):.1f} | {gap(y):.1f} |' for y in (1960, 1970, 1980, 1990, 2000, 2010, 2015, 2019, 2020, 2021, 2022, 2023, 2024)]
    return o + [f'| {n} | {u:,.0f} | {m:,.0f} | {t:.1f} | {p:.0f}% |' for k, n in CAUSES for u, m, t, p in [lost(k)]]
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    with open(f'{ROOT}/README.md', encoding='utf-8') as f: page = set(f.read().splitlines())
    ok('rows on the page', [r for r in page_rows() if r not in page], [])
    w = lambda c, y: round(miss(c, y))
    ok('2024, of 100 boys: America, Algeria, Albania, Chile, Italy, Japan', [w(c, 2024) for c in ('USA', 'DZA', 'ALB', 'CHL', 'ITA', 'JPN')], [19, 16, 15, 14, 9, 10])
    ok('1960: Algeria, America', [w('DZA', 1960), w('USA', 1960)], [76, 36])
    ok('years in which Algeria is ahead of America', [y for y in YEARS if miss('DZA', y) < miss('USA', y)], list(range(2010, 2025)))
    ok('2019, all three ahead', all(miss(c, 2019) < miss('USA', 2019) for c in THREE))
    ok('behind the six, 1980 and 2024', [round(gap(1980)), round(gap(2024))], [3, 7])
    ok('last of the seven in 1980 and 2024', all(miss(c, y) < miss('USA', y) for c in PEERS for y in (1980, 2024)))
    ok('place of America, boys, girls, of', [rank('boys'), rank('girls'), len(NAME)], [70, 83, 217])
    ok('place among countries of a million or more', [rank('boys', BIG), len(BIG)], [49, 160])
    g = lambda c: float(RICH[c]['gdp_per_person_current_dollars']); ok('economy per person, times Algeria', round(g('USA') / g('DZA')), 15)
    ok('largest economy', max(NAME, key=lambda c: float(RICH[c]['gdp_current_dollars'] or 0)), 'USA')
    ok('years lost before 75, times: all, poisoning, murder', [round(lost(k)[2], 1) for k in ('_T', 'CICDPOSN', 'CICDHOCD')], [1.8, 5.1, 16.8])
    ok('accidents, murder and suicide, percent of the difference, men and women', [round(sum(lost(k, s)[3] for k in ('CICDACCD', 'CICDHOCD', 'CICDHARM'))) for s in 'MF'], [56, 34])
    o = {(r['who'], r['code'], r['year']): 100 - float(r['survivors_at_65_of_100000']) / 1000 for r in rows('other_life_tables_boys_reaching_65.tsv')}
    ok('WHO 2023: all three ahead', all(o['WHO', c, '2023'] < o['WHO', 'USA', '2023'] for c in THREE)); ok('WHO 2019: all three ahead', all(o['WHO', c, '2019'] < o['WHO', 'USA', '2019'] for c in THREE))
    ok('Eurostat, Albania 2024', round(o['Eurostat', 'ALB', '2024'], 1), 14.5)
    ok('2024 is the best year for American boys', min(YEARS, key=lambda y: miss('USA', y)), 2024)
    ok('places behind America, boys', sum(miss(c, 2024) > miss('USA', 2024) for c in NAME), 147)
    ok('gap to the six, girls', round(gap(2024, 'girls'), 1), 4.7)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
    if '--rows' in sys.argv: print('\n'.join(page_rows()))
