#!/usr/bin/env python3
"""Makes tables/what_was_said_where.tsv and tables/numbers.tsv from sources/, and tests the numbers of the post.
  python3 build/count.py           writes the tables, then tests
  python3 build/count.py --check   writes nothing; exit 1 when something has changed
  python3 build/count.py --check lyons=FILE ...   also looks up each quotation in a text that you saved yourself (key of sources.tsv)
Python 3, standard library only."""
import csv, os, re, sys
from datetime import date
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/{n}.tsv', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
SRC = {r['key']: r for r in tsv('sources')}; QUO = tsv('sources/quotations'); NUM = {r['key']: r for r in tsv('sources/numbers')}
def words(n): return next(q['exact_words'] for q in QUO if q['order'] == str(n))
def num(k): return float(NUM[k]['value'])
def day(n): return date.fromisoformat(next(q['date'] for q in QUO if q['order'] == str(n)))
def said():
    a = [['date', 'who', 'where', 'kind', 'exact_words', 'source', 'page_in_source', 'address']]
    a += [[q['date'], q['who'], q['where'], q['kind'], q['exact_words'], SRC[q['source_key']]['source'], q['page_in_source'], SRC[q['source_key']]['address']] for q in QUO]
    return '\n'.join('\t'.join(r) for r in a) + '\n'
def numbers():
    a = [['what', 'value', 'from']] + [[r['what'] or k, r['value'], SRC[r['source_key']]['source'] + (', page ' + r['page'] if r['page'] else '')] for k, r in NUM.items()]
    a += [['days from page 1 to page 7', str((day(7) - day(5)).days), 'computed'], ['pages from 1 to 7', str(int(num('page_berlin') - num('page_moscow'))), 'computed'], ['years from the famine to the review of 1990', str(int(num('year_review') - num('year_famine'))), 'computed']]
    return '\n'.join('\t'.join(r) for r in a) + '\n'
OUT = {'what_was_said_where': said, 'numbers': numbers}
def plain(s): return re.sub(r'\W+', '', s.replace('\xad', '').replace('\ufffd', '')).lower()
def check(files):
    bad = []
    def ok(what, got, want): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, f in OUT.items():
        with open(f'{ROOT}/tables/{n}.tsv', encoding='utf-8') as h: ok('table ' + n, h.read() == f(), True)
    ok('days between the two stories', (day(7) - day(5)).days, 1); ok('pages', (num('page_moscow'), num('page_berlin')), (1, 7))
    ok('years to 1990', num('year_review') - num('year_famine'), 57); ok('quotations', len(QUO), 15)
    ok('estimates', [num(k) for k in ('dead_berlin', 'dead_low', 'dead_high', 'dead_private', 'dead_elevator')], [4e6, 3e6, 8e6, 1e7, 3e6])
    ok('hours', num('hours'), 2.5); ok('page 1', 'an exaggeration or malignant propaganda' in words(5), True); ok('page 7', 'four million deaths' in words(7), True)
    for k, p in files:
        with open(p, encoding='utf-8', errors='replace') as f: t = plain(f.read())
        for q in QUO:
            if q['source_key'] == k: ok(f'{k}: quotation {q["order"]} is in the saved text', plain(q['exact_words']) in t, True)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    a = sys.argv[1:]
    if '--check' not in a:
        for n, f in OUT.items():
            with open(f'{ROOT}/tables/{n}.tsv', 'w', encoding='utf-8') as h: h.write(f())
    sys.exit(check([x.split('=', 1) for x in a if '=' in x]))
