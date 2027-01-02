#!/usr/bin/env python3
"""The dates, the numbers and the quotations of the case: makes tables/ from sources/ and tests them.
  python3 build/count.py            writes the tables, then tests
  python3 build/count.py --check    writes nothing; exit 1 when something has changed
  python3 build/count.py --check order=FILE.txt hearing=FILE.txt brief=FILE.txt    also looks up each quotation in a text that you saved yourself (pdftotext -layout first)
Python 3, standard library only."""
import csv, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/{n}.tsv', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
SRC = {r['key']: r for r in tsv('sources')}; NUM = tsv('sources/numbers'); DAT = tsv('sources/dates'); QUO = tsv('sources/quotations'); WORDS = tsv('sources/words')
def months(a, b): return (int(b[:4]) - int(a[:4])) * 12 + int(b[5:7]) - int(a[5:7])
def number(what): return int(next(r['number'] for r in NUM if r['what'] == what))
def tables():
    def src(r): return [SRC[r['source_key']]['source'], r['page'], SRC[r['source_key']]['address']]
    t = [['date', 'months_since_the_name_was_registered', 'what_happened', 'source', 'page', 'address']] + [[r['date'], str(months(DAT[0]['date'], r['date'])), r['what_happened']] + src(r) for r in DAT]
    n = [['what', 'number', 'unit', 'source', 'page', 'address']] + [[r['what'], r['number'], r['unit']] + src(r) for r in NUM]
    q = [['who', 'what_it_is_about', 'exact_words', 'source', 'page', 'address']] + [[r['who'], r['what_it_is_about'], r['exact_words']] + src(r) for r in QUO]
    return {k: '\n'.join('\t'.join(r) for r in a) + '\n' for k, a in (('time_line', t), ('numbers', n), ('quotations', q))}
def plain(s):
    """Letters and digits only; line numbers, page numbers and the names of the speakers fall out."""
    s = re.sub(r'(?m)^\s*\d{1,2}(\s{2,}|$)', ' ', s.replace('\f', '\n')); return re.sub(r'[^a-z0-9]+', '', s.lower())
def check(files):
    bad = []
    def ok(what, got, want):
        print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}')
        if got != want: bad.append(what)
    for n, t in tables().items():
        with open(f'{ROOT}/tables/{n}.tsv', encoding='utf-8') as f: ok(n, f.read() == t, True)
    ok('jail, fine, hours of school', (number('jail, at most'), number('fine, at most'), number('school to become a barber')), (3, 500, 1800))
    ok('months from the registered name to the first letter', months('2025-02', next(r['date'] for r in DAT if 'first letter' in r['what_happened'])), 2)
    for cut, k in (('order_page_23_the_law.png', 0), ('order_page_2_the_name_approved.png', 2), ('order_page_9_the_letter.png', 3)):
        ok(f'the words on {cut} are the quotation', plain(' '.join(w['word'] for w in WORDS if w['cut'] == cut)) == plain(QUO[k]['exact_words']), True)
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
