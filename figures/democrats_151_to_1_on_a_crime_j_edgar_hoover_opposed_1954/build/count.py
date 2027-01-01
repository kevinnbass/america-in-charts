#!/usr/bin/env python3
"""Counts the two roll calls of August 17, 1954 by party, name by name. Writes tables/; with --check counts again and stops on any difference.
The rule: a member belongs to the party that both lists (congress-legislators and Voteview or the Senate Historical Office) give for the day.
A member without one of the two parties stands on a line of their own and is given to neither: Reams of Ohio in the House, Morse of Oregon in the Senate."""
import csv, os, sys
from collections import Counter
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PRINTED = {'House': (208, 100, 124), 'Senate': (41, 39, 16)}   # the totals as the Record prints them, pages 14851 and 14726
COUNT = {'House': {'D': (151, 1, 61), 'R': (56, 99, 63), 'I': (1, 0, 0)}, 'Senate': {'D': (37, 1, 9), 'R': (3, 38, 7), 'I': (1, 0, 0)}}
V = ('yes', 'no', 'not voting')
def read(n):
    with open(os.path.join(ROOT, 'sources', n), encoding='utf-8', newline='') as f: return list(csv.DictReader(f, delimiter='\t'))
def senate():
    who = {r['name_as_printed']: r for r in read('senators_of_august_17_1954.tsv')}; away = {r['name_as_printed']: r['what_the_page_says'] for r in read('senate_not_voting_page_14726.tsv')}; out = []
    for r in read('roll_call_senate_page_14726.tsv'):
        m = who[r['name_as_printed']]; a, b = m['party_senate_historical_office'], m['party_congress_legislators'][0]
        assert b in a.split('/'), ('the two lists differ', m)
        out.append([r['name_as_printed'], m['senator'], m['state'], b, r['vote'], away.get(r['name_as_printed'], ''), m['bioguide_id'], 'Congressional Record, August 17, 1954, page 14726; party: Senate Historical Office and congress-legislators'])
    assert set(away) == {r[0] for r in out if r[4] == 'not voting'}; assert len({r[6] for r in out}) == len(out) == 96; return out
def house():
    who = {r['name_as_printed']: r for r in read('house_members_of_august_17_1954.tsv')}; out = []
    for r in read('roll_call_house_page_14851.tsv'):
        m = who[r['name_as_printed']]; assert m['party_congress_legislators'] == m['party_voteview'], ('the two lists differ', m)
        out.append([r['name_as_printed'], m['member'], m['state'], m['party_voteview'][0], r['vote'], m['bioguide_id'], 'Congressional Record, August 17, 1954, page 14851, roll call 144; party: congress-legislators and Voteview'])
    assert len({r[5] for r in out}) == len(out) == 432; return out
def counts():
    res = {}
    for ch, rows in (('House', house()), ('Senate', senate())):
        n = Counter((r[3], r[4]) for r in rows); assert {p for p, _ in n} == {'D', 'R', 'I'}
        res[ch] = {p: tuple(n[p, v] for v in V) for p in 'DRI'}
        assert res[ch] == COUNT[ch], (ch, res[ch])
        assert tuple(sum(res[ch][p][i] for p in 'DRI') for i in range(3)) == PRINTED[ch], ('the three parts do not add up', ch)
    return res
def tables():
    c = counts(); P = (('D', 'Democrats'), ('R', 'Republicans'), ('I', 'Independent'))
    t = [[ch, n, *c[ch][p]] for ch in c for p, n in P] + [[ch, 'All, as printed in the Record', *PRINTED[ch]] for ch in c]
    return {'house_aug_17_1954.tsv': (['name_as_printed', 'member', 'state', 'party', 'vote', 'bioguide_id', 'source'], house()),
            'senate_aug_17_1954.tsv': (['name_as_printed', 'senator', 'state', 'party', 'vote', 'if_not_voting_what_the_page_says', 'bioguide_id', 'source'], senate()),
            'count_by_party.tsv': (['chamber', 'party', 'yes', 'no', 'not_voting'], t)}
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
