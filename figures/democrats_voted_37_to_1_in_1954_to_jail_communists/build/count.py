#!/usr/bin/env python3
"""Counts the two roll calls of August 17, 1954 by party. Writes tables/; with --check counts again and stops on any difference."""
import csv, os, sys
from collections import Counter
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SENATE = {('D', 'yes'): 37, ('D', 'no'): 1, ('I', 'yes'): 1, ('R', 'yes'): 3, ('R', 'no'): 38, ('D', 'not voting'): 9, ('R', 'not voting'): 7}
HOUSE = {('D', 'yes'): 151, ('D', 'no'): 1, ('I', 'yes'): 1, ('R', 'yes'): 56, ('R', 'no'): 99, ('D', 'not voting'): 61, ('R', 'not voting'): 63}
def read(n):
    with open(os.path.join(ROOT, 'sources', n), encoding='utf-8', newline='') as f: return list(csv.DictReader(f, delimiter='\t'))
def senate():
    who = {r['name_as_printed']: r for r in read('senators_of_august_17_1954.tsv')}; away = {r['name_as_printed']: r['what_the_page_says'] for r in read('senate_not_voting_page_14726.tsv')}; out = []
    for r in read('roll_call_senate_page_14726.tsv'):
        m = who[r['name_as_printed']]; a, b = m['party_senate_historical_office'], m['party_congress_legislators'][0]
        assert b in a.split('/'), ('the two lists differ', m)
        out.append([r['name_as_printed'], m['senator'], m['state'], m['class'], b, r['vote'], away.get(r['name_as_printed'], ''), m['bioguide_id'], 'Congressional Record, August 17, 1954, page 14726; party: Senate Historical Office and congress-legislators'])
    assert set(away) == {r[0] for r in out if r[5] == 'not voting'}; return out
def house():
    who = {r['name_as_printed']: r for r in read('house_members_of_august_17_1954.tsv')}; out = []
    for r in read('roll_call_house_page_14851.tsv'):
        m = who[r['name_as_printed']]; assert m['party_congress_legislators'] == m['party_voteview'], ('the two lists differ', m)
        out.append([r['name_as_printed'], m['member'], m['state'], m['party_voteview'][0], r['vote'], m['bioguide_id'], 'Congressional Record, August 17, 1954, page 14851, roll call 144; party: congress-legislators and Voteview'])
    return out
def tables():
    s, h = senate(), house(); cs, ch = Counter((r[4], r[5]) for r in s), Counter((r[3], r[4]) for r in h)
    assert cs == SENATE and ch == HOUSE, (cs, ch)
    assert len({r[7] for r in s}) == 96 and len({r[5] for r in h}) == 432
    was = {(r[2], r[3]): r for r in s}; now = []
    for r in sorted(read('senate_gov_two_seats.tsv'), key=lambda r: r['state']):
        o = was[r['state'], str({'Class I': 1, 'Class III': 3}[r['class']])]
        now.append([r['state'], r['class'], o[1], o[4], o[5], r['senator'], r['party'], r['file_last_updated'], 'https://www.senate.gov/general/contact_information/senators_cfm.xml'])
    P = (('D', 'Democrats'), ('R', 'Republicans'), ('I', 'Independents'))
    c = [[w, n, d[p, 'yes'], d[p, 'no'], d[p, 'not voting']] for w, d in (('Senate', cs), ('House', ch)) for p, n in P]
    return {'senate_aug_17_1954.tsv': (['name_as_printed', 'senator', 'state', 'class', 'party', 'vote', 'if_not_voting_what_the_page_says', 'bioguide_id', 'source'], s),
            'house_aug_17_1954.tsv': (['name_as_printed', 'member', 'state', 'party', 'vote', 'bioguide_id', 'source'], h),
            'count_by_party.tsv': (['chamber', 'party', 'yes', 'no', 'not_voting'], c),
            'seats_now.tsv': (['state', 'class', 'senator_1954', 'party_1954', 'vote_august_17_1954', 'senator_in_the_file', 'party_in_the_file', 'file_last_updated', 'source'], now)}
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
