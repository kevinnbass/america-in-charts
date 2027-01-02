#!/usr/bin/env python3
"""The titles that were dropped and kept, and the 860 titles of 2012: makes the tables from sources/ (Python 3 alone).
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables and the page; exit 1 on any difference"""
import csv, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def read(n):
    with open(f'{ROOT}/sources/{n}', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
ALL = [(r['title'], r['cards'].split(','), float(r['mean'])) for r in read('titles_860.tsv')]
MARK = {t: m for t, c, m in ALL}
EXTRA = [r['title'] for r in read('nine_extra_titles.tsv')]
DID = [(r['title'], r['what_the_makers_did']) for r in read('dropped_and_kept.tsv')]
DROPPED, KEPT = [t for t, d in DID if d == 'dropped'], [t for t, d in DID if d == 'kept']
SAID = {(r['report'], r['passage']) for r in read('passages.tsv')}
SHOWN = ['Surgeon', 'Professional Babysitter', 'Day Care Aide', 'Bartender', 'Panhandler', 'Street Corner Drug Dealer']
def said(rep, words): return any(r == rep and words in p for r, p in SAID)
def tables():
    T = {'1_dropped_and_kept.tsv': [['title', 'for_the_survey_of_2012', 'average_mark_2012_1_to_9']] + [[t, d, MARK.get(t, 'not on the list')] for t, d in DID],
         '2_marks_2012.tsv': [['title_on_the_card', 'average_mark_1_to_9']] + [[t, MARK[t]] for t in SHOWN],
         '3_from_740_to_860_titles.tsv': [['step', 'titles']] + [['On the list of 1989', 740], ['Dropped in all', 99], ['New titles added', 219], ['On the list of 2012', 740 - 99 + 219]]}
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in T.items()}
def page_rows(): return ['| ' + ' | '.join(l.split('\t')) + ' |' for x in tables().values() for l in x.splitlines()[1:]]
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    with open(f'{ROOT}/README.md', encoding='utf-8') as f: page = [l for l in f.read().splitlines() if l.startswith('| ') and not l.startswith(('| Title', '| Step'))]
    ok('rows of the three tables on the page', page == page_rows())
    ok('titles, all different', [len(ALL), len({t.lower() for t in MARK})], [860, 860])
    ok('740 - 99 + 219', 740 - 99 + 219, len(ALL))
    ok('titles on every pack of cards', sum(len(c) == 12 for _, c, _ in ALL), 20)
    ok('titles on one pack only, by pack', [sum(c == [str(k)] for _, c, _ in ALL) for k in range(1, 13)], [70] * 12)
    ok('dropped titles still on the list of 2012', [t for t in DROPPED if t.lower() in {x.lower() for x in MARK}], [])
    ok('any title with housewife, retiree, prostitute, homemaker, mother, father', [t for t in MARK if re.search(r'housewi|retire|prostit|home.?mak|mother|father', t, re.I)], [])
    ok('kept titles on the list of 2012 and among the nine', [t in MARK and t in EXTRA for t in KEPT], [True, True])
    o = sorted((m, t) for t, m in MARK.items())
    ok('last, second to last, first', [o[0], o[1], o[-1]], [(1.9, 'Street Corner Drug Dealer'), (2.1, 'Panhandler'), (7.7, 'Surgeon')])
    ok('no tie at either end', [o[2][0] > 2.1, o[-2][0] < 7.7], [True, True])
    ok('the passages', [said('124', 'we dropped seven titles'), said('124', 'but kept two (“panhandler” and “street corner drug dealer”)'), said('124', '740 titles'), said('124', 'dropped 99 titles'), said('124', 'added 219 new titles'), said('122', 'were not recognized occupations')], [True] * 6)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
