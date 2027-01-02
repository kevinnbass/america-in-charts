#!/usr/bin/env python3
"""The two days and the five authors: makes tables/*.tsv from sources/*.tsv and tests every number of the post.
  python3 build/count.py           writes the tables, then tests
  python3 build/count.py --check   writes nothing; exit 1 when something has changed
  python3 build/count.py --check diary=FILE house=FILE briefing=FILE   also looks up each passage in a text that you saved yourself
(for the two PDF files: pdftotext -layout FILE.pdf FILE.txt; for the transcript: the saved web page). Python 3, standard library only."""
import csv, html, os, re, sys
from datetime import date
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/{n}.tsv', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
SRC = {r['key']: r for r in tsv('sources')}; PAS = tsv('sources/passages'); AUT = tsv('sources/authors_of_the_study')
def row(n): return next(p for p in PAS if p['order'] == str(n))
def words(n): return row(n)['exact_words']
def days(a, b): return (date.fromisoformat(row(b)['date']) - date.fromisoformat(row(a)['date'])).days
def on_call(): return sum(a['on_the_call_of_february_1_2020'] == 'yes' for a in AUT)
def tables():
    a = [['date', 'who', 'what_it_is_about', 'exact_words', 'source', 'pdf_page', 'address']]
    a += [[p['date'], p['who'], p['what_it_is_about'], p['exact_words'], SRC[p['source_key']]['source'], p['pdf_page'] or 'web page', SRC[p['source_key']]['address']] for p in PAS]
    n = [['number', 'value'], ['days from the phone call to the White House answer', days(1, 8)], ['days from the White House answer to the paper sent to the reporter', days(8, 11)],
         ['authors of the study', len(AUT)], ['authors who had been on the call of February 1, 2020', on_call()]]
    return {t: '\n'.join('\t'.join(map(str, r)) for r in x) + '\n' for t, x in (('what_was_said_and_when', a), ('numbers', n))}
def plain(s):
    s = html.unescape(re.sub(r'<[^>]+>', ' ', s)) if '<html' in s[:2000] else s
    return ' '.join(s.translate(str.maketrans({'\u2019': "'", '\u2018': "'", '\u201c': '"', '\u201d': '"'})).split())
def check(files):
    bad = []
    def ok(what, got, want): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for t, x in tables().items():
        with open(f'{ROOT}/tables/{t}.tsv', encoding='utf-8') as f: ok('table ' + t, f.read() == x, True)
    ok('days from the phone call to the answer', days(1, 8), 77); ok('days from the answer to the paper', days(8, 11), 2)
    ok('authors', len(AUT), 5); ok('authors on the call', on_call(), 4); ok('passages', len(PAS), 16)
    ok('the diary', 'could not have occurred naturally' in words(1), True)
    ok('the answer', plain("I don't have the authors right now, but we can make that available to you") in plain(words(10)), True)
    ok('May 2021', 'the conspiracy theory that somehow the Chinese let the virus escape from a lab' in words(14), True)
    for k, p in files:
        with open(p, encoding='utf-8', errors='replace') as f: t = plain(f.read())
        for q in PAS:
            if q['source_key'] == k: ok(f'{k}: passage {q["order"]} is in the saved text', plain(q['exact_words']) in t, True)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    a = sys.argv[1:]
    if '--check' not in a:
        for t, x in tables().items():
            with open(f'{ROOT}/tables/{t}.tsv', 'w', encoding='utf-8') as f: f.write(x)
    sys.exit(check([x.split('=', 1) for x in a if '=' in x]))
