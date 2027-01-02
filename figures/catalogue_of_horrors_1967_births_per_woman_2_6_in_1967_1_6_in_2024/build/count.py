#!/usr/bin/env python3
"""Births, homes and men's incomes since the list of 1967: makes the tables from sources/ and checks every number of the page and the cards.
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables and with the printed numbers; exit 1 on any difference
Needs Python 3 and nothing else."""
import csv, json, os, re, sys, zipfile
from datetime import date
from xml.etree import ElementTree as ET
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def book(name, sheet):
    """rows of one sheet of an official workbook that begin with a year: {year: [cells after it]}; where a year stands twice, the upper row (the newer method)"""
    with zipfile.ZipFile(f'{ROOT}/sources/{name}') as z:
        words = [''.join(t.text or '' for t in s.findall('.//{*}t')) for s in ET.fromstring(z.read('xl/sharedStrings.xml')).findall('{*}si')]
        rid = next(next(v for k, v in s.attrib.items() if k.endswith('}id')) for s in ET.fromstring(z.read('xl/workbook.xml')).findall('.//{*}sheet') if s.get('name') == sheet)
        path = next(r.get('Target') for r in ET.fromstring(z.read('xl/_rels/workbook.xml.rels')) if r.get('Id') == rid)
        root = ET.fromstring(z.read('xl/' + path.lstrip('/').removeprefix('xl/')))
    out = {}
    for row in root.findall('.//{*}row'):
        v = [words[int(c.findtext('{*}v'))] if c.get('t') == 's' else c.findtext('{*}v') for c in row.findall('{*}c') if c.findtext('{*}v') is not None]
        m = re.fullmatch(r'((?:19|20)\d\d)(?:\.0)?(?: \(\d+\))*', v[0].strip()) if v else None
        if m: out.setdefault(int(m[1]), v[1:])
    return out
def bank(name):
    with open(f'{ROOT}/sources/{name}', encoding='utf-8') as f: return {int(r['date']): r['value'] for r in json.load(f)[1] if r['value'] is not None}
def tsv(n):
    with open(f'{ROOT}/{n}', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
BIRTHS = bank('wb_tfr_usa.json'); PEOPLE = {y: int(v) for y, v in bank('wb_pop_usa.json').items()}
HOMES = {y: float(r[0]) for y, r in book('starts_cust.xlsx', 'Annual').items()}
MEN = {y: int(float(r[2])) for y, r in book('p36ar.xlsx', 'p36').items()}
LINE = 2.1
def tables():
    T = {'1_births_per_woman_1960_to_2024.tsv': [['year', 'births_per_woman', 'at_or_above_2_1']] + [[y, f'{v:.3f}', 'yes' if v >= LINE else 'no'] for y, v in sorted(BIRTHS.items())],
         '2_homes_started_and_people.tsv': [['year', 'homes_started_thousands', 'residents', 'homes_started_per_1000_residents']] + [[y, f'{HOMES[y]:.1f}', PEOPLE[y], f'{HOMES[y] * 1e6 / PEOPLE[y]:.2f}'] for y in sorted(HOMES) if y in PEOPLE],
         '3_median_income_of_men_working_full_time_2025_dollars.tsv': [['year', 'median_income_2025_dollars']] + [[y, v] for y, v in sorted(MEN.items())]}
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in T.items()}
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    ok('every year of births, 1960 to 2024', sorted(BIRTHS) == list(range(1960, 2025)))
    ok('births per woman, 1960, 1967, 1971, 1972, 1976, 2024', [f'{BIRTHS[y]:.2f}' for y in (1960, 1967, 1971, 1972, 1976, 2024)], ['3.65', '2.56', '2.27', '2.01', '1.74', '1.63'])
    ok('first year below 2.1', min(y for y, v in BIRTHS.items() if v < LINE), 1972)
    ok('years from 1973 to 2024', len([y for y in BIRTHS if y > 1972]), 52); ok('of them at or above 2.1', [y for y in sorted(BIRTHS) if y > 1972 and BIRTHS[y] >= LINE], [2006, 2007])
    ok('homes started, 1967, 1972 and 2025, thousands', [HOMES[y] for y in (1967, 1972, 2025)], [1291.6, 2356.6, 1355.8])
    ok('more people in 2025 than in 1967, millions', round((PEOPLE[2025] - PEOPLE[1967]) / 1e6), 143)
    ok('homes started per 1,000 residents, 1967 and 2025', [f'{HOMES[y] * 1e6 / PEOPLE[y]:.1f}' for y in (1967, 2025)], ['6.5', '4.0'])
    ok('years with fewer homes started per resident than 1967, of 1960 to 2025', len([y for y in HOMES if y in PEOPLE and HOMES[y] / PEOPLE[y] < HOMES[1967] / PEOPLE[1967]]), 42)
    ok('men working full time, 2025 dollars', [MEN[y] for y in (1955, 1967, 1973, 2025)], [41640, 57380, 69470, 77340])
    ok('growth 1955 to 1973, 1973 to 2025, 1967 to 2025, percent', [round(100 * MEN[b] / MEN[a] - 100) for a, b in ((1955, 1973), (1973, 2025), (1967, 2025))], [67, 11, 35])
    ok('days from the stamp to the report', (date(1972, 3, 27) - date(1972, 3, 18)).days, 9)
    p = ' '.join(r['exact_words'] for r in tsv('sources/passages.tsv'))
    ok('the words of the post and the cards stand in the passages', all(w in p for w in ('a catalogue of horrors', 'attractive substitutes for family interests', '"child-tax"', 'welcome and plan for a stabilized population', 'forced sterilisation campaign', 'at least twenty-four languages', 'over 10,000 teachers annually')))
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
