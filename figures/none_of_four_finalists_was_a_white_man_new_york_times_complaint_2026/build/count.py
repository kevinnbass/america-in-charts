#!/usr/bin/env python3
"""Makes tables/the_numbers.tsv and tables/the_words.tsv from sources/ and tests them.
  python3 build/count.py           writes the tables, then tests
  python3 build/count.py --check   writes nothing; exit 1 when a digit or a word has changed
  python3 build/count.py --check complaint=FILE.txt calltoaction=FILE.html ...   also looks up each quotation in a page that you saved yourself (the complaint as text: pdftotext -layout)
Python 3, standard library only."""
import csv, html, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/{n}.tsv', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
SRC = {r['key']: r for r in tsv('sources')}; QUO = tsv('sources/quotations'); NUM = tsv('sources/numbers')
def words(n): return next(q['exact_words'] for q in QUO if q['order'] == str(n))
def num(what, year): return next(int(r['value']) for r in NUM if r['what'] == what and r['year'] == str(year))
def tables():
    a = [['what', 'year', 'value', 'unit', 'point_or_place', 'address']] + [[r['what'], r['year'], r['value'], r['unit'], r['point_or_place'], SRC[r['source_key']]['address']] for r in NUM]
    for g in ('men', 'women', 'white people', 'people of color'):
        a.append([f'{g} in leadership, change in points', '2015 to 2024', f'{num(g + " in leadership", 2024) - num(g + " in leadership", 2015):+d}', 'percentage points', 'computed', SRC['complaint']['address']])
    b = [['date', 'who', 'point_or_place', 'exact_words', 'address']] + [[q['date'], q['who'], q['point_or_place'], q['exact_words'], SRC[q['source_key']]['address']] for q in QUO]
    return {k: '\n'.join('\t'.join(r) for r in v) + '\n' for k, v in (('the_numbers', a), ('the_words', b))}
def plain(s):
    s = html.unescape(re.sub(r'<[^>]+>', ' ', re.sub(r'(?is)<(script|style)\b.*?</\1>', ' ', s)))
    return ' '.join(re.sub(r'[^\w ]+', ' ', s.lower().replace('\u2019', "'")).split())
def check(files):
    bad = []
    def ok(what, got, want):
        print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}')
        if got != want: bad.append(what)
    for k, v in tables().items():
        with open(f'{ROOT}/tables/{k}.tsv', encoding='utf-8') as f: ok(f'table {k}', f.read() == v, True)
    ok('finalists, white men among them', (num('finalists for the job', 2025), num('white men among the finalists', 2025)), (4, 0))
    ok('the sentence of the Times has the number', f"{num('people of color among new hires', 2020)} percent" in words(3), True)
    ok('men in leadership, 2015 and 2024', (num('men in leadership', 2015), num('men in leadership', 2024)), (60, 44))
    ok('men and women make 100 in both years', [num('men in leadership', y) + num('women in leadership', y) for y in (2015, 2024)], [100, 100])
    for k, p in files:
        with open(p, encoding='utf-8', errors='replace') as f: t = plain(f.read())
        for q in QUO:
            if q['source_key'] == k or (k == 'complaint' and 'complaint' in q['point_or_place']): ok(f'{k}: quotation {q["order"]} is in the saved page', plain(q['exact_words']) in t, True)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    a = sys.argv[1:]
    if '--check' not in a:
        os.makedirs(f'{ROOT}/tables', exist_ok=True)
        for k, v in tables().items():
            with open(f'{ROOT}/tables/{k}.tsv', 'w', encoding='utf-8') as f: f.write(v)
    sys.exit(check([x.split('=', 1) for x in a if '=' in x]))
