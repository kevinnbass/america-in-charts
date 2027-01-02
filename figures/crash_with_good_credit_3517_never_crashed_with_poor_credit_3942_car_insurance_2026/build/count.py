#!/usr/bin/env python3
"""Works out what a crash and poor credit add to the price: tables/ out of sources/.
  python3 build/count.py            writes the tables, then tests
  python3 build/count.py --check    writes nothing; exit 1 when one digit has changed
Python 3, standard library only."""
import csv, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/{n}.tsv', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
SRC = {r['key']: r for r in tsv('sources')}; PR = tsv('sources/prices'); ST = tsv('sources/states'); OLD = tsv('sources/older_analysis'); QUO = tsv('sources/quotations')
def price(profile, credit, cover='full_coverage'): return int(next(r[cover] for r in PR if r['profile'] == profile and r['credit'] == credit))
def base(cover='full_coverage'): return price('Clean driving record', 'good', cover)
CLEAN, CRASH, POOR = base(), price('One at-fault crash', 'good'), price('Clean driving record', 'poor')
def tables():
    p = [['profile', 'credit', 'full_coverage_a_year', 'more_than_clean_and_good', 'percent_more', 'minimum_coverage_a_year', 'more_than_clean_and_good_minimum', 'percent_more_minimum']]
    for r in PR:
        f, m = int(r['full_coverage']), int(r['minimum_coverage']); b, c = base(), base('minimum_coverage')
        p.append([r['profile'], r['credit'], f, f - b, round(100 * (f - b) / b), m, m - c, round(100 * (m - c) / c)])
    s = [['place', 'credit_allowed', 'full_coverage_a_year', 'less_than_the_country', 'minimum_coverage_a_year']] + [[r['state'], r['credit_allowed'], r['full_coverage'], base() - int(r['full_coverage']), r['minimum_coverage']] for r in ST]
    o = [['profile', 'credit', 'state_mandated_coverage_a_year', 'more_than_excellent']] + [[r['profile'], r['credit'], r['minimum_coverage'], int(r['minimum_coverage']) - int(OLD[0]['minimum_coverage'])] for r in OLD]
    q = [['who', 'what_it_is_about', 'exact_words', 'source', 'address']] + [[r['who'], r['what_it_is_about'], r['exact_words'], SRC[r['source_key']]['source'], SRC[r['source_key']]['address']] for r in QUO]
    return {n: '\n'.join('\t'.join(map(str, r)) for r in t) + '\n' for n, t in (('1_prices_by_profile', p), ('2_three_states', s), ('3_older_analysis', o), ('4_quotations', q))}
def check():
    bad = []
    def ok(what, got, want):
        print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}')
        if got != want: bad.append(what)
    for n, t in tables().items():
        with open(f'{ROOT}/tables/{n}.tsv', encoding='utf-8') as f: ok(n, f.read() == t, True)
    ok('clean and good, crash and good, clean and poor', (CLEAN, CRASH, POOR), (2362, 3517, 3942))
    ok('what a crash adds, what poor credit adds', (CRASH - CLEAN, POOR - CLEAN), (1155, 1580))
    ok('never crashed with poor credit, above crashed with good credit', POOR - CRASH, 425)
    ok('the same order for minimum coverage', price('Clean driving record', 'poor', 'minimum_coverage') - price('One at-fault crash', 'good', 'minimum_coverage'), 79)
    ok('the three states are below the country', all(int(r['full_coverage']) < CLEAN for r in ST[1:]), True)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' not in sys.argv:
        os.makedirs(f'{ROOT}/tables', exist_ok=True)
        for n, t in tables().items():
            with open(f'{ROOT}/tables/{n}.tsv', 'w', encoding='utf-8') as f: f.write(t)
    sys.exit(check())
