#!/usr/bin/env python3
"""Sumter County, Florida, and Utah County, Utah: everybody by age on July 1, 2025.
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again and compares with the tables and with the numbers of the page; exit 1 on any difference"""
from kit import rows, main
X = rows('counties_2020_and_2025.tsv.gz'); NOW = {r['fips']: r for r in X if r['date'] == '2025-07-01'}; OLD = {r['fips']: r for r in X if r['date'] == '2020-04-01'}
AGES = [k for k in X[0] if k.startswith('age_') and k != 'aged_65_plus']; SUM, UT = NOW['12119'], NOW['49049']; n = lambda r, k: int(r[k])
NAMES = ['under 5', '5-9', '10-14', '15-19', '20-24', '25-29', '30-34', '35-39', '40-44', '45-49', '50-54', '55-59', '60-64', '65-69', '70-74', '75-79', '80-84', '85 and older']
usa = lambda D, k: sum(n(r, k) for r in D.values()); per100 = lambda D: 100 * usa(D, 'under_18') / usa(D, 'aged_65_plus')
SAINTS = rows('latter_day_saints_utah_county_2020.tsv')[0]
def tables():
    return {'1_two_counties_by_age_2025.tsv': [['age', 'sumter_county_florida', 'percent', 'utah_county_utah', 'percent', 'united_states', 'percent']] + [[a, n(SUM, k), f'{100 * n(SUM, k) / n(SUM, "people"):.1f}', n(UT, k), f'{100 * n(UT, k) / n(UT, "people"):.1f}', usa(NOW, k), f'{100 * usa(NOW, k) / usa(NOW, "people"):.1f}'] for a, k in zip(NAMES, AGES)],
            '2_children_and_old_people.tsv': [['place', 'date', 'people', 'under_5', 'under_18', 'aged_65_plus', 'median_age']] + [[r['county'] + ', ' + r['state'], r['date'], r['people'], r['under_5'], r['under_18'], r['aged_65_plus'], r['median_age']] for r in (OLD['12119'], SUM, OLD['49049'], UT)] + [['United States', d, usa(D, 'people'), usa(D, 'under_5'), usa(D, 'under_18'), usa(D, 'aged_65_plus'), ''] for d, D in (('2020-04-01', OLD), ('2025-07-01', NOW))]}
def check(ok):
    ok('ages add up', [sum(n(r, k) for k in AGES) == n(r, 'people') for r in (SUM, UT)], [True, True]); ok('Sumter: 65 and older, under 18, under five', (n(SUM, 'aged_65_plus'), n(SUM, 'under_18'), n(SUM, 'under_5')), (90822, 12009, 3150)); ok('old people for every child, more than seven', f'{n(SUM, "aged_65_plus") / n(SUM, "under_18"):.1f}', '7.6')
    ok('Utah County: under 18, 65 and older', (n(UT, 'under_18'), n(UT, 'aged_65_plus')), (226526, 67099)); ok('children for every old person, more than three', f'{n(UT, "under_18") / n(UT, "aged_65_plus"):.2f}', '3.38'); ok('median age', (SUM['median_age'], UT['median_age']), ('68.3', '26.8'))
    big = sorted((r for r in NOW.values() if n(r, 'people') >= 250000), key=lambda r: -n(r, 'under_5') / n(r, 'people')); ok('big counties, and the place of Utah County by share of small children', (len(big), [r['fips'] for r in big].index('49049') + 1), (294, 2))
    ok('children for every 100 people aged 65 and older', (round(per100(OLD)), round(per100(NOW))), (133, 111)); ok('Latter-day Saints, percent of all people', f'{100 * int(SAINTS["members_and_children"]) / n(OLD["49049"], "people"):.0f}', '83')
    ok('Sumter is the oldest county with more than 1,000 people', max((r for r in NOW.values() if n(r, 'people') > 1000), key=lambda r: float(r['median_age']))['fips'], '12119'); ok('people', (n(SUM, 'people'), n(UT, 'people')), PEOPLE); ok('of the big counties, the youngest', min(big, key=lambda r: float(r['median_age']))['fips'], '49049')
PEOPLE = (157772, 759859)
if __name__ == '__main__': main(tables, check)
