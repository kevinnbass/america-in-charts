#!/usr/bin/env python3
"""Counts the House vote of August 19, 1954 (roll call 147) by party, out of sources/.
  python3 -IB build/count_v2.py           writes the two tables
  python3 -IB build/count_v2.py --check   counts again and stops on any difference"""
import csv, sys
from collections import Counter
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
PRINTED = {'yes': 265, 'no': 2, 'not voting': 164}      # the Record's own totals, page 15236
def read(n): return list(csv.DictReader(open(ROOT / 'sources' / n, encoding='utf-8', newline=''), delimiter='\t'))
who = {r['name_as_printed']: r for r in read('house_members_of_august_17_1954.tsv')}
out = []
for r in read('roll_call_house_pages_15236_15237.tsv'):
    m = who[r['name_as_printed']]
    if m['party_congress_legislators'] != m['party_voteview']: sys.exit(f'FAIL: the two lists of parties differ: {m}')
    out.append([r['name_as_printed'], m['member'], m['state'], m['party_voteview'], r['vote'], m['bioguide_id']])
if Counter(r[4] for r in out) != PRINTED: sys.exit(f'FAIL: the names give {Counter(r[4] for r in out)}, the Record prints {PRINTED}')
if len({r[5] for r in out}) != len(out): sys.exit('FAIL: a member stands there twice')
c = Counter((r[3], r[4]) for r in out)
count = [[p, v, c[p, v]] for p in ('Democrat', 'Republican', 'Independent') for v in PRINTED]
count += [['All', 'yes', PRINTED['yes']], ['All', 'no', PRINTED['no']], ['All', 'yes or no', PRINTED['yes'] + PRINTED['no']], ['All', 'not voting', PRINTED['not voting']]]
bad = []
for n, rows in (('house_aug_19_1954.tsv', [['name_as_printed', 'member', 'state', 'party', 'vote', 'bioguide_id']] + out), ('count_by_party_aug_19_1954.tsv', [['party', 'vote', 'members']] + count)):
    t = ''.join('\t'.join(map(str, r)) + '\n' for r in rows); p = ROOT / 'tables' / n
    if '--check' not in sys.argv: p.write_text(t, encoding='utf-8')
    elif p.read_text(encoding='utf-8') != t: bad.append(n)
if bad: sys.exit('FAIL: not what the sources give: ' + ', '.join(bad))
print('PASS: ' + ', '.join(f'{p} {v} {n}' for p, v, n in count))
