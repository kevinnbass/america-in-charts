#!/usr/bin/env python3
"""Homes with one person: makes the tables from sources/ and tests every number of the post.
  python3 build/count.py           writes tables/*.tsv, then tests
  python3 build/count.py --check   writes nothing; exit 1 when a number or a table has changed
Python 3, standard library only. The .csv files in sources/ are the .xls files beside them, saved as text."""
import csv, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AGES = ['18_24', '25_34', '35_64', '65_74', '75']
def yearly(name, cols):
    """{year: numbers}; where a year stands twice, the first line is the Bureau's revised one"""
    a = {}
    with open(f'{ROOT}/sources/{name}', encoding='utf-8', newline='') as f:
        for r in csv.reader(f):
            m = re.fullmatch(r'((?:19|20)\d\d)[a-z]?', r[0].strip()) if r else None
            if m: a.setdefault(int(m[1]), [float(r[c].replace(',', '')) for c in cols])
    return dict(sorted(a.items()))
def tsv(n):
    with open(f'{ROOT}/sources/{n}', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t'))
def homes():
    """year -> all homes, one person, five or more (thousands), share one, share five or more, people per home"""
    return {y: dict(all=v[0], one=v[1], big=sum(v[5:8]), s1=100 * v[1] / v[0], s5=100 * sum(v[5:8]) / v[0], per=v[8]) for y, v in yearly('census_hh4.csv', range(1, 10)).items()}
def ages():
    """year -> people living alone at 18 to 64 and at 65 and older (thousands), and everybody of those ages; 2026 is our count of the survey's public file"""
    g = {a: yearly(f'census_ad3_{a}.csv', [1, 2, 5, 6]) for a in AGES}; t = yearly('census_ad3.csv', [1, 3]); out = {}
    for y, (n, alone) in t.items():
        o = [g[a][y] for a in ('65_74', '75')]; ao = sum(r[0] * r[2] + r[1] * r[3] for r in o) / 100; no = sum(r[0] + r[1] for r in o); out[y] = (alone - ao, n - no, ao, no)
    r = [x for x in tsv('march_2026_survey_file_our_count.tsv') if x['age'] not in ('under 15', '15 to 17')]; old = [x for x in r if x['age'] in ('65 to 74', '75 and over')]; young = [x for x in r if x not in old]
    f = lambda q, k: sum(float(x[k]) for x in q); out[2026] = (f(young, 'alone_thousands'), f(young, 'all_people_thousands'), f(old, 'alone_thousands'), f(old, 'all_people_thousands')); return out
def rates(): return {y: (100 * a / b, 100 * c / d) for y, (a, b, c, d) in ages().items()}
def tables():
    f = lambda x: f'{x:.1f}'; n = lambda x: f'{x:.0f}'
    o = {'1_homes_with_one_person_and_with_five_or_more_1960_2026.tsv': [['year', 'all_homes_thousands', 'one_person_thousands', 'five_or_more_thousands', 'one_person_percent', 'five_or_more_percent', 'people_per_home']] + [[y, n(v['all']), n(v['one']), n(v['big']), f(v['s1']), f(v['s5']), f"{v['per']:.2f}"] for y, v in homes().items()]}
    o['2_living_alone_by_age_1967_2026.tsv'] = [['year', 'alone_18_to_64_thousands', 'percent_of_18_to_64', 'alone_65_and_over_thousands', 'percent_of_65_and_over', 'counted_from']] + [[y, n(a), f(100 * a / b), n(c), f(100 * c / d), 'our count of the public file' if y == 2026 else 'tables AD-3'] for y, (a, b, c, d) in ages().items()]
    o['3_before_1960_historical_statistics.tsv'] = [['year', 'one_person_percent', 'five_or_more_percent']] + [[r['year'], f(100 * int(r['one']) / int(r['homes_thousands'])), f(100 * sum(int(r[k]) for k in ('five', 'six', 'seven_or_more')) / int(r['homes_thousands']))] for r in tsv('historical_statistics_series_a335_a342.tsv')]
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in o.items()}
def check():
    bad = []
    def ok(what, got, want): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x, True)
    h = homes(); a = ages(); r = rates(); A, Z = h[1960], h[2026]; m = lambda x: round(x / 1000, 1)
    ok('every year', list(h), list(range(1960, 2027)))
    ok('one person, percent, 1960, 1990, 2026', [round(h[y]['s1'], 1) for y in (1960, 1990, 2026)], [13.1, 24.6, 29.5]); ok('five or more, percent', [round(v['s5'], 1) for v in (A, Z)], [22.6, 8.5])
    ok('2026 the highest for one person and the lowest for five or more', (max(h, key=lambda y: h[y]['s1']), min(h, key=lambda y: h[y]['s5'])), (2026, 2026))
    ok('all homes, million, and the difference', (m(A['all']), m(Z['all']), m(Z['all'] - A['all'])), (52.8, 137.1, 84.3)); ok('homes with five or more, million', (m(A['big']), m(Z['big'])), (11.9, 11.7)); ok('homes with one, million', (m(A['one']), m(Z['one'])), (6.9, 40.5))
    ok('five or more minus one 1960, one minus five or more 2026, million', (m(A['big'] - A['one']), m(Z['one'] - Z['big'])), (5.0, 28.8)); ok('first year with more one-person homes than homes of five or more', min(y for y in h if h[y]['one'] > h[y]['big']), 1973)
    ok('people living alone of 100 people in homes', [round(100 * v['one'] / (v['all'] * v['per']), 1) for v in (A, Z)], [3.9, 12.0]); ok('part of the rise before 1990, percent', round(100 * (h[1990]['s1'] - A['s1']) / (Z['s1'] - A['s1'])), 70)
    ok('alone, percent, 1967 and 2026: 18 to 64, 65 and over', [round(x, 1) for y in (1967, 2026) for x in r[y]], [4.9, 23.7, 11.1, 28.0]); ok('highest year at 65 and over', max((round(v[1], 1), y) for y, v in r.items()), (31.5, 1995)); ok('part of the growth since 2010 that is 65 and over, percent', round(100 * (a[2026][2] - a[2010][2]) / (a[2026][0] + a[2026][2] - a[2010][0] - a[2010][2])), 76)
    d = [(a[2026][i] - a[1967][i]) / 1000 for i in (0, 2)]; ok('more people living alone than in 1967, million: all, 18 to 64, 65 and over', (round(sum(d)), round(d[0]), round(d[1])), (31, 17, 14)); ok('65 and over, percent of all who live alone, 1967 and 2026', [round(100 * a[y][2] / (a[y][0] + a[y][2])) for y in (1967, 2026)], [45, 45])
    ok('the age tables add up to the total', all(abs(sum(sum(q[0] * q[2] + q[1] * q[3] for q in [yearly(f'census_ad3_{g}.csv', [1, 2, 5, 6])[y]]) for g in AGES) / 100 - (a[y][0] + a[y][2])) < 150 for y in (1967, 1990, 2010, 2023)), True)
    ok('second count, 2026: our count of the public file against table HH-4, thousand', abs(sum(float(x['alone_thousands']) for x in tsv('march_2026_survey_file_our_count.tsv')) - Z['one']) < 50, True)
    c = {k: int(v) for k, v in tsv('acs_2025_b11016.tsv')[0].items() if k != 'GEO_ID'}; e = lambda *i: sum(c[f'B11016_E{k:03d}'] for k in i); ok('second survey, 2025: one person and five or more, percent', (round(100 * e(10) / e(1), 1), round(100 * e(6, 7, 8, 14, 15, 16) / e(1), 1)), (29.2, 9.2))
    b = {k: int(v) for k, v in tsv('acs_2025_b11010.tsv')[0].items() if k != 'GEO_ID'}; ok('second survey, 2025: 65 and over of all who live alone, percent', round(100 * (b['B11010_E005'] + b['B11010_E012']) / (b['B11010_E003'] + b['B11010_E010'])), 43)
    q = {x['year']: x for x in tsv('historical_statistics_series_a335_a342.tsv')}; ok('old yearbook: parts add up within 2 thousand', all(abs(sum(int(x[k]) for k in ('one', 'two', 'three', 'four', 'five', 'six', 'seven_or_more')) - int(x['homes_thousands'])) <= 2 for x in q.values()), True); ok('old yearbook, one person, percent, 1940 and 1960', [round(100 * int(q[y]['one']) / int(q[y]['homes_thousands']), 1) for y in ('1940', '1960')], [7.1, 13.1])
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' not in sys.argv:
        for n, x in tables().items():
            with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
    sys.exit(check())
