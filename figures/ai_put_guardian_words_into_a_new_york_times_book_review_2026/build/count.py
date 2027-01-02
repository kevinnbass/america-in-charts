#!/usr/bin/env python3
"""Two times in 2026 that A.I. work got into The New York Times: makes the tables from sources/. Python 3, standard library only.
  python3 build/count.py                   writes the tables, then tests
  python3 build/count.py --check           writes nothing; exit 1 when a digit or a word has changed
  python3 build/count.py --check KEY=FILE  also looks up the quotation with this key in the text of a page that you saved yourself"""
import csv, os, sys
from datetime import date
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/{n}.tsv', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
QUO = tsv('sources/short_quotations')
def quote(key): return next(q for q in QUO if q['key'] == key)
def words(key): return quote(key)['exact_words']
def gap(a, b): return (date.fromisoformat(b) - date.fromisoformat(a)).days
def text(rows): return '\n'.join('\t'.join(r) for r in rows) + '\n'
def words_table(): return text([['day', 'source', 'about', 'exact_words', 'address']] + [[q[k] for k in ('day', 'source', 'about', 'exact_words', 'address')] for q in sorted(QUO, key=lambda q: q['day'])])
def plain(s): return ' '.join(s.translate(str.maketrans({'\u2019': "'", '\u2018': "'", '\u201c': '"', '\u201d': '"'})).split())
CASES = tsv('sources/cases')
def days(c): return gap(c['printed'], c['note_to_readers'])
def cases_table(): return text([list(CASES[0]) + ['days_until_the_note']] + [list(c.values()) + [str(days(c))] for c in CASES])
TABLES = {'1_two_cases': cases_table, '2_the_words': words_table}
def check(files):
    bad = []
    def ok(what, got, want): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, f in TABLES.items():
        with open(f'{ROOT}/tables/{n}.tsv', encoding='utf-8') as o: ok('table ' + n, o.read() == f(), True)
    ok('days from print to the note', [days(c) for c in CASES], [45, 12]); ok('quotations', len(QUO), 6)
    ok('companies sued', [n for n in ('OpenAI', 'Microsoft', 'SpaceX', 'Google') if n in words('lawsuits')], ['OpenAI', 'Microsoft', 'SpaceX'])
    ok('the days of the notes', [c['note_to_readers'] for c in CASES], [quote('language')['day'], quote('pictures')['day']])
    with open(f'{ROOT}/README.md', encoding='utf-8') as f: readme = f.read()
    for q in QUO: ok('in the README, with its address: ' + q['key'], plain(q['exact_words']) in plain(readme) and q['address'] in readme, True)
    for k, p in files:
        with open(p, encoding='utf-8') as f: t = plain(f.read())
        ok('in the page that you saved: ' + k, plain(words(k)) in t, True)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    a = sys.argv[1:]
    if '--check' not in a:
        for n, f in TABLES.items():
            with open(f'{ROOT}/tables/{n}.tsv', 'w', encoding='utf-8') as o: o.write(f())
    sys.exit(check([x.split('=', 1) for x in a if '=' in x]))
