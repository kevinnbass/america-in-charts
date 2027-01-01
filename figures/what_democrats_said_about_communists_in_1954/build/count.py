#!/usr/bin/env python3
"""Counts the sponsors of 1954 and the House vote of November 21, 2025 by party, and writes the table of quotations.
Writes tables/; with --check counts again and stops on any difference."""
import csv, os, sys
from collections import Counter
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SPONSORS = {'Democrat': 20, 'Independent': 1}
HOUSE = {('D', 'Yea'): 86, ('D', 'Nay'): 98, ('D', 'Present'): 2, ('D', 'Not Voting'): 27, ('R', 'Yea'): 199, ('R', 'Not Voting'): 20}
def read(n):
    with open(os.path.join(ROOT, 'sources', n), encoding='utf-8', newline='') as f: return list(csv.DictReader(f, delimiter='\t'))
def sponsors(): return read('sponsors_page_14208.tsv')
def house():
    r = read('roll_call_305_november_21_2025.tsv'); assert len({x['name_id'] for x in r}) == len(r) == 432; return Counter((x['party'], x['vote']) for x in r)
def tables():
    s = sponsors(); assert Counter(r['party_congress_legislators'] for r in s) == SPONSORS and len({r['bioguide_id'] for r in s}) == 21
    h = house(); assert h == HOUSE, h
    q = read('quotations.tsv')
    return {'1_what_they_said_1954.tsv': (list(q[0]), [list(r.values()) for r in q]),
            '2_the_21_first_sponsors_1954.tsv': (list(s[0]) + ['source'], [list(r.values()) + ['Congressional Record, August 12, 1954, page 14208'] for r in s]),
            '3_house_vote_november_21_2025.tsv': (['party', 'yes', 'no', 'present', 'not_voting', 'source'],
                [[n, h[p, 'Yea'], h[p, 'Nay'], h[p, 'Present'], h[p, 'Not Voting'], 'https://clerk.house.gov/evs/2025/roll305.xml'] for p, n in (('D', 'Democrats'), ('R', 'Republicans'))])}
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
