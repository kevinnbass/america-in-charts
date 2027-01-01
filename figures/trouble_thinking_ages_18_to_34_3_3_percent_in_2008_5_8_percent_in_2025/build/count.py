#!/usr/bin/env python3
"""Serious trouble concentrating, remembering or making decisions, by age: makes the tables from the Census Bureau's own counts in sources/ (Python 3 alone).
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables, the page and the numbers of the cards; exit 1 on any difference"""
import csv, hashlib, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FILE = f'{ROOT}/sources/census_table_b18104_united_states.tsv'
AGES = ['5 to 17', '18 to 34', '35 to 64', '65 to 74', '75 and over']; YOUNG, OLD = '18 to 34', '65 to 74'; BOTH = ('men', 'women')
E, M = {}, {}
with open(FILE, encoding='utf-8') as f:
    for r in csv.DictReader(f, delimiter='\t'): (E if r['line'] == 'estimate' else M)[int(r['year'])] = {k: int(v) for k, v in r.items() if k not in ('year', 'file', 'line')}
YEARS = sorted(E)
def people(y, ages, sexes=BOTH):
    """(with the difficulty, all) in these ages"""
    ages = [ages] if isinstance(ages, str) else ages
    return tuple(sum(E[y][f'{s} {a}{w}'] for s in sexes for a in ages) for w in (' with difficulty', ''))
def share(y, ages, sexes=BOTH): a, b = people(y, ages, sexes); return 100 * a / b
def tables():
    T = {'1_ages_18_to_34_and_65_to_74_every_year.tsv': [['year', 'ages_18_to_34_with_difficulty', 'ages_18_to_34_all', 'ages_18_to_34_percent', 'ages_65_to_74_with_difficulty', 'ages_65_to_74_all', 'ages_65_to_74_percent', 'difference_points']] + [[y, *people(y, YOUNG), f'{share(y, YOUNG):.2f}', *people(y, OLD), f'{share(y, OLD):.2f}', f'{share(y, YOUNG) - share(y, OLD):.2f}'] for y in YEARS],
         '2_all_ages_percent_every_year.tsv': [['year'] + [f'ages_{a}'.replace(' ', '_') for a in AGES] + ['ages_65_and_over']] + [[y] + [f'{share(y, a):.2f}' for a in AGES] + [f'{share(y, AGES[3:]):.2f}'] for y in YEARS],
         '3_men_and_women_percent_every_year.tsv': [['year', 'men_18_to_34', 'men_65_to_74', 'women_18_to_34', 'women_65_to_74']] + [[y] + [f'{share(y, a, (s,)):.2f}' for s in BOTH for a in (YOUNG, OLD)] for y in YEARS],
         '4_margins_of_error_as_printed.tsv': [['year', 'group', 'with_difficulty', 'margin_of_error', 'all', 'margin_of_error_all']] + [[y, f'{s} {a}', E[y][f'{s} {a} with difficulty'], M[y][f'{s} {a} with difficulty'], E[y][f'{s} {a}'], M[y][f'{s} {a}']] for y in (YEARS[0], YEARS[-1]) for a in (YOUNG, OLD) for s in BOTH]}
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in T.items()}
def page_rows():
    o = [f'| {y} | {share(y, YOUNG):.2f}% | {share(y, OLD):.2f}% | {people(y, YOUNG)[0]:,} of {people(y, YOUNG)[1]:,} | {people(y, OLD)[0]:,} of {people(y, OLD)[1]:,} |' for y in YEARS]
    return o + [f'| {a} | {share(2008, a):.2f}% | {share(2025, a):.2f}% |' for a in AGES]
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    with open(f'{ROOT}/MANIFEST.sha256', encoding='utf-8') as f: pin = {l.split()[1]: l.split()[0] for l in f}
    with open(FILE, 'rb') as f: ok('the counts are unchanged', hashlib.sha256(f.read()).hexdigest() == pin['sources/' + os.path.basename(FILE)])
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    with open(f'{ROOT}/README.md', encoding='utf-8') as f: page = f.read().splitlines()
    ok('rows of the two tables on the page', [l for l in page if l.startswith('| ') and l[2].isdigit()] == page_rows())
    ok('with and without the difficulty make everybody', all(E[y][f'{s} {a}'] == E[y][f'{s} {a} with difficulty'] + E[y][f'{s} {a} no difficulty'] for y in YEARS for s in BOTH for a in AGES))
    ok('the ages make the total', all(E[y]['total'] == people(y, AGES)[1] for y in YEARS))
    ok('years', YEARS, [y for y in range(2008, 2026) if y != 2020])
    ok('2008 and 2025, one decimal', [f'{share(y, a):.1f}' for y in (2008, 2025) for a in (YOUNG, OLD)], ['3.3', '5.6', '5.8', '5.2'])
    ok('people 18 to 34', [people(y, YOUNG)[0] for y in (2008, 2025)], [2249712, 4421306])
    ok('years with the younger share higher', [y for y in YEARS if share(y, YOUNG) > share(y, OLD)], [2022, 2023, 2024, 2025])
    ok('the same for men and for women', all([y for y in YEARS if share(y, YOUNG, (s,)) > share(y, OLD, (s,))] == [2022, 2023, 2024, 2025] for s in BOTH))
    ok('years in which the younger share fell', [b for a, b in zip(YEARS, YEARS[1:]) if share(b, YOUNG) < share(a, YOUNG)], [2010, 2025])
    ok('ages from least to most, 2008', sorted(AGES, key=lambda a: share(2008, a)), ['18 to 34', '5 to 17', '35 to 64', '65 to 74', '75 and over'])
    ok('ages from least to most, 2025', sorted(AGES, key=lambda a: share(2025, a)), ['35 to 64', '65 to 74', '5 to 17', '18 to 34', '75 and over'])
    ok('65 and over higher than 18 to 34 in every year', all(share(y, AGES[3:]) > share(y, YOUNG) for y in YEARS))
    ok('65 and over, 75 and over, 2025', [f'{share(2025, AGES[3:]):.2f}', f'{share(2025, AGES[4]):.2f}'], ['7.77', '11.27'])
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
