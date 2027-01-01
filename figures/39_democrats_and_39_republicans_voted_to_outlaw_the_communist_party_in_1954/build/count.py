#!/usr/bin/env python3
"""Counts the two roll calls of August 19, 1954 by party and works out the cash in dollars of 2026. Writes tables/; with --check counts again and stops on any difference."""
import csv, os, sys
from collections import Counter
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SENATE = {('D', 'yes'): 39, ('R', 'yes'): 39, ('I', 'yes'): 1, ('D', 'not voting'): 8, ('R', 'not voting'): 9}
HOUSE = {('D', 'yes'): 143, ('R', 'yes'): 121, ('I', 'yes'): 1, ('D', 'no'): 1, ('R', 'no'): 1, ('D', 'not voting'): 69, ('R', 'not voting'): 95}
def read(n):
    with open(os.path.join(ROOT, 'sources', n), encoding='utf-8', newline='') as f: return list(csv.DictReader(f, delimiter='\t'))
def senate():
    who = {r['name_as_printed']: r for r in read('senators_of_august_17_1954.tsv')}; out = []
    for r in read('roll_call_senate_page_15121.tsv'):
        m = who[r['name_as_printed']]; a, b = m['party_senate_historical_office'], m['party_congress_legislators'][0]
        assert b in a.split('/'), ('the two lists differ', m)
        out.append([r['name_as_printed'], m['senator'], m['state'], b, r['vote'], m['bioguide_id'], 'Congressional Record, August 19, 1954, page 15121; party: Senate Historical Office and congress-legislators'])
    assert len({r[5] for r in out}) == 96; return sorted(out, key=lambda r: (r[4] != 'yes', r[3], r[0]))
def house():
    who = {r['name_as_printed']: r for r in read('house_members_of_august_17_1954.tsv')}; out = []
    for r in read('roll_call_house_page_15237.tsv'):
        m = who[r['name_as_printed']]; assert m['party_congress_legislators'] == m['party_voteview'], ('the two lists differ', m)
        out.append([r['name_as_printed'], m['member'], m['state'], m['party_voteview'][0], r['vote'], m['bioguide_id'], 'Congressional Record, August 19, 1954, pages 15236 and 15237, roll call 147; party: congress-legislators and Voteview'])
    assert len({r[5] for r in out}) == 431; return out
def tables():
    s, h = senate(), house(); cs, ch = Counter((r[3], r[4]) for r in s), Counter((r[3], r[4]) for r in h)
    assert cs == SENATE and ch == HOUSE, (cs, ch)
    P = (('D', 'Democrats'), ('R', 'Republicans'), ('I', 'Independents')); V = ('yes', 'no', 'not voting')
    c = [[w, n] + [d[p, v] for v in V] for w, d in (('Senate', cs), ('House', ch)) for p, n in P]
    for w, d in (('Senate', cs), ('House', ch)): c.append([w, 'all'] + [sum(d[p, v] for p, _ in P) for v in V])
    i = {r['year']: float(r['consumer_price_index_1982_84_is_100']) for r in read('price_index.tsv')}
    a, b = 5780000, 28000000 - 5780000; x, y = round(a * i['2026'] / i['1968']), round(b * i['2026'] / i['1980'])
    assert x + y > 140000000
    m = [['to April 1968', a, 1968, i['1968'], i['2026'], x], ['after April 1968', b, 1980, i['1980'], i['2026'], y], ['all', a + b, '', '', '', x + y]]
    t = [[r['what'], r['from'], r['to'], r['note']] for r in read('on_one_calendar.tsv')]
    head = ['name_as_printed', 'member', 'state', 'party', 'vote', 'bioguide_id', 'source']
    return {'1_count_by_party.tsv': (['chamber', 'party', 'yes', 'no', 'not_voting'], c), '2_senate_august_19_1954.tsv': (head, s), '3_house_august_19_1954.tsv': (head, h),
            '4_soviet_cash_in_dollars_of_2026.tsv': (['part', 'dollars_of_the_day', 'prices_of', 'index_then', 'index_2026', 'dollars_of_2026'], m), '5_on_one_calendar.tsv': (['what', 'from', 'to', 'note'], t)}
def text(head, rows): return ''.join('\t'.join(map(str, r)) + '\n' for r in [head] + rows)
if __name__ == '__main__':
    bad = 0
    for n, (head, rows) in tables().items():
        p = os.path.join(ROOT, 'tables', n); t = text(head, rows)
        if '--check' in sys.argv:
            ok = open(p, encoding='utf-8', newline='').read() == t; bad += not ok; print('same' if ok else 'DIFFERENT', n)
        else:
            with open(p, 'w', encoding='utf-8', newline='') as f: f.write(t)
            print('written', n, len(rows))
    sys.exit(bad and 1)
