#!/usr/bin/env python3
"""The dates and the quotations of the case: makes tables/time_line.tsv and tables/side_by_side.tsv from sources/ and tests them.
  python3 build/count.py            writes the tables, then tests
  python3 build/count.py --check    writes nothing; exit 1 when something has changed
  python3 build/count.py --check order2026=FILE.txt ap=FILE.html ...   also looks up each quotation in a text or page that you saved yourself (court orders: pdftotext first)
Python 3, standard library only."""
import csv, datetime, html, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/{n}.tsv', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
SRC = {r['key']: r for r in tsv('sources')}; QUO = tsv('sources/quotations'); DAT = tsv('sources/dates')
day = datetime.date.fromisoformat
def since(a, b): return (day(b) - day(a)).days
def words(n): return next(q['exact_words'] for q in QUO if q['order'] == str(n))
def tables():
    t = [['date', 'what_happened', 'days_since_the_story', 'source', 'page', 'address']]
    t += [[r['date'], r['what_happened'], str(since('2023-03-15', r['date'])), SRC[r['source_key']]['source'], r['page'], SRC[r['source_key']]['address']] for r in DAT]
    s = [['who', 'what_it_is_about', 'exact_words', 'source', 'page', 'address']]
    s += [[q['who'], q['what_it_is_about'], q['exact_words'], SRC[q['source_key']]['source'], q['page'], SRC[q['source_key']]['address']] for q in QUO]
    return {n: '\n'.join('\t'.join(r) for r in a) + '\n' for n, a in (('time_line', t), ('side_by_side', s))}
def plain(s):
    s = html.unescape(re.sub(r'<[^>]+>', ' ', s)) if '<html' in s[:3000].lower() else s
    return ' '.join(re.sub(r'[^\w ]+', ' ', s.lower().replace('\u2019', "'")).split())
def check(files):
    bad = []
    def ok(what, got, want):
        print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}')
        if got != want: bad.append(what)
    for n, t in tables().items():
        with open(f'{ROOT}/tables/{n}.tsv', encoding='utf-8') as f: ok(n, f.read() == t, True)
    ok('days from the story to the interview that led to the correction', since('2023-03-15', DAT[4]['date']), 79)
    ok('days from the lawsuit to that interview', since(DAT[3]['date'], DAT[4]['date']), 3)
    ok('days from that interview to the order of 2026', since(DAT[4]['date'], DAT[5]['date']), 1091)
    ok('days from the lawsuit to the verdict', since(DAT[3]['date'], DAT[6]['date']), 1178)
    for k, p in files:
        with open(p, encoding='utf-8', errors='replace') as f: t = plain(f.read())
        for q in QUO:
            if q['source_key'] == k or (k == 'ap' and q['source_key'] == 'nyt'): ok(f'{k}: quotation {q["order"]}', plain(q['exact_words']) in t, True)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    a = sys.argv[1:]
    if '--check' not in a:
        os.makedirs(f'{ROOT}/tables', exist_ok=True)
        for n, t in tables().items():
            with open(f'{ROOT}/tables/{n}.tsv', 'w', encoding='utf-8') as f: f.write(t)
    sys.exit(check([x.split('=', 1) for x in a if '=' in x]))
