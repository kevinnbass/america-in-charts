#!/usr/bin/env python3
"""DNA tests for parent and child at the border: makes the tables from sources/ and checks the numbers of the page and the cards.
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables and with the numbers in words; exit 1 on any difference"""
import csv, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/sources/{n}', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
V = {(r['group'], r['fiscal_year'], r['what']): int(r['value']) for r in tsv('report_rows.tsv')}
YEARS = ['2021', '2022', '2023', '2024']; ALL = '2021-2024'
def match(y): return V['tests', y, 'match']
def no(y): return V['tests', y, 'no_match']
def tests(y): return match(y) + no(y)
def people(y): return V['people', y, 'in_family_units']
TESTS, NO, PEOPLE = sum(map(tests, YEARS)), sum(map(no, YEARS)), sum(map(people, YEARS))
USED, PLACES = V['places', ALL, 'with_tests'], V['places', ALL, 'all']
def tables():
    a = [['fiscal_year', 'tests', 'biological_parent', 'not_the_biological_parent', 'people_in_family_units_southwest_border', 'note']]
    a += [[y, tests(y), match(y), no(y), people(y), 'tests only from September 12, 2021' if y == '2021' else ''] for y in YEARS] + [['all', TESTS, TESTS - NO, NO, PEOPLE, '']]
    b = [['stations_and_crossings_southwest_border', 'number'], ['used the test', USED], ['did not use it', PLACES - USED], ['all', PLACES]]
    return {n: '\n'.join('\t'.join(map(str, r)) for r in x) + '\n' for n, x in (('1_tests_by_year.tsv', a), ('2_places.tsv', b))}
def check():
    bad = []
    def ok(what, got, want): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x, True)
    ok('tests by year', [tests(y) for y in YEARS], [12, 207, 81, 14]); ok('not the parent, by year', [no(y) for y in YEARS], [8, 29, 8, 0])
    ok('tests, added up and as printed', (TESTS, V['printed', ALL, 'tests']), (314, 314)); ok('not the parent, added up and as printed', (NO, V['printed', ALL, 'no_match']), (45, 45))
    ok('share in percent', f'{100 * NO / TESTS:.1f}', '14.3'); ok('people in family units', PEOPLE, 2666367); ok('tests for every 10,000 of them', f'{1e4 * TESTS / PEOPLE:.1f}', '1.2')
    ok('people in family units by year', [people(y) for y in YEARS], [479728, 560646, 821537, 804456])
    ok('places', (USED, PLACES, PLACES - USED), (9, 95, 86)); ok('Tucson 2024', (V['tucson', '2024', 'in_family_units'], V['tucson', '2024', 'tests']), (172355, 0))
    ok('files', [V['files', 'after May 2023', k] for k in ('people_tested', 'forms_that_mention_the_test', 'forms_with_a_result')], [14, 4, 0])
    i = [V['ice', 'June 2019 to September 2021', k] for k in ('tests', 'no_match')]; ok('earlier program', (i, f'{100 * i[1] / i[0]:.1f}'), ([3516, 300], '8.5'))
    ok('passages', len(tsv('passages.tsv')), 17); print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
