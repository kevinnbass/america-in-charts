#!/usr/bin/env python3
"""Children under five as a share of all people, in every American county with at least 250,000 people, and the members of religious groups there.
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again and compares with the tables and with the numbers of the page; exit 1 on any difference"""
from kit import rows, main
X = [r for r in rows('counties_2020_and_2025.tsv.gz')]; NOW = [r for r in X if r['date'] == '2025-07-01']; OLD = {r['fips']: int(r['people']) for r in X if r['date'] == '2020-04-01'}
share = lambda r: 100 * int(r['under_5']) / int(r['people'])
BIG = sorted((r for r in NOW if int(r['people']) >= 250000), key=lambda r: -share(r)); USA = 100 * sum(int(r['under_5']) for r in NOW) / sum(int(r['people']) for r in NOW)
JEW, LDS, CATH = 'Orthodox Judaism', 'Church of Jesus Christ of Latter-day Saints', 'Catholic Church'
Q = {r['fips']: r for r in rows('members_of_three_groups_in_the_big_counties_2020.tsv')}; COUNTRY = int(Q.pop('00000')['all_groups']); ALL = {f: int(r['all_groups']) for f, r in Q.items()}
M = {(f, g): int(r[k]) for f, r in Q.items() for g, k in ((JEW, 'orthodox_judaism'), (LDS, 'latter_day_saints'), (CATH, 'catholic_church'))}
part = lambda f, g=None: 100 * (M.get((f, g), 0) if g else ALL.get(f, 0)) / OLD[f]
FIVE = (('36087', JEW), ('49049', LDS), ('48479', CATH), ('34029', JEW), ('48215', CATH))
def both():
    """how far children and members go together over the big counties: Pearson's r, counties with a count of members only"""
    P = [(share(r), part(r['fips'])) for r in BIG if r['fips'] in ALL]; n = len(P); a, b = (sum(p[i] for p in P) / n for i in (0, 1)); s = lambda i, j: sum((p[i] - (a, b)[i]) * (p[j] - (a, b)[j]) for p in P); return n, s(0, 1) / (s(0, 0) * s(1, 1)) ** .5
def tables():
    return {'1_big_counties_by_share_of_children_under_five_2025.tsv': [['rank', 'fips', 'county', 'state', 'people', 'under_5', 'percent_under_5', 'median_age', 'members_of_any_group_percent_2020', 'orthodox_jews_percent', 'latter_day_saints_percent', 'catholics_percent']] + [[i + 1, r['fips'], r['county'], r['state'], r['people'], r['under_5'], f'{share(r):.2f}', r['median_age'], *(f'{part(r["fips"], g):.1f}' if r['fips'] in ALL else '' for g in (None, JEW, LDS, CATH))] for i, r in enumerate(BIG)],
            '2_the_five_and_their_faiths_2020.tsv': [['fips', 'county', 'group', 'members_and_their_children', 'percent_of_all_people_2020']] + [[f, next(r['county'] + ', ' + r['state'] for r in BIG if r['fips'] == f), g, M[f, g], f'{part(f, g):.1f}'] for f, g in FIVE]}
def check(ok):
    top = [(r['fips'], f'{share(r):.1f}') for r in BIG[:5]]; B = {r['fips']: r for r in BIG}
    ok('counties with 250,000 people and more', len(BIG), 294); ok('the first five', top, [('36087', '9.6'), ('49049', '7.9'), ('48479', '7.8'), ('34029', '7.6'), ('48215', '7.5')]); ok('the country', f'{USA:.1f}', '5.4')
    ok('members', [(M[f, g], f'{part(f, g):.1f}') for f, g in FIVE], [(60000, '17.7'), (546424, '82.9'), (159889, '59.9'), (50000, '7.8'), (405525, '46.6')]); ok('more than one in six', part(*FIVE[0]) > 100 / 6, True)
    ok('San Francisco and Boulder County', [f'{share(B[f]):.1f}' for f in ('06075', '08013')], ['3.9', '3.7']); ok('median age', [B[f]['median_age'] for f, _ in FIVE], ['33.1', '26.8', '31.1', '40.7', '31.7']); ok('behind Ocean County', len(BIG) - 4, 290)
    ok('the next two', [B[r['fips']]['county'] for r in BIG[5:7]], ['Bell County', 'Cumberland County']); n, r = both(); ok('children and members of any group, big counties with a count', (n, f'{r:.2f}'), (288, '0.34'))
    ok('members of any group: the five, Manhattan, the country', ([f'{part(f):.0f}' for f, _ in FIVE], f'{part("36061"):.0f}', f'{100 * COUNTRY / sum(OLD.values()):.0f}'), (['64', '89', '69', '41', '61'], '52', '49')); ok('Manhattan, children under five', f'{share(B["36061"]):.1f}', '3.8')
    ok('Catholics in Rockland and Ocean', [f'{part(f, CATH):.0f}' for f in ('36087', '34029')], ['32', '25'])
if __name__ == '__main__': main(tables, check)
