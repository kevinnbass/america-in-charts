#!/usr/bin/env python3
"""Which pieces of The New York Times tell of its lawsuit and which of its Amazon license: makes the tables from sources/articles.tsv.
  python3 build/count.py           writes the tables, then tests
  python3 build/count.py --check   writes nothing; exit 1 when a digit or a word has changed
Python 3, standard library only."""
import csv, os, sys
from datetime import date
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/{n}.tsv', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
ART = tsv('sources/articles')
def group(g): return [a for a in ART if a['group'] == g]
NAMED, TEN, SIDE = group('named'), group('ten'), group('side')
COLS = ['date', 'headline', 'tells_of_the_lawsuit', 'tells_of_the_amazon_license', 'address']
def day(s, short=False):
    d = date.fromisoformat(s); m = d.strftime('%B'); return f'{dict(August="Aug.", September="Sept.", November="Nov.", December="Dec.").get(m, m) if short else m} {d.day}, {d.year}'
def text(rows): return '\n'.join('\t'.join(r) for r in rows) + '\n'
def tables():
    n = lambda rows, c: str(sum(a[c] == 'yes' for a in rows)); S, D = COLS[2], COLS[3]
    return {'1_ten_stories_with_the_lawsuit_and_not_the_license': text([COLS] + [[a[c] for c in COLS] for a in NAMED + SIDE]),
            '2_ten_pieces_that_tell_of_the_license': text([COLS] + [[a[c] for c in COLS] for a in TEN]),
            '3_totals': text([['group', 'pieces', 'tell_of_the_lawsuit', 'tell_of_the_amazon_license'], ['stories that name Amazon, on the card', str(len(NAMED)), n(NAMED, S), n(NAMED, D)], ['one more story, Amazon a side point', str(len(SIDE)), n(SIDE, S), n(SIDE, D)], ['pieces that tell of the Amazon license', str(len(TEN)), n(TEN, S), n(TEN, D)]])}
def check():
    bad = []
    def ok(what, got, want): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for k, v in tables().items():
        with open(f'{ROOT}/tables/{k}.tsv', encoding='utf-8') as f: ok(k, f.read() == v, True)
    ok('stories on the card', len(NAMED), 10); ok('of them with the lawsuit', sum(a['tells_of_the_lawsuit'] == 'yes' for a in NAMED), 10); ok('of them with the license', sum(a['tells_of_the_amazon_license'] == 'yes' for a in NAMED), 0)
    ok('pieces with the license', sum(a['tells_of_the_amazon_license'] == 'yes' for a in TEN), 10); ok('of them with the lawsuit', sum(a['tells_of_the_lawsuit'] == 'yes' for a in TEN), 9)
    ok('Amazon in the headline or the address', sum('amazon' in (a['headline'] + a['address']).lower() for a in NAMED), 10); ok('Amazon in the headline', sum('Amazon' in a['headline'] for a in NAMED), 6)
    ok('days', [a['date'] for a in NAMED], ['2025-06-27', '2025-11-03', '2025-12-02', '2026-01-29', '2026-04-20', '2026-06-19', '2026-06-30', '2026-07-30', '2026-10-29', '2026-12-03'])
    ok('each address carries its day', all(a['date'].replace('-', '/') in a['address'] for a in ART), True); ok('no address twice', len({a['address'] for a in ART}), 21)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' not in sys.argv[1:]:
        for k, v in tables().items():
            with open(f'{ROOT}/tables/{k}.tsv', 'w', encoding='utf-8') as f: f.write(v)
    sys.exit(check())
