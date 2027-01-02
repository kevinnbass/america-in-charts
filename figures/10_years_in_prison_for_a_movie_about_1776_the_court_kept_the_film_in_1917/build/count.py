#!/usr/bin/env python3
"""The film The Spirit of '76: makes the two tables from sources/ and tests every quotation and number.
  python3 build/count.py           writes the tables, then tests
  python3 build/count.py --check   writes nothing; exit 1 when something has changed
  python3 build/count.py --check ruling_1917=FILE ruling_1919=FILE chafee_1920=FILE   also looks up each passage in a text that you saved yourself
Python 3, standard library only."""
import csv, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/{n}.tsv', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
SRC = {r['key']: r for r in tsv('sources')}; PAS = tsv('sources/passages'); NUM = tsv('sources/numbers')
WORD = {'10': 'ten', '3': 'three'}
READ = {'inquiiy': 'inquiry', 'soldiers of . a': 'soldiers of a', "whirling it' around": 'whirling it around', 'properly he presented': 'properly be presented'}  # slips of the machine reading, mended
def plain(s):
    s = s.translate(str.maketrans({'\u2019': "'", '\u2018': "'", '\u201c': '"', '\u201d': '"', '\u2014': '-', '\u2013': '-', '_': ' '}))
    s = ' '.join(re.sub(r'\*9\d\d|\[\d+\]', ' ', s).split())
    for a, b in READ.items(): s = s.replace(a, b)
    return s
def has(key, where, words): return any(p['source_key'] == key and p['where'] == where and plain(words) in plain(p['exact_words']) for p in PAS)
def said(what): return next(p['exact_words'] for p in PAS if p['what'] == what)
def rows(h, body): return '\n'.join('\t'.join(r) for r in [h] + body) + '\n'
def begun(): return sum(int(n['number']) for n in NUM if n['what'].startswith('cases begun'))
def tables():
    return {'quotations': rows(['source', 'date', 'where', 'what', 'exact_words'], [[SRC[p['source_key']]['source'], SRC[p['source_key']]['date'], p['where'], p['what'], p['exact_words']] for p in PAS]),
            'numbers': rows(['number', 'what', 'source', 'where'], [[n['number'], n['what'], SRC[n['source_key']]['source'], n['where']] for n in NUM] + [[str(begun()), 'cases begun in the two years together (sum)', SRC['chafee_1920']['source'], 'Appendix II, from p. 387']])}
def check(files):
    bad = []
    def ok(what, got, want): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, t in tables().items():
        with open(f'{ROOT}/tables/{n}.tsv', encoding='utf-8') as f: ok('table ' + n, f.read() == t, True)
    for n in NUM:
        ok(n['what'] + ': the words stand there', has(n['source_key'], n['where'], n['words_to_find']), True)
        ok('  same number as in the words', WORD.get(n['number'], f"{int(n['number']):,}") in n['words_to_find'], True)
    ok('cases begun, sum', begun(), 1956)
    for w, q in (('the sentence on history', 'History is history, and fact is fact. There is no doubt about that.'), ('the sentence on history', 'the greatest emergency we have ever been confronted with'), ('the charge about Germany', 'in the aid of the German Government'), ('truth', 'is not the essence of the inquiry.'), ('his reason', 'to excite the audience')): ok(f'"{q}"', q in said(w), True)
    for k, p in files:
        with open(p, encoding='utf-8') as f: t = plain(f.read())
        for q in PAS:
            if q['source_key'] == k: ok(f'{k}, {q["where"]}, {q["what"]}: in the saved text', plain(q['exact_words']) in t, True)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    a = sys.argv[1:]
    if '--check' not in a:
        for n, t in tables().items():
            with open(f'{ROOT}/tables/{n}.tsv', 'w', encoding='utf-8') as f: f.write(t)
    sys.exit(check([x.split('=', 1) for x in a if '=' in x]))
