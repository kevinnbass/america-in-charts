#!/usr/bin/env python3
"""Dry states by year: makes tables/ from sources/ and tests the numbers of the post and the cards.
  python3 build/count.py           writes tables/, then tests
  python3 build/count.py --check   writes nothing; exit 1 when a number or a table has changed
Python 3, standard library only."""
import csv, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/sources/{n}.tsv', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t'))
LAWS = tsv('1_state_laws'); FIRST, LAST = 1893, 1918
def dry(year):
    """states whose dry law was adopted and not ended by the end of the year"""
    s = set()
    for r in sorted(LAWS, key=lambda r: (int(r['year']), r['event'] == 'adopted')):
        if int(r['year']) > year: break
        if r['event'] == 'adopted': assert r['state'] not in s, r; s.add(r['state'])
        else: s.remove(r['state'])
    return s
COUNT = {y: len(dry(y)) for y in range(FIRST, LAST + 1)}
DRINK = {r['when']: (int(r['percent_low']), int(r['percent_high'])) for r in tsv('4_drinking_against_the_level_before_the_ban')}
def tables():
    a = [['end_of_year', 'dry_states', 'adopted_that_year', 'ended_that_year']]
    for y in COUNT:
        ev = lambda e: ', '.join(r['state'] for r in LAWS if int(r['year']) == y and r['event'] == e)
        a.append([y, COUNT[y], ev('adopted'), ev('ended')])
    b = [['state', 'dry_law_adopted', 'in_force_from', 'note']] + sorted([s] + [[r['year'], r['in_force_from'], r['note']] for r in LAWS if r['state'] == s and r['event'] == 'adopted'][-1] for s in dry(LAST))
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in {'1_dry_states_by_year.tsv': a, '2_the_32_states.tsv': b}.items()}
def check():
    bad = []
    def ok(w, got, want=True): print('OK ' if got == want else 'BAD', w, got, '' if got == want else f'wanted {want}'); got == want or bad.append(w)
    for n, x in tables().items():
        try: t = open(f'{ROOT}/tables/{n}', encoding='utf-8').read()
        except OSError: t = None
        ok('table ' + n, t == x)
    ok('1893, 1906, end of 1918', (COUNT[1893], COUNT[1906], COUNT[1918]), (7, 3, 32))
    ok('the three of 1906', sorted(dry(1906)), ['Kansas', 'Maine', 'North Dakota'])
    ok("the League's own counts: nine in 1913, 27 in 1917", (COUNT[1913], COUNT[1917]), (9, 27))
    ok("the same 32 names as in the League's Year Book of 1919", sorted(dry(1918)), sorted(r['state'] for r in tsv('2_the_32_states_named_in_the_1919_year_book')))
    ok('every year', [COUNT[y] for y in COUNT], [7, 6, 6, 5, 5, 5, 5, 5, 5, 5, 3, 3, 3, 3, 6, 8, 9, 9, 8, 9, 9, 14, 19, 23, 27, 32])
    v = {(r['day'], r['house']): (int(r['for']), int(r['against'])) for r in tsv('3_the_vote_in_congress')}
    h14, h17 = v['1914-12-22', 'House'], v['1917-12-17', 'House']
    ok('1914: a majority, under two thirds', h14[0] > h14[1] and h14[0] * 3 < 2 * sum(h14)); ok('1917: more than two to one', h17 == (282, 128) and h17[0] > 2 * h17[1])
    ok('drinking', DRINK, {'before the ban': (100, 100), 'start of the ban': (30, 30), 'some years later': (60, 70)})
    n = [int(r['number']) for r in tsv('5_the_league_and_the_ban_in_numbers')]; ok('the other numbers', n, [250, 150, 15000, 30000, 2500000, 90, 4457941, 54085, 72673, 2965522, 14948800])
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' not in sys.argv:
        for n, x in tables().items(): open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8').write(x)
    sys.exit(check())
