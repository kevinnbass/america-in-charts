#!/usr/bin/env python3
"""New Jersey's 1,005 ballots: how many came after the fix of June 2024.
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again from sources/, compares with tables, card and page; exit 1 on any difference"""
import collections, csv, json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
with open(f'{ROOT}/sources/ballots_as_listed_by_the_state.tsv', encoding='utf-8') as f: B = list(csv.DictReader(f, delimiter='\t'))
AFTER = lambda d: d > '2024-06-30'
BIG = {'2023-11-07': 'November 2023', '2024-06-04': 'Primary, June 2024', '2024-11-05': 'November 2024', '2025-06-10': 'Primary, June 2025', '2025-11-04': 'November 2025', '2026-06-02': 'Primary, June 2026'}
def groups():
    c = collections.Counter(BIG.get(b['day'], 'Smaller ones since' if AFTER(b['day']) else 'Smaller ones until then') for b in B); return dict(c)
def tables():
    e = collections.Counter((b['day'], b['file'][8:]) for b in B); p = collections.Counter(b['party'] for b in B)
    t = {'1_by_election.tsv': [['day', 'election', 'ballots', 'after_the_fix_of_june_2024']] + [[d, n, k, 'yes' if AFTER(d) else 'no'] for (d, n), k in sorted(e.items())],
         '2_by_group_as_on_the_card.tsv': [['group', 'ballots']] + [[k, v] for k, v in groups().items()],
         '3_by_party_registration_november_2026.tsv': [['party', 'ballots']] + [[k, v] for k, v in p.most_common()]}
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in t.items()}
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    a = sum(AFTER(b['day']) for b in B); ok('ballots, after the fix, until then', (len(B), a, len(B) - a), (1005, 887, 118))
    ok('elections', len({b['file'] for b in B}), 41); ok('no election in the rest of June 2024', [b['day'] for b in B if '2024-06-04' < b['day'] <= '2024-06-30'], [])
    with open(f'{ROOT}/build/card.json', encoding='utf-8') as f: c = json.load(f)
    ok('bars of the card', {r['name']: r['value'] for r in c['bars']['rows']}, groups()); ok('labels of the card', all(str(r['value']) == r['label'] for r in c['bars']['rows'])); ok('red bars', sum(r['value'] for r in c['bars']['rows'] if r.get('red')), 887)
    with open(f'{ROOT}/README.md', encoding='utf-8') as f: r = f.read()
    for k, v in groups().items(): ok('row on the page: ' + k, f'| {k} | {v} |' in r)
    for x in ('1,005', '887', '118', '41 elections'): ok('on the page: ' + x, x in r)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
