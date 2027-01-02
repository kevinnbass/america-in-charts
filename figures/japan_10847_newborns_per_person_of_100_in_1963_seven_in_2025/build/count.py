#!/usr/bin/env python3
"""Japan, newborns for each person of 100 or older: makes the tables from sources/ and checks the numbers of the page and the cards.
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables and with the numbers in words; exit 1 on any difference"""
import csv, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/sources/{n}', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t'))
Y = {int(r['year']): {k: int(v) for k, v in r.items() if k != 'year' and v} for r in tsv('births_deaths_and_people_of_100_by_year.tsv')}
B, D, H = 'births', 'deaths', 'people_100_or_older'
YEARS = [y for y in Y if B in Y[y]]
def per(y): return Y[y][B] / Y[y][H]
DIA = {int(r['year']): {k: int(v) for k, v in r.items() if k != 'year'} for r in tsv('diapers_by_year.tsv')}
ALONE = {r['days_until_found']: {k: int(v) for k, v in r.items() if k != 'days_until_found'} for r in tsv('died_alone_at_home_2025.tsv')}
MONTH = ['31-90', '91-180', '181-365', '366 or more']
def month(k): return sum(ALONE[d][k] for d in MONTH)
UN = tsv('un_population_by_age_japan_and_usa.tsv')
def four(c, y):
    w = o = 0
    for r in UN:
        if r['country'] == c and int(r['year']) == y:
            a = int(r['age_group'].split('-')[0].rstrip('+')); p = float(r['people_in_thousands_on_july_1'])
            if 20 <= a < 65: w += p
            if a >= 65: o += p
    return 4 * w / o
JP, US = 'Japan', 'United States of America'
def tables():
    t = {'1_newborns_for_each_person_of_100_1963_2025.tsv': [['year', 'births', 'people_of_100_or_older', 'newborns_for_each', 'deaths']] + [[y, Y[y][B], Y[y][H], f'{per(y):.2f}', Y[y][D]] for y in YEARS],
         '2_diapers_2011_2025.tsv': [['year', 'for_babies_million', 'for_adults_with_pads_million', 'for_adults_without_pads_million']] + [[y, r['baby_diapers_million'], r['adult_diapers_and_pads_million'], r['adult_pants_and_tape'] + r['adult_flat']] for y, r in DIA.items()],
         '3_people_20_to_64_for_every_four_of_65_or_older.tsv': [['country', 'year', 'people_20_to_64']] + [[c, y, f'{four(c, y):.1f}'] for c in (JP, US) for y in (1960, 2027, 2057)]}
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in t.items()}
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    ok('every year from 1963 to 2025 is there', YEARS == list(range(1963, 2026)))
    ok('men and women add up to the people of 100 in every year', all(r['men_100_or_older'] + r['women_100_or_older'] == r[H] for r in Y.values()))
    ok('newborns for each, 1963 and 2025', [f'{per(y):.2f}' for y in (1963, 2025)], ['10846.54', '6.73'])
    ok('people of 100 or older, 1963, 2025, 2026', [Y[y][H] for y in (1963, 2025, 2026)], [153, 99763, 107677])
    ok('births and deaths 1963', (Y[1963][B], Y[1963][D]), (1659521, 670770)); ok('births and deaths 2025', (Y[2025][B], Y[2025][D]), (671270, 1589533))
    ok('year with the fewest births and year with the most deaths since 1963', (min(YEARS, key=lambda y: Y[y][B]), max(YEARS, key=lambda y: Y[y][D])), (2025, 2024))
    ok('years with more deaths than births', [y for y in YEARS if Y[y][D] > Y[y][B]], [2005] + list(range(2007, 2026)))
    ok('1966', Y[1966][B], 1360974)
    ok('years with more for adults than for babies', [y for y, r in DIA.items() if r['adult_diapers_and_pads_million'] > r['baby_diapers_million']], [2023, 2024, 2025])
    ok('diapers 2025, million', (DIA[2025]['baby_diapers_million'], DIA[2025]['adult_diapers_and_pads_million'], DIA[2025]['adult_pads']), (7105, 10087, 7939))
    ok('the three kinds for adults add up, to one million', all(abs(r['adult_pads'] + r['adult_pants_and_tape'] + r['adult_flat'] - r['adult_diapers_and_pads_million']) <= 1 for r in DIA.values()))
    ok('died alone at home 2025: the days add up in every column', all(sum(v[k] for d, v in ALONE.items() if d != 'all') == ALONE['all'][k] for k in ALONE['all']))
    ok('all, 65 or older, found after more than a month, of them 65 or older', (ALONE['all']['all_ages'], ALONE['all']['65_or_older'], month('all_ages'), month('65_or_older')), (76941, 58919, 7148, 4699))
    ok('Japan, for every four of 65 or older: 1960, 2027, 2057', [f'{four(JP, y):.1f}' for y in (1960, 2027, 2057)], ['38.1', '7.1', '5.0'])
    ok('United States, the same', [f'{four(US, y):.1f}' for y in (1960, 2027, 2057)], ['23.8', '12.0', '9.1'])
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
