#!/usr/bin/env python3
"""Counts the farm list of April 1914 from sources/farm_list_rows.tsv and writes tables/. Python 3, standard library only.
  python3 build/count.py           writes the tables, then tests
  python3 build/count.py --check   writes nothing; exit 1 on one changed digit"""
import csv, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/{n}.tsv', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
ROWS, WORDS = tsv('sources/farm_list_rows'), tsv('sources/passages'); SRC = {r['key']: r for r in tsv('sources') if r['key']}
PAID = [r for r in ROWS if r['board_dollars_a_month']]; GIRLS = [r for r in ROWS if r['heading'].startswith('Girls')]
NAMES, WITH = len(ROWS), len(PAID)
def out(rows): return '\n'.join('\t'.join(map(str, r)) for r in rows) + '\n'
def tables():
    a = [['state_or_office', 'names', 'with_a_sum_from_the_board', 'without_one', 'under_girls_clubs', 'under_adult_demonstration_and_boys_clubs']]
    for s in list(dict.fromkeys(r['state_or_office'] for r in ROWS)) + [None]:
        n, p, g = (sum(s in (None, r['state_or_office']) for r in x) for x in (ROWS, PAID, GIRLS)); a.append([s or 'All', n, p, n - p, g, n - g])
    b = [['day', 'who', 'exact_words', 'source', 'place', 'address']] + [[w['day'], w['who'], w['exact_words'], SRC[w['source_key']]['what'], w['place'], SRC[w['source_key']]['address']] for w in WORDS]
    c = [['person_or_group', 'from_the_board', 'from_the_Department_of_Agriculture'], ['The Harvard professor who led the rural study', '$625.00 a month', '$1.00 a month'], ['Agents on the farm list', '$5.00 to $250.00 a month, for 567 of 593', '$1.00 a year']]
    return {'1_farm_list_by_state': out(a), '2_exact_words_by_day': out(b), '3_who_paid_what': out(c)}
def check():
    bad = []
    def ok(what, got, want): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, t in tables().items():
        with open(f'{ROOT}/tables/{n}.tsv', encoding='utf-8') as f: ok(f'table {n}', f.read() == t, True)
    ok('names on the list', NAMES, 593); ok('with a sum from the board', WITH, 567); ok('under girls\' clubs', len(GIRLS), 321); ok('under adult demonstration and boys\' clubs', NAMES - len(GIRLS), 272)
    v = [float(r['board_dollars_a_month']) for r in PAID]; ok('smallest and largest monthly sum', (min(v), max(v)), (5.0, 250.0)); ok('control: all monthly sums added', round(sum(v), 2), TOTAL)
    ok('every passage has a source', all(w['source_key'] in SRC for w in WORDS), True); ok('passages', len(WORDS), 20)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
TOTAL = 27463.08
if __name__ == '__main__':
    if '--check' not in sys.argv:
        for n, t in tables().items():
            with open(f'{ROOT}/tables/{n}.tsv', 'w', encoding='utf-8') as f: f.write(t)
    sys.exit(check())
