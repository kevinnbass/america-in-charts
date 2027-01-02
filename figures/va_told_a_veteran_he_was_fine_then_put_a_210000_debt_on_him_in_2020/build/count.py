#!/usr/bin/env python3
"""The VA's $210,000 debt on one veteran: makes tables/timeline.tsv and tables/numbers.tsv from sources/quotations.tsv.
  python3 build/count.py           writes the tables, then tests
  python3 build/count.py --check   writes nothing; exit 1 when one character has changed
  python3 build/count.py --check memo=FILE review=FILE gao=FILE   also looks up each quotation in a text that you made yourself (pdftotext -layout)
Python 3, standard library only."""
import csv, os, re, sys
from datetime import date
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/{n}.tsv', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
QUO = tsv('sources/quotations'); SRC = {r['key']: r for r in tsv('sources')}
def words(n): return next(q['exact_words'] for q in QUO if q['order'] == str(n))
def num(n, pat): return int(re.search(pat, words(n)).group(1).replace(',', ''))
def day(n): return date.fromisoformat(next(q['date'] for q in QUO if q['order'] == str(n)))
DEBT, CHECK = num(14, r'\$([\d,]+)'), num(16, r'\$([\d,]+)')
MONTHS = DEBT / CHECK
def timeline():
    a = [['date', 'who', 'what_it_is', 'exact_words', 'page']] + [[q[k] for k in ('date', 'who', 'what_it_is', 'exact_words', 'page')] for q in QUO if q['source_key'] == 'memo' and int(q['order']) <= 19]
    return '\n'.join('\t'.join(r) for r in a) + '\n'
def numbers():
    a = [['what', 'number', 'unit', 'from'],
         ['the debt', f'{DEBT}', 'dollars, "almost"', 'memo, p. 5'],
         ['his monthly check that the VA planned to keep', f'{CHECK}', 'dollars, "over"', 'memo, p. 1'],
         ['months to pay the debt with the whole check', f'{MONTHS:.1f}', 'months', f'{DEBT} / {CHECK}, our division'],
         ['the same in years', f'{MONTHS / 12:.1f}', 'years', 'our division'],
         ['contacts about the rating, he or his representative', f'{num(4, r"least (\d+)")}', 'times, "at least"', 'memo, p. 5'],
         ['from the call of the inspector general to the end of the debt', f'{(day(19) - day(17)).days}', 'days', 'April 22 to April 30, 2021; memo, p. 5'],
         ['from the debt to the end of the debt', f'{(day(19) - day(14)).days}', 'days', 'October 19, 2020 to April 30, 2021; memo, p. 5']]
    return '\n'.join('\t'.join(r) for r in a) + '\n'
TABLES = {'timeline': timeline, 'numbers': numbers}
def plain(s): return re.sub(r'\s+', ' ', s.translate(str.maketrans({'\u2019': "'", '\u2018': "'", '\u201c': '"', '\u201d': '"'})))
def check(files):
    bad = []
    def ok(what, got, want): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, f in TABLES.items():
        with open(f'{ROOT}/tables/{n}.tsv', encoding='utf-8') as h: ok(f'table {n}', h.read() == f(), True)
    ok('debt', DEBT, 210000); ok('check', CHECK, 1100); ok('years with the whole check', round(MONTHS / 12, 1), 15.9)
    ok('contacts', num(4, r'least (\d+)'), 21); ok('days from call to end', (day(19) - day(17)).days, 8); ok('quotations', len(QUO), 30)
    for k, p in files:
        with open(p, encoding='utf-8') as f: t = plain(f.read())
        for q in QUO:
            if q['source_key'] == k: ok(f'{k}: quotation {q["order"]} is in the text', plain(q['exact_words']) in t, True)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    a = sys.argv[1:]
    if '--check' not in a:
        for n, f in TABLES.items():
            with open(f'{ROOT}/tables/{n}.tsv', 'w', encoding='utf-8') as h: h.write(f())
    sys.exit(check([x.split('=', 1) for x in a if '=' in x]))
