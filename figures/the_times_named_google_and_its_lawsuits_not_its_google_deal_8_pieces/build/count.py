#!/usr/bin/env python3
"""Which of the eight New York Times pieces name Google, tell of a lawsuit and tell of the Google deal: makes the tables from sources/articles.tsv.
  python3 build/count.py           writes the tables, then tests
  python3 build/count.py --check   writes nothing; exit 1 when a digit or a word has changed
  python3 build/count.py --check release=FILE press_gazette=FILE   also looks up the quotations in pages that you saved yourself
Python 3, standard library only."""
import csv, html, os, re, sys
from datetime import date
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/{n}.tsv', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
ART, QUO = tsv('sources/articles'), tsv('sources/short_quotations')
COLS = ['date', 'kind', 'headline', 'names_google', 'where_google_stands', 'tells_of_a_suit', 'whom_it_says_the_times_sued', 'tells_of_the_google_deal', 'address']
def day(s): d = date.fromisoformat(s); return f'{d.strftime("%B")} {d.day}, {d.year}'
def words(about): return next(q['exact_words'] for q in QUO if q['about'] == about)
def yes(c, rows=ART): return sum(a[c] == 'yes' for a in rows)
def days_between(): return (date(2026, 12, 29) - date(2026, 12, 15)).days
def text(rows): return '\n'.join('\t'.join(r) for r in rows) + '\n'
def tables():
    row = lambda n, r: [n, str(len(r))] + [str(yes(c, r)) for c in ('names_google', 'tells_of_a_suit', 'tells_of_the_google_deal')]
    return {'1_eight_pieces': text([COLS] + [[a[c] for c in COLS] for a in ART]),
            '2_totals': text([['group', 'pieces', 'name_google', 'tell_of_a_suit', 'tell_of_the_google_deal']] + [row(k, [a for a in ART if a['kind'] == k]) for k in ('news', 'opinion')] + [row('all', ART)]),
            '3_short_quotations': text([list(QUO[0])] + [list(q.values()) for q in QUO])}
def plain(s): return ' '.join(html.unescape(re.sub(r'<[^>]+>', '', s)).translate(str.maketrans({'\u2019': "'", '\u2018': "'", '\u201c': '"', '\u201d': '"', '\u00a0': ' '})).split())
def check(files):
    bad = []
    def ok(what, got, want): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for k, v in tables().items():
        with open(f'{ROOT}/tables/{k}.tsv', encoding='utf-8') as f: ok(k, f.read() == v, True)
    ok('pieces', len(ART), 8); ok('opinion pieces', sum(a['kind'] == 'opinion' for a in ART), 1)
    ok('name Google', yes('names_google'), 8); ok('tell of a lawsuit', yes('tells_of_a_suit'), 8); ok('tell of the Google deal', yes('tells_of_the_google_deal'), 0)
    ok('tell only of the suit against OpenAI', sum(a['whom_it_says_the_times_sued'] == 'OpenAI' for a in ART), 2)
    ok('days', [a['date'][-2:] for a in ART], ['21', '22', '24', '24', '28', '29', '30', '30']); ok('days from the release to the article', days_between(), 14)
    ok('each address carries its day', all(a['date'].replace('-', '/') in a['address'] for a in ART), True); ok('no address twice', len({a['address'] for a in ART}), 8)
    with open(f'{ROOT}/README.md', encoding='utf-8') as f: readme = f.read()
    ok('each piece is in the README', all(f"| {day(a['date'])} | [{a['headline']}]({a['address']})" in readme for a in ART), True); ok('each quotation is in the README', all(q['exact_words'] in readme for q in QUO), True)
    for k, p in files:
        with open(p, encoding='utf-8') as f: ok(f'{k}: the quotation is in the saved page', plain(words({'release': 'the deal', 'press_gazette': 'who pays'}[k])) in plain(f.read()), True)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    a = sys.argv[1:]
    if '--check' not in a:
        for k, v in tables().items():
            with open(f'{ROOT}/tables/{k}.tsv', 'w', encoding='utf-8') as f: f.write(v)
    sys.exit(check([x.split('=', 1) for x in a if '=' in x]))
