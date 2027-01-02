#!/usr/bin/env python3
"""Counts the proxy votes on House roll call 549 of December 23, 2022 (Python 3, nothing else needed).

Reads sources/proxy_list_as_printed.txt and sources/roll_call_549.tsv and writes the tables.
--check counts again and stops if one character of a table differs."""
import csv, os, re, sys
from collections import Counter
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# The list prints two names otherwise than the Clerk does.
SAME = {'Good': 'Good (VA)', 'Maloney, Sean P.': 'Maloney, Sean'}

def roll():
    with open(f'{ROOT}/sources/roll_call_549.tsv', encoding='utf-8') as f: return {r['name_plain']: r for r in csv.DictReader(f, delimiter='\t')}

def proxies():
    """One pair (absent member, member who cast the vote) for each entry. A line that begins with a bracket belongs to the line above."""
    with open(f'{ROOT}/sources/proxy_list_as_printed.txt', encoding='utf-8') as f: lines = [l.strip() for l in f][1:]
    entries = []
    for l in filter(None, lines):
        if l.startswith('('): entries[-1] += ' ' + l
        else: entries.append(l)
    out = []
    for e in entries:
        m = re.match(r'^(.+? \([A-Z]{2}\)) \((.+?)\)?$', e) or re.match(r'^(.+?) \((.+?)\)?$', e)
        a, b = m.groups()
        if b.count('(') > b.count(')'): b += ')'
        out.append((SAME.get(a, a), b))
    return out

def count():
    R, pairs = roll(), proxies(); by = dict(pairs)
    for a, b in pairs: assert a in R and b in R, (a, b)
    assert len(by) == len(pairs), 'a member stands twice in the list'
    votes = [['member', 'party', 'state', 'vote', 'cast_by']] + [[n, r['party'], r['state'], r['vote'], by.get(n, 'nobody' if r['vote'] == 'Not Voting' else 'the member')] for n, r in R.items()]
    held = Counter(b for _, b in pairs)
    carriers = [['member', 'party', 'state', 'own_vote', 'votes_cast_for_others', 'for_whom']] + [[n, R[n]['party'], R[n]['state'], R[n]['vote'], str(k), '; '.join(a for a, b in pairs if b == n)] for n, k in sorted(held.items(), key=lambda x: (-x[1], x[0]))]
    voted = [n for n, r in R.items() if r['vote'] != 'Not Voting']; top = [n for n, k in held.items() if k == 10]
    C = lambda p, names: str(sum(R[n]['party'] == p for n in names)); own = [n for n in voted if n not in by]
    s = [['what', 'all', 'Democrats', 'Republicans']]
    for w, names in (('Members on the roll call', list(R)), ('Votes cast, "present" among them', voted), ('Votes cast by another member (by proxy)', list(by)), ('Votes cast by the member', own), ('Not voting', [n for n in R if n not in voted]), ('Members who cast votes for others', list(held)), ('Members who cast ten votes for others, the most the rule allowed', top)): s.append([w, str(len(names)), C('D', names), C('R', names)])
    for v in ('Yea', 'Nay', 'Present'): names = [n for n in by if R[n]['vote'] == v]; s.append([f'By proxy: {v}', str(len(names)), C('D', names), C('R', names)])
    s.append(['Votes cast by those with ten, their own among them', str(sum(held[n] + 1 for n in top)), str(sum(held[n] + 1 for n in top if R[n]['party'] == 'D')), str(sum(held[n] + 1 for n in top if R[n]['party'] == 'R'))])
    s.append(['Carried votes for others and stands on the list as absent too', '; '.join(n for n in held if n in by), '', ''])
    return {'votes.tsv': votes, 'carriers.tsv': carriers, 'summary.tsv': s}

if __name__ == '__main__':
    bad = 0
    for name, rows in count().items():
        text = ''.join('\t'.join(r) + '\n' for r in rows); path = f'{ROOT}/tables/{name}'
        if '--check' in sys.argv:
            same = open(path, encoding='utf-8').read() == text; bad += not same; print('ok  ' if same else 'DIFFERS', name)
        else: open(path, 'w', encoding='utf-8').write(text); print('written', name)
    sys.exit(1 if bad else 0)
