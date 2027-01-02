#!/usr/bin/env python3
"""From May 26 to November 10, 1944: makes the tables from sources/ and tests every day, number and quotation.
  python3 build/count.py           writes the tables, then tests
  python3 build/count.py --check   writes nothing; exit 1 when something has changed
  python3 build/count.py --check chapter_8=FILE summary=FILE endo=FILE   also compares a copy that you saved yourself with the fingerprint in sources.tsv
Python 3, standard library only."""
import csv, hashlib, os, re, sys
from datetime import date
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/{n}.tsv', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
SRC = {r['key']: r for r in tsv('sources')}; PAS = tsv('sources/passages'); DAY = tsv('sources/days'); NUM = tsv('sources/numbers')
def has(key, page, words): return any((p['source_key'], p['page']) == (key, page) and words in p['exact_words'] for p in PAS)
def passage(what): return next(p['exact_words'] for p in PAS if p['what'] == what)
def number(start): return next(int(n['number']) for n in NUM if n['what'].startswith(start))
def days(a, b): return (date.fromisoformat(b) - date.fromisoformat(a)).days
MAY, NOV, DEC = '1944-05-26', '1944-11-10', '1944-12-17'
def rows(h, body): return '\n'.join('\t'.join(r) for r in [h] + body) + '\n'
def tables():
    return {'day_by_day': rows(['date', 'what_happened', 'days_since_may_26_1944', 'source', 'page'], [[d['date'], d['what_happened'], str(days(MAY, d['date'])) if d['date'] >= MAY else '', SRC[d['source_key']]['source'], d['page']] for d in DAY]),
            'numbers': rows(['number', 'what', 'source', 'page'], [[n['number'], n['what'], SRC[n['source_key']]['source'], n['page']] for n in NUM])}
WANT_DAYS = ['1942-02-19', MAY, '1944-06-12', '1944-07-03', '1944-07-29', NOV, DEC]
QUOTES = [('chapter_8', '228', 'could be done without danger to defense considerations'), ('chapter_8', '228', 'doubted the wisdom of doing it at this time before the election'),
          ('chapter_8', '229', 'internal quiet'), ('summary', '15', 'was motivated by political considerations'), ('chapter_8', '232', 'there is a disposition not to crowd action too closely upon the heels of the election'),
          ('chapter_8', '229', 'There is still a definite necessity for the exclusion of certain individuals'), ('chapter_8', '228', 'would be a blot upon the history of this country')]
def check(files):
    bad = []
    def ok(what, got, want): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, t in tables().items():
        with open(f'{ROOT}/tables/{n}.tsv', encoding='utf-8') as f: ok('table ' + n, f.read() == t, True)
    ok('the days', [d['date'] for d in DAY], WANT_DAYS)
    for d in DAY: ok(f'{d["date"]}: the words stand there', has(d['source_key'], d['page'], d['words_to_find']), True)
    for n, want in zip(NUM, (95000, 61002, 28911, 18684, 35000)):
        ok(n['what'], int(n['number']), want); ok('  the words stand there', has(n['source_key'], n['page'], n['words_to_find']), True)
        ok('  same number as in the words', int(re.search(r'\d+,\d{3}', n['words_to_find'])[0].replace(',', '')), int(n['number']))
    for k, p, w in QUOTES: ok(f'{k}, p. {p}: "{w}"', has(k, p, w), True)
    ok('days from May 26 to November 10, 1944', days(MAY, NOV), 168); ok('days from May 26 to July 29, 1944', days(MAY, '1944-07-29'), 64)
    ok('days from November 10 to December 17, 1944', days(NOV, DEC), 37); ok('days from May 26 to December 17, 1944', days(MAY, DEC), 205)
    with open(f'{ROOT}/README.md', encoding='utf-8') as f: t = f.read()
    for w in ('168 days', '205 days', '61,002', '28,911', '18,684', '95,000', '35,000', '37 days'): ok(f'README has {w}', w in t, True)
    for k, p in files:
        with open(p, 'rb') as f: ok(f'{k}: fingerprint of the saved copy', hashlib.sha256(f.read()).hexdigest(), SRC[k]['sha256'])
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    a = sys.argv[1:]
    if '--check' not in a:
        for n, t in tables().items():
            with open(f'{ROOT}/tables/{n}.tsv', 'w', encoding='utf-8') as f: f.write(t)
    sys.exit(check([x.split('=', 1) for x in a if '=' in x]))
