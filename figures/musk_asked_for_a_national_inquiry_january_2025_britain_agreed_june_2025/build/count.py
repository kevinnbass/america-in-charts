#!/usr/bin/env python3
"""Makes tables/timeline.tsv and tables/officers.tsv from sources/, then tests the words, the days and the sums.
  python3 build/count.py           writes the tables, then tests
  python3 build/count.py --check   writes nothing; exit 1 when something has changed
  python3 build/count.py --check casey=FILE commons_june=FILE ...   also looks up each quotation in a page or text that you saved yourself (a PDF: pdftotext first)
Python 3, standard library only."""
import csv, datetime as d, html, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/{n}.tsv', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
SRC = {r['key']: r for r in tsv('sources')}; QUO = tsv('sources/quotations'); CAS = tsv('sources/watchdog_annex_c')
def words(n): return next(q['exact_words'] for q in QUO if q['order'] == str(n))
def day(n): return d.date.fromisoformat(next(q['date'] for q in QUO if q['order'] == str(n)))
def tables():
    a = [['date', 'days_since_the_column', 'who', 'place', 'exact_words', 'source', 'address']]
    for q in QUO:
        n = str((d.date.fromisoformat(q['date']) - day(2)).days) if len(q['date']) == 10 else ''
        a.append([q['date'], n, q['who'], q['place'], q['exact_words'], SRC[q['source_key']]['source'], SRC[q['source_key']]['address']])
    s = {}
    for c in CAS: s[c['outcome']] = s.get(c['outcome'], 0) + int(c['cases'])
    b = [['outcome', 'cases']] + [[k, str(v)] for k, v in s.items()] + [['all', str(sum(s.values()))]]
    return {n: '\n'.join('\t'.join(r) for r in t) + '\n' for n, t in (('timeline', a), ('officers', b))}
def plain(s):
    s = html.unescape(re.sub(r'<[^>]+>', ' ', re.sub(r'(?is)<(script|style)\b.*?</\1>', ' ', s)))
    return ''.join(re.findall(r'\w', s.lower()))
def check(files):
    bad = []
    def ok(what, got, want): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, t in tables().items():
        with open(f'{ROOT}/tables/{n}.tsv', encoding='utf-8') as f: ok('table ' + n, f.read() == t, True)
    ok('days from the post to the column', (day(2) - day(1)).days, 3)
    ok('days from the column to the answer in Parliament', (day(3) - day(2)).days, 2)
    ok('days from the column to the article of June', (day(4) - day(2)).days, 159)
    ok('full months from the column to the article of June', (day(4).month - day(2).month) - (day(4).day < day(2).day), 5)
    ok('day in the number of the post on X', str(d.datetime.fromtimestamp(((int(SRC['musk']['address'].split('/')[-1]) >> 22) + 1288834974657) / 1000, d.timezone.utc).date()), '2025-01-03')
    ok('allegations', re.search(r'(\d+) separate allegations', words(9))[1], '265')
    ok('officers who lost their job', 'no officer lost their job' in words(9), True)
    ok('cases that the watchdog lists', sum(int(c['cases']) for c in CAS), 13)
    ok('of them retired', sum(int(c['cases']) for c in CAS if 'retired' in c['outcome']), 7)
    for k, p in files:
        with open(p, encoding='utf-8', errors='replace') as f: t = plain(f.read())
        for q in QUO:
            if q['source_key'] == k: ok(f'{k}: quotation {q["order"]} is in the saved file', plain(q['exact_words']) in t, True)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    a = sys.argv[1:]
    if '--check' not in a:
        os.makedirs(f'{ROOT}/tables', exist_ok=True)
        for n, t in tables().items():
            with open(f'{ROOT}/tables/{n}.tsv', 'w', encoding='utf-8') as f: f.write(t)
    sys.exit(check([x.split('=', 1) for x in a if '=' in x]))
