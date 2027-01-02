#!/usr/bin/env python3
"""The prices, the steps and the quotations of the case: makes tables/ from sources/ and tests them.
  python3 build/count.py            writes the tables, then tests
  python3 build/count.py --check    writes nothing; exit 1 when something has changed
  python3 build/count.py --check complaint=FILE.txt order=FILE.txt law2024=FILE.txt survey=FILE.txt the19th=FILE.html
                                    also looks up each quotation in a text or page that you saved yourself (pdftotext first)
Python 3, standard library only."""
import csv, html, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/{n}.tsv', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
SRC = {r['key']: r for r in tsv('sources')}; PRI = tsv('sources/prices'); STE = tsv('sources/steps'); QUO = tsv('sources/quotations')
def prices(): return [(r['label_on_the_card'], int(r['her_charge']) + int(r['difference_in_the_complaint'])) for r in PRI]
def tables():
    p = [['who', 'label_on_the_card', 'charge_in_dollars', 'more_than_hers_in_dollars', 'times_hers', 'point', 'page', 'address']]
    p += [[r['who'], r['label_on_the_card'], str(v), r['difference_in_the_complaint'], f'{v / 5000:.1f}', r['point'], r['page'], SRC['complaint']['address']] for r, (_, v) in zip(PRI, prices())]
    s = [['date', 'what_happened', 'source', 'place', 'address']] + [[r['date'], r['what_happened'], SRC[r['source_key']]['source'], r['place'], SRC[r['source_key']]['address']] for r in STE]
    q = [['who', 'what_it_is_about', 'exact_words', 'source', 'place', 'address']] + [[r['who'], r['what_it_is_about'], r['exact_words'], SRC[r['source_key']]['source'], r['place'], SRC[r['source_key']]['address']] for r in QUO]
    return {n: '\n'.join('\t'.join(r) for r in a) + '\n' for n, a in (('prices', p), ('time_line', s), ('quotations', q))}
def plain(s):
    if '<html' in s[:3000].lower(): s = html.unescape(re.sub(r'<[^>]+>', ' ', s))
    s = re.sub(r'(?m)^\s*Case \d.*Page \d+ of \d+\s*$', ' ', s.replace('\f', '\n'))   # the court's stamp on each page
    return re.sub(r'[^a-z]+', '', s.lower())                          # letters only: no page numbers, line breaks or hyphens
def check(files):
    bad = []
    def ok(what, got, want):
        print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}')
        if got != want: bad.append(what)
    for n, t in tables().items():
        with open(f'{ROOT}/tables/{n}.tsv', encoding='utf-8') as f: ok(n, f.read() == t, True)
    ok('the four charges', [v for _, v in prices()], [5000, 7371, 15024, 22552])
    ok('hers is the lowest', min(prices(), key=lambda x: x[1])[0], 'Her birth center')
    for k, p in files:
        with open(p, encoding='utf-8', errors='replace') as f: t = plain(f.read())
        for q in QUO:
            if q['source_key'] == k: ok(f'{k}: quotation {q["order"]}', plain(q['exact_words']) in t, True)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    a = sys.argv[1:]
    if '--check' not in a:
        os.makedirs(f'{ROOT}/tables', exist_ok=True)
        for n, t in tables().items():
            with open(f'{ROOT}/tables/{n}.tsv', 'w', encoding='utf-8') as f: f.write(t)
    sys.exit(check([x.split('=', 1) for x in a if '=' in x]))
