#!/usr/bin/env python3
"""The dates and the quotations of the case: makes tables/time_line.tsv and tables/quotations.tsv from sources/ and tests them.
  python3 build/count.py            writes the tables, then tests
  python3 build/count.py --check    writes nothing; exit 1 when something has changed
  python3 build/count.py --check complaint=FILE.txt rule=FILE.txt tnw=FILE.html    also looks up each quotation in a text or page that you saved yourself (pdftotext first)
Python 3, standard library only."""
import csv, datetime, html, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/{n}.tsv', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
SRC = {r['key']: r for r in tsv('sources')}; QUO = tsv('sources/quotations'); DAT = tsv('sources/dates')
day = datetime.date.fromisoformat
def since(a, b): return (day(b) - day(a)).days
def tables():
    t = [['date', 'about', 'what_happened', 'days_since_the_hospital', 'point_of_the_complaint', 'page', 'address']]
    t += [[r['date'], r['about'], r['what_happened'], str(since('2025-06-16', r['date'])) if len(r['date']) == 10 else '', r['point'], r['page'], SRC['complaint']['address']] for r in DAT]
    s = [['who', 'what_it_is_about', 'exact_words', 'source', 'place', 'address']]
    s += [[q['who'], q['what_it_is_about'], q['exact_words'], SRC[q['source_key']]['source'], q['place'], SRC[q['source_key']]['address']] for q in QUO]
    return {n: '\n'.join('\t'.join(r) for r in a) + '\n' for n, a in (('time_line', t), ('quotations', s))}
def plain(s):
    s = html.unescape(re.sub(r'<[^>]+>', ' ', s)) if '<html' in s[:3000].lower() else s
    s = re.sub(r'(\w)-\s*\n\s*(?=[a-z])', r'\1', s).lower().replace('\u2019', "'")
    return ' '.join(re.sub(r"[^\w ]+", ' ', s).split())
def check(files):
    bad = []
    def ok(what, got, want):
        print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}')
        if got != want: bad.append(what)
    for n, t in tables().items():
        with open(f'{ROOT}/tables/{n}.tsv', encoding='utf-8') as f: ok(n, f.read() == t, True)
    d = {r['point']: r['date'] for r in DAT}
    ok('days from her paperwork to the firing', since(next(r['date'] for r in DAT if r['point'] == '87'), d['97']), 60)
    ok('days from the hospital to the warning', since(d['92'], d['93']), 1)
    ok('days from the hospital to the firing', since(d['92'], d['97']), 6)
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
