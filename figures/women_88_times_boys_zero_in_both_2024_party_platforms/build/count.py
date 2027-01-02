#!/usr/bin/env python3
"""Counts eight words in the two party platforms of 2024.
  python3 build/count.py           writes the tables from sources/, then tests
  python3 build/count.py --check   writes nothing; exit 1 when one digit has changed
  python3 build/count.py --check democrats=FILE.pdf republicans=FILE.pdf   also counts the PDFs themselves (needs pypdf)
Python 3, standard library only, apart from the PDFs."""
import csv, os, re, sys
from collections import Counter
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WORDS = ['women', 'girls', 'mothers', 'men', 'boys', 'fathers', 'sons', 'husbands']
ONE = ['woman', 'girl', 'mother', 'man', 'boy', 'father', 'son', 'husband', 'male', 'males', 'dad', 'dads']
PARTY = ['Democrats', 'Republicans']; PAGES = {'Democrats': 92, 'Republicans': 28}
WANT = {'Democrats': [82, 6, 5, 4, 0, 0, 0, 0], 'Republicans': [6, 1, 1, 5, 0, 0, 0, 0]}
def tsv(n):
    with open(f'{ROOT}/{n}.tsv', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
def counts():
    c = Counter()
    for r in tsv('sources/words_by_page'): c[r['party'], r['word']] += int(r['times'])
    return c
def text(rows): return '\n'.join('\t'.join(map(str, r)) for r in rows) + '\n'
def tables():
    c = counts(); rows = tsv('sources/words_by_page'); h = tsv('sources/passages')
    a = [['word', 'Democrats_92_pages', 'Republicans_28_pages', 'both']]
    a += [[w, c['Democrats', w], c['Republicans', w], c['Democrats', w] + c['Republicans', w]] for w in WORDS + ONE]
    b = [['party', 'pdf_page', 'printed_page', 'word', 'sentence']] + [[r[k] for k in ('party', 'pdf_page', 'printed_page', 'word', 'sentence')] for r in h]
    d = [['party', 'pdf_page', 'printed_page', 'women', 'woman', 'girls', 'mothers']]
    for p in PARTY:
        for n in sorted({int(r['pdf_page']) for r in rows if r['party'] == p and r['word'] in ('women', 'woman', 'girls', 'mothers')}):
            g = {r['word']: r['times'] for r in rows if r['party'] == p and int(r['pdf_page']) == n}
            d.append([p, n, n - 1 if p == 'Democrats' else n] + [g.get(w, 0) for w in d[0][3:]])
    return {'1_words_in_both_platforms': text(a), '2_every_sentence_with_men': text(b), '3_women_girls_mothers_by_page': text(d)}
def check(files):
    bad = []
    def ok(what, got, want): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, t in tables().items():
        with open(f'{ROOT}/tables/{n}.tsv', encoding='utf-8') as f: ok(f'table {n}', f.read() == t, True)
    c = counts()
    for p in PARTY: ok(f'{p}: ' + ', '.join(WORDS), [c[p, w] for w in WORDS], WANT[p])
    ok('women in both', sum(c[p, 'women'] for p in PARTY), 88); ok('men in both', sum(c[p, 'men'] for p in PARTY), 9); ok('pages', sum(PAGES.values()), 120); ok('Democratic pages with women', sum(r['party'] == 'Democrats' and r['word'] == 'women' for r in tsv('sources/words_by_page')), 25)
    h = [r for r in tsv('sources/passages') if r['word'].lower() == 'men']; ok('sentences with men', Counter(r['party'] for r in h), Counter({'Republicans': 5, 'Democrats': 4}))
    ok('of them "men and women"', sum('men and women' in r['sentence'].lower() for r in h), 5)
    s = {r['sex']: int(r['deaths']) for r in tsv('sources/oecd_suicides_united_states_2023')}; ok('suicides', [s['male'], s['female'], s['total'], s['male'] + s['female'] == s['total']], [38986, 10260, 49246, True])
    for p, f in files:
        from pypdf import PdfReader
        pages = PdfReader(f).pages; k = Counter(x.lower() for q in pages for x in re.findall('[A-Za-z]+', q.extract_text())); name = p.capitalize()
        ok(f'{name}: pages of the PDF', len(pages), PAGES[name]); ok(f'{name}: the PDF itself', [k[w] for w in WORDS + ONE], [c[name, w] for w in WORDS + ONE])
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    a = sys.argv[1:]
    if '--check' not in a:
        os.makedirs(f'{ROOT}/tables', exist_ok=True)
        for n, t in tables().items():
            with open(f'{ROOT}/tables/{n}.tsv', 'w', encoding='utf-8') as f: f.write(t)
    sys.exit(check([x.split('=', 1) for x in a if '=' in x]))
