#!/usr/bin/env python3
"""Counts every number of this page from sources/ and writes tables/.
  python3 build/count.py           writes the tables, then tests
  python3 build/count.py --check   writes nothing; exit 1 when one digit has changed
Python 3, standard library only."""
import csv, math, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/sources/{n}.tsv', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
T, PO, CO, RE, Q = (tsv(n) for n in ('tests', 'pooled', 'contracts_held_for_womens_firms', 'restaurant_grants_by_day', 'quotations'))
CI, RU = tsv('circuits_28_usc_41'), tsv('circuits_with_the_rule_ames_note_1')
NOT_STATES = {'District of Columbia', 'Puerto Rico', 'Virgin Islands', 'Guam', 'District of the Canal Zone'}
def row(n): return next(r for r in T if r['order'] == str(n))
def num(n, k): return float(row(n)[k])
def won(k): return sum(r['better'] == k for r in T)
def states():
    with_rule = {r['circuit'] for r in RU}
    return sorted(s for c in CI if c['circuit'] in with_rule for s in c['composition'].split(', ') if s not in NOT_STATES)
def grants(): return sum(int(r['grants']) for r in RE), sum(int(r['no_box_checked']) for r in RE)
def contracts(y): return next(float(r['dollars_of_that_year']) for r in CO if r['fiscal_year'] == str(y))
def tables():
    a = [['better_chance', 'tests', 'years']] + [[k, won(k), ', '.join(r['year'] for r in T if r['better'] == k)] for k in ('men', 'women', 'neither', 'split')]
    g, o = grants()
    b = [['rule', 'years', 'number', 'what']]
    b.append(['extra proof in court', '1981 to 2025', len(states()), 'states whose federal appeals courts had backed it: ' + ', '.join(states())])
    b.append(['restaurant aid', '2021', f'{o} of {g}', 'grants to a place in none of the three groups, May 7 to 26'])
    b.append(['contracts held for firms owned by women', 'fiscal 2024', f'{contracts(2024):.0f}', 'dollars of that year'])
    return {'1_who_got_the_better_chance': a, '2_the_three_rules': b}
def text(t): return '\n'.join('\t'.join(map(str, r)) for r in t) + '\n'
def check():
    bad = []
    def ok(what, got, want): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, t in tables().items():
        with open(f'{ROOT}/tables/{n}.tsv', encoding='utf-8') as f: ok(f'table {n}', f.read() == text(t), True)
    ok('tests', len(T), 13); ok('men, women, neither, split', [won(k) for k in ('men', 'women', 'neither', 'split')], [3, 6, 3, 1])
    ok('sizes, in order', [int(r['how_many']) for r in T], [1982, 130, 238, 583, 3365, 127, 363, 2108, 2106, 3254, 83000, 12000, 1293])
    ok('1986, clear of chance (1.96 standard errors)', abs(num(1, 'woman')) / 1.2 > 1.96, True); ok('1994, could be chance', abs(num(2, 'woman')) / 8.4 < 1.96, True)
    ok('2012, pay of Jennifer against John, percent', round((num(6, 'woman') / num(6, 'man') - 1) * 100), -12); ok('2024, the same', round((num(13, 'woman') / num(13, 'man') - 1) * 100), 4)
    ok('2015, the woman and the man first, percent', num(7, 'woman') + num(7, 'man'), 100.0); ok('2017', (num(8, 'woman'), num(8, 'man')), (2.9, -3.2)); ok('2010, callbacks', (num(5, 'woman'), num(5, 'man')), (32.0, 25.0))
    p = (147 + 125) / 2106; z = (147 - 125) / 1053 / math.sqrt(p * (1 - p) * 2 / 1053)
    ok('2018, 147 and 125 of 1,053', (round(14700 / 1053, 1), round(12500 / 1053, 1), num(9, 'man'), num(9, 'woman')), (14.0, 11.9, 14.0, 11.9)); ok('2018, could be chance', z < 1.96, True)
    ok('2021, answers', (num(10, 'woman'), num(10, 'man')), (33.3, 28.5)); ok('2022, United States, gap in points', num(11, 'woman'), 0.0184)
    ok('pooled, odds of a man', [r['number'] for r in PO[:3]], ['0.91', '0.97', '0.75']); ok('pooled, points', [r['number'] for r in PO[3:5]], ['-3.02', '5.13'])
    ok('states with the extra proof', len(states()), 20); ok('restaurant grants, and outside the three groups', grants(), (70657, 1))
    ok('contracts in fiscal 2024, millions', round(contracts(2024) / 1e6), 1340); ok('quotations', len(Q), 11)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' not in sys.argv[1:]:
        for n, t in tables().items():
            with open(f'{ROOT}/tables/{n}.tsv', 'w', encoding='utf-8') as f: f.write(text(t))
    sys.exit(check())
