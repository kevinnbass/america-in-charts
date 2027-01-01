#!/usr/bin/env python3
"""Two New York Times pieces after the Google deal, and the days between: makes the table from sources/. Python 3, standard library only.
  python3 build/count.py           writes the table, then tests
  python3 build/count.py --check   writes nothing; exit 1 when a digit or a word has changed"""
import csv, os, sys
from datetime import date
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/{n}.tsv', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
ART, QUO = tsv('sources/articles'), tsv('sources/short_quotations')
def quote(about): return next(q for q in QUO if q['about'] == about)
def words(about): return quote(about)['exact_words']
def days(a): return (date.fromisoformat(a['date']) - date.fromisoformat(quote('the deal')['day'])).days
def table(): return '\n'.join(['\t'.join(list(ART[0]) + ['days_after_the_deal'])] + ['\t'.join(list(a.values()) + [str(days(a))]) for a in ART]) + '\n'
def check():
    bad = []
    def ok(what, got, want): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    with open(f'{ROOT}/tables/1_two_pieces.tsv', encoding='utf-8') as f: ok('table', f.read() == table(), True)
    ok('days after the deal', [days(a) for a in ART], [1, 8]); ok('tell of the deal', sum(a['tells_of_the_google_deal'] == 'yes' for a in ART), 0)
    ok('each address carries its day', all(a['date'].replace('-', '/') in a['address'] for a in ART), True)
    with open(f'{ROOT}/README.md', encoding='utf-8') as f: readme = f.read()
    ok('each piece is in the README', all(f"[{a['headline']}]({a['address']})" in readme for a in ART), True); ok('each quotation is in the README', all(q['exact_words'] in readme for q in QUO), True)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' not in sys.argv[1:]:
        with open(f'{ROOT}/tables/1_two_pieces.tsv', 'w', encoding='utf-8') as f: f.write(table())
    sys.exit(check())
