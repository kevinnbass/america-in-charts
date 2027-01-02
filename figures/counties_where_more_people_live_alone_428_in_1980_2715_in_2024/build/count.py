#!/usr/bin/env python3
"""Counties where more people live alone than there are homes with four or more people: makes the tables from sources/ and checks every number of the page and the cards.
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables and with the printed numbers; exit 1 on any difference
Needs Python 3 and nothing else."""
import csv, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def rows(n):
    with open(f'{ROOT}/sources/{n}', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t'))
def census(y):
    """{county code: (name, homes, people living alone, homes with four or more people)}"""
    out = {}
    for r in rows(f'counties_{y}.tsv'):
        v = [int(x) for k, x in r.items() if k.startswith('homes_')]; out[r['county_code']] = (r['name'], sum(v), v[0], sum(v[3:]))
    return out
FOUR = ('005', '006', '007', '008', '013', '014', '015', '016')
def survey(n):
    """the same, with the margin of error (90 percent) of the difference as a fifth number"""
    out = {}
    for r in rows(n):
        e = {k: int(r['E' + k]) for k in FOUR}; m = int(r['M010']) ** 2 + sum(int(r['M' + k]) ** 2 for k in FOUR if e[k])
        out[r['county_code']] = (r['name'], int(r['E001']), int(r['E010']), sum(e.values()), round(m ** .5))
    return out
FULL = {y: census(y) for y in (1980, 1990, 2000, 2010, 2020)}
NOW, Y25 = survey('counties_2020_2024.tsv'), survey('counties_2025_large_only.tsv')
ALL = {**{str(y): d for y, d in FULL.items()}, '2020-2024': NOW}
alone = lambda d: {k for k, v in d.items() if v[2] > v[3]}
AGE = {r['column']: int(r['united_states']) for r in rows('living_alone_by_age_2020_2024.tsv')}
PLACES = [('42003', 'Pittsburgh'), ('17031', 'Chicago'), ('26163', 'Detroit'), ('48113', 'Dallas'), ('48201', 'Houston'), ('04013', 'Phoenix'), ('06037', 'Los Angeles'), ('36103', 'Long Island, east'), ('36059', 'Long Island, west'), ('06059', 'Orange County, California'), ('49049', 'Provo')]
def tables():
    T = {'1_counties_by_year.tsv': [['count', 'counties', 'more_people_living_alone', 'percent_of_counties', 'homes_of_four_or_more_lead', 'equal', 'percent_of_all_homes_in_the_counties_that_turned', 'people_living_alone', 'homes_with_four_or_more', 'all_homes']] +
         [[y, len(d), len(alone(d)), f'{100 * len(alone(d)) / len(d):.1f}', sum(v[2] < v[3] for v in d.values()), sum(v[2] == v[3] for v in d.values()), f'{100 * sum(d[k][1] for k in alone(d)) / sum(v[1] for v in d.values()):.1f}', *(sum(v[i] for v in d.values()) for i in (2, 3, 1))] for y, d in ALL.items()],
         '2_places_by_year.tsv': [['place', 'county', 'count', 'people_living_alone', 'homes_with_four_or_more', 'people_alone_per_100_such_homes']] + [[p, NOW[k][0], y, d[k][2], d[k][3], round(100 * d[k][2] / d[k][3])] for k, p in PLACES for y, d in {**ALL, '2025': Y25}.items()],
         '3_every_county_1980_and_now.tsv': [['county_code', 'name', 'alone_1980', 'four_or_more_1980', 'alone_2020_2024', 'four_or_more_2020_2024', 'margin_of_error_of_the_difference', 'more_alone_1980', 'more_alone_2020_2024']] +
         [[k, (NOW.get(k) or FULL[1980][k])[0], *(FULL[1980][k][2:4] if k in FULL[1980] else ('', '')), *(NOW[k][2:5] if k in NOW else ('', '', '')), *(('yes' if d[k][2] > d[k][3] else 'no') if k in d else '' for d in (FULL[1980], NOW))] for k in sorted(FULL[1980].keys() | NOW.keys())],
         '4_living_alone_by_age_2020_2024.tsv': [['age', 'people_living_alone', 'percent_of_all_living_alone', 'adults_of_that_age', 'percent_of_that_age_living_alone']] + [[a, AGE[x], f'{100 * AGE[x] / AGE["B09021_E002"]:.1f}', AGE[t], f'{100 * AGE[x] / AGE[t]:.1f}'] for a, x, t in (('18 to 34', 'B09021_E009', 'B09021_E008'), ('35 to 64', 'B09021_E016', 'B09021_E015'), ('65 and over', 'B09021_E023', 'B09021_E022'), ('all', 'B09021_E002', 'B09021_E001'))]}
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in T.items()}
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    ok('counties in each count', [len(d) for d in ALL.values()], [3137, 3141, 3141, 3143, 3143, 3144])
    ok('homes add up to the national totals', [sum(v[1] for v in d.values()) for d in ALL.values()], [80389673, 91947410, 105480101, 116716292, 126817580, 129227496])
    ok('counties with more people living alone', [len(alone(d)) for d in ALL.values()], [428, 1217, 2054, 2446, 2578, 2715])
    ok('one in seven and six in seven', [round(7 * len(alone(ALL[y])) / len(ALL[y])) for y in ('1980', '2020-2024')], [1, 6])
    ok('more than half of the counties first in', next(y for y, d in ALL.items() if 2 * len(alone(d)) > len(d)), '2000')
    ok('homes in those counties, percent', [round(100 * sum(d[k][1] for k in alone(d)) / sum(v[1] for v in d.values())) for d in (FULL[1980], NOW)], [25, 75])
    both = FULL[1980].keys() & NOW.keys(); a, b = alone(FULL[1980]), alone(NOW); ok('same code in both, turned, turned back', [len(both), len(both & b - a), len(both & a - b)], [3116, 2281, 13])
    d = [v[2] - v[3] for v in NOW.values()]; m = [v[4] for v in NOW.values()]
    ok('beyond the margin of error: alone leads, four or more leads, too close', [sum(x > y for x, y in zip(d, m)), sum(-x > y for x, y in zip(d, m)), sum(abs(x) <= y for x, y in zip(d, m))], [2329, 242, 573])
    P = lambda k, s: s[k][2:4]
    ok('Pittsburgh', [P('42003', FULL[1980]), P('42003', NOW), P('42003', Y25)], [(136533, 140220), (200796, 84059), (216261, 78700)])
    ok('the counties of Pittsburgh, Chicago, Detroit, Dallas, Houston and Phoenix turned, beyond the margin, and stand so in 2025', all(k not in a and NOW[k][2] - NOW[k][3] > NOW[k][4] and k in alone(Y25) for k, _ in PLACES[:6]))
    ok('Pittsburgh, Chicago, Detroit and Dallas had turned in the full census of 2020, too; Houston and Phoenix had not', [k in alone(FULL[2020]) for k, _ in PLACES[:6]], [True] * 4 + [False] * 2)
    ok('Long Island, Orange County and Provo have not, beyond the margin, and stand so in 2025', all(k not in a | b and NOW[k][3] - NOW[k][2] > NOW[k][4] and k not in alone(Y25) for k, _ in PLACES[7:]))
    ok('Provo, homes of four or more for each person alone', f'{NOW["49049"][3] / NOW["49049"][2]:.1f}', '3.3')
    ok('Los Angeles', [P('06037', d)[0] > P('06037', d)[1] for d in (*ALL.values(), Y25)], [True, False, False, False, False, False, True])
    L = Y25.keys(); ok('large counties, 2025 alone', [len(L), len(alone(Y25)), len(b & L)], [839, 668, 646])
    ok('living alone: all, under 65, percent', [AGE['B09021_E002'], AGE['B09021_E009'] + AGE['B09021_E016'], round(100 * (AGE['B09021_E009'] + AGE['B09021_E016']) / AGE['B09021_E002'])], [37134720, 21820540, 59])
    F = [sum(int(r['E' + k]) for r in rows('counties_2020_2024.tsv') for k in q) for q in (FOUR[:4], FOUR)]; ok('homes of four or more: families, all, percent', [*F, round(100 * F[0] / F[1])], [28019890, 28586341, 98])
    ok('counties that stand on the other side in the 2020 census than in the survey', len([k for k in FULL[2020].keys() & NOW.keys() if (k in alone(FULL[2020])) != (k in b)]), 231)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
