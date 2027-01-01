#!/usr/bin/env python3
"""Women who had never given birth: makes the tables from the official rows in sources/ (Python 3 alone).
  python3 build/count.py               writes tables/*.tsv
  python3 build/count.py --check       counts again, compares with the tables, the page and the numbers of the cards; exit 1 on any difference
  python3 build/count.py --book FILE   compares the rows in sources/ with the Census Bureau's workbook h1.xlsx, downloaded by you"""
import csv, hashlib, os, re, sys, zipfile
from xml.etree import ElementTree as ET
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def rows(n):
    with open(f'{ROOT}/sources/{n}', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t'))
H1, T1 = rows('census_historical_table_1_rows.tsv'), rows('census_june_2024_table_1_rows.tsv')
D = {(int(q['year']), q['age'][:8]): (float(q['percent_childless']), int(q['women_thousands'])) for q in H1 if q['percent_childless'] != 'N'}
YEARS = sorted({y for y, _ in D}); AGES = ['15 to 19', '20 to 24', '25 to 29', '30 to 34', '35 to 39', '40 to 44']; ALL = '15 to 44'; A, Z = YEARS[0], YEARS[-1]
def never(y, age=ALL): return D[y, age][0]
def women(y, ages=(ALL,)): return sum(D[y, a][1] for a in ages)
def had(y, ages=(ALL,)): """thousands of women who had given birth, from the rounded share"""; return sum(D[y, a][1] * (100 - D[y, a][0]) / 100 for a in ages)
def mix(y, ages, weights=None): w = weights or y; return sum(D[y, a][0] * D[w, a][1] for a in ages) / sum(D[w, a][1] for a in ages)
def error(y, age=ALL): p, n = D[y, age]; return (4390 / (n * 1000) * p * (100 - p)) ** .5
TW = AGES[1:3]
def tables():
    T = {'1_never_given_birth_every_survey_1990_2024.tsv': [['june_of', 'women_15_to_44_thousands', 'never_given_birth_percent', 'never_given_birth_thousands', 'had_given_birth_thousands', 'without_teenagers_20_to_44_percent']] + [[y, women(y), never(y), f'{women(y) - had(y):.0f}', f'{had(y):.0f}', f'{mix(y, AGES[1:]):.1f}'] for y in YEARS],
         '2_never_given_birth_percent_by_age_1990_2024.tsv': [['june_of'] + [a.replace(' ', '_') for a in AGES]] + [[y] + [never(y, a) for a in AGES] for y in YEARS],
         '3_women_in_their_twenties_1990_2024.tsv': [['june_of', 'women_20_to_29_thousands', 'had_given_birth_thousands', 'had_given_birth_percent']] + [[y, women(y, TW), f'{had(y, TW):.0f}', f'{100 - mix(y, TW):.1f}'] for y in YEARS]}
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in T.items()}
def page_rows():
    return [f'| {y} | {never(y)}% | {women(y) / 1000:.1f} million | {(women(y) - had(y)) / 1000:.1f} million | {mix(y, AGES[1:]):.1f}% | {women(y, TW) / 1000:.1f} million | {had(y, TW) / 1000:.1f} million |' for y in YEARS] + [f'| {a} | {never(A, a)}% | {never(Z, a)}% | {never(Z, a) - never(A, a):+.1f} |' for a in AGES]
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    with open(f'{ROOT}/README.md', encoding='utf-8') as f: page = f.read()
    ok('rows of the two tables on the page', [l for l in page.splitlines() if re.match(r'\| (19|20)\d\d \||\| \d\d to \d\d \|', l)] == page_rows())
    ok('every survey, women 15 to 44', [never(y) for y in YEARS], [41.6, 41.2, 42.0, 41.8, 42.2, 42.8, 43.8, 44.6, 45.1, 45.7, 47.1, 46.5, 47.6, 48.6, 49.8, 52.8, 52.5, 54.1])
    ok('the years', YEARS, [1990, 1992, 1994, 1995, 1998] + list(range(2000, 2026, 2)))
    ok('below the survey before', [y for x, y in zip(YEARS, YEARS[1:]) if never(y) < never(x)], [1992, 1995, 2012, 2022])
    ok('surveys above half', [y for y in YEARS if never(y) > 50], [2020, 2022, 2024])
    ok('the age groups give the share of all, within 0.1', all(abs(mix(y, AGES) - never(y)) < .1 for y in YEARS))
    ok('the age groups give the number of all women, within 3 thousand', all(abs(women(y, AGES) - women(y)) <= 3 for y in YEARS))
    t = {q['age'][:8]: (float(q['percent_with_no_child_ever_born']), int(q['women_thousands'])) for q in T1}
    ok('the 2024 table says the same', all(t[a] == D[Z, a] for a in [ALL] + AGES))
    ok('women in their twenties who had given birth, millions', [f'{had(y, TW) / 1000:.1f}' for y in (A, Z)], ['9.4', '5.6'])
    ok('women in their twenties, millions', [f'{women(y, TW) / 1000:.1f}' for y in (A, Z)], ['19.8', '21.4'])
    ok('without teenagers, percent', [f'{mix(y, AGES[1:]):.1f}' for y in (A, Z)], ['33.0', '45.6'])
    ok('2024 with the ages of 1990, percent', f'{mix(Z, AGES, A):.1f}', '53.6')
    ok('by age, 1990 and 2024', [[never(y, a) for y in (A, Z)] for a in AGES], [[91.9, 97.8], [64.6, 85.0], [42.1, 63.0], [25.7, 40.3], [17.7, 23.2], [16.0, 18.8]])
    ok('range of 2024 at 90 percent', [f'{never(Z) + k * 1.645 * error(Z):.1f}' for k in (-1, 1)], ['53.4', '54.8'])
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
def book(path):
    with open(path, 'rb') as f: sha = hashlib.sha256(f.read()).hexdigest()
    pin = {q['sha256_of_the_official_file'] for q in rows('../sources.tsv')}; print('the same file as used here' if sha in pin else 'another edition of the file')
    with zipfile.ZipFile(path) as z: s = ET.fromstring(z.read('xl/worksheets/sheet1.xml')); c = {e.get('r'): (e.get('t'), e.findtext('{*}v')) for e in s.iterfind('.//{*}c')}
    bad = 0
    for q in H1:
        for v, cell in ((q['percent_childless'], q['percent_cell']), (q['women_thousands'], q['women_cell'])):
            if v != 'N' and (c[cell][0] == 's' or round(float(c[cell][1]), 1) != float(v)): bad += 1; print('DIFFERENT', q['year'], q['age'], cell, v, c[cell])
    print('ALL CELLS EQUAL' if not bad else f'{bad} DIFFERENT'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    if '--book' in sys.argv: sys.exit(book(sys.argv[sys.argv.index('--book') + 1]))
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
