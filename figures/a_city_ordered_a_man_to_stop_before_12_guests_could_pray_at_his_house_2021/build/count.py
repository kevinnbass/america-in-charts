#!/usr/bin/env python3
"""The days and the quotations of the case: makes tables/time_line.tsv and tables/quotations.tsv from sources/ and tests them.
  python3 build/count.py            writes the tables, then tests
  python3 build/count.py --check    writes nothing; exit 1 when something has changed
  python3 build/count.py --check papers=FILE.txt city=FILE.txt hearing=FILE.txt    also looks up each quotation in a text that you saved yourself (pdftotext first, without -layout for the transcript too)
Python 3, standard library only."""
import csv, datetime, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/{n}.tsv', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
SRC = {r['key']: r for r in tsv('sources')}; QUO = tsv('sources/quotations'); DAT = tsv('sources/dates')
FIRST = '2021-01-19'
def since(a, b): return (datetime.date.fromisoformat(b) - datetime.date.fromisoformat(a)).days
def days(d): return since(FIRST, d)
def tables():
    t = [['date', 'days_since_the_invitation', 'what_happened', 'source', 'page', 'address']]
    t += [[r['date'], str(days(r['date'])) if len(r['date']) == 10 else '', r['what_happened'], SRC[r['source_key']]['source'], r['page'], SRC[r['source_key']]['address']] for r in DAT]
    s = [['who', 'what_it_is_about', 'exact_words', 'source', 'page', 'address']]
    s += [[q['who'], q['what_it_is_about'], q['exact_words'], SRC[q['source_key']]['source'], q['page'], SRC[q['source_key']]['address']] for q in QUO]
    return {n: '\n'.join('\t'.join(r) for r in a) + '\n' for n, a in (('time_line', t), ('quotations', s))}
def plain(s):
    """Letters and digits only: page heads, line numbers of the transcript and line breaks fall out."""
    s = re.sub(r'(?m)^\s*(JA-\d+|\[\d+\]|\d{1,2}|Heritage Reporting Corporation|Official - Subject to Final Review|(MS\. BLATT|JUSTICE GORSUCH):)\s*$', ' ', s.replace('\f', '\n'))
    s = re.sub(r'(?m)^\s*\d{1,2}\s{2,}', ' ', s)
    return re.sub(r'[^a-z0-9]+', '', s.lower())
def check(files):
    bad = []
    def ok(what, got, want):
        print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}')
        if got != want: bad.append(what)
    for n, t in tables().items():
        with open(f'{ROOT}/tables/{n}.tsv', encoding='utf-8') as f: ok(n, f.read() == t, True)
    ok('days from the invitation to the letter', days('2021-01-21'), 2)
    for what, d, want in (('hearing', '2021-03-04', 44), ('paper of 2022', '2022-02-18', 395), ('Supreme Court', '2026-12-09', 2150)):
        ok(f'{what} is in the list', any(r['date'] == d for r in DAT), True); ok(f'days from the invitation: {what}', days(d), want)
    ok('days from the letter to the paper of 2022', since('2021-01-21', '2022-02-18'), 393)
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
