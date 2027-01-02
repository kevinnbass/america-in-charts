#!/usr/bin/env python3
"""Counts words in the forms in sources/ (Python 3 alone).
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables and the page; exit 1 on any difference"""
import csv, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FORMS = {'N-400': ('form_n400_2026_01_30.txt', 'Form N-400, edition 01/30/26'), 'SF-86': ('form_sf86_2016_11.txt', 'Standard Form 86, revised November 2016'), 'SF-86 1995': ('form_sf86_1995_09.txt', 'Standard Form 86, revised September 1995')}
STEMS = ['communis', 'totalitarian', 'overthrow', 'terroris']
def pages(k):
    with open(f'{ROOT}/sources/{FORMS[k][0]}', encoding='utf-8') as f: return f.read().split('\f')[:-1]
def count(k, stem): return sum(len(re.findall(stem, p, re.I)) for p in pages(k))
def where(k, stem): return ', '.join(str(i) for i, p in enumerate(pages(k), 1) if re.search(stem, p, re.I)) or '-'
def passages():
    with open(f'{ROOT}/sources/passages.tsv', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
def tables():
    a = [['form', 'pages_of_the_pdf'] + [f'{s}_times' for s in STEMS]] + [[FORMS[k][1], len(pages(k))] + [count(k, s) for s in STEMS] for k in FORMS]
    b = [['form', 'word_stem', 'pdf_pages']] + [[FORMS[k][1], s, where(k, s)] for k in FORMS for s in STEMS]
    return {n: '\n'.join('\t'.join(map(str, r)) for r in t) + '\n' for n, t in (('1_words_in_the_forms.tsv', a), ('2_pages_with_the_words.tsv', b))}
def page_rows(): return [f'| {FORMS[k][1]} | {len(pages(k))} | ' + ' | '.join(str(count(k, s)) for s in STEMS) + ' |' for k in FORMS]
def check():
    bad = []
    def ok(w, x): print('OK ' if x else 'BAD', w); x or bad.append(w)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    with open(f'{ROOT}/README.md', encoding='utf-8') as f: md = f.read()
    ok('rows on the page', [l for l in md.splitlines() if l.startswith(('| Form', '| Standard'))] == page_rows())
    ok('communis: N-400 2, SF-86 0, SF-86 of 1995 0', [count(k, 'communis') for k in FORMS] == [2, 0, 0])
    ok('control: overthrow is found in all three', all(count(k, 'overthrow') for k in FORMS))
    ok('pages 26, 136, 13', [len(pages(k)) for k in FORMS] == [26, 136, 13])
    flat = lambda t: re.sub(r'\s', '', t)
    for p in passages():
        k = 'N-400' if p['where'].startswith('Form N-400') else 'SF-86 1995' if p['where'].startswith('SF 86 of 1995') else 'SF-86' if p['where'].startswith('SF 86,') else None
        if k: ok(p['where'] + ' word for word', flat(p['words']) in flat(''.join(pages(k))))
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
