#!/usr/bin/env python3
"""Adds up the votes for the party's candidates for President. Writes tables/; with --check counts again and stops on any difference."""
import csv, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SAID = {2008: 6818, 2012: 9399, 2016: 74401, 2020: 85685, 2024: 148175}
def read(n):
    with open(os.path.join(ROOT, 'sources', n), encoding='utf-8', newline='') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
def votes():
    v = {}
    for r in read('votes_2008_2020.tsv'): v[int(r['year'])] = v.get(int(r['year']), 0) + int(r['votes'])
    s = read('votes_2024_by_state.tsv'); assert len({r['state'] for r in s}) == len(s) == 21
    v[2024] = sum(int(r['votes']) for r in s); assert v == SAID, v; return v
Q = {r['key']: r['words_as_the_page_prints_them'] for r in read('passages.tsv')}
def tables():
    s = read('votes_2024_by_state.tsv'); g = {}
    for r in s: a = g.setdefault(r['paper'], [0, 0]); a[0] += 1; a[1] += int(r['votes'])
    note = {2012: 'two candidates of the party, 7,791 and 1,608', 2024: 'at least; 21 states only'}
    return {'1_votes_by_year.tsv': (['year', 'votes', 'note'], [[y, n, note.get(y, 'whole country')] for y, n in votes().items()]),
            '2_votes_2024_by_paper.tsv': (['paper', 'states', 'votes'], [[k, *a] for k, a in g.items()] + [['together', sum(a[0] for a in g.values()), sum(a[1] for a in g.values())]])}
if __name__ == '__main__':
    bad = 0; os.makedirs(os.path.join(ROOT, 'tables'), exist_ok=True)
    for n, (head, rows) in tables().items():
        p = os.path.join(ROOT, 'tables', n); t = ''.join('\t'.join(map(str, r)) + '\n' for r in [head] + rows)
        if '--check' in sys.argv: ok = open(p, encoding='utf-8', newline='').read() == t; bad += not ok; print('same' if ok else 'DIFFERENT', n)
        else: open(p, 'w', encoding='utf-8', newline='').write(t); print('written', n)
    sys.exit(bad and 1)
