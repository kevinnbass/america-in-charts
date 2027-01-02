#!/usr/bin/env python3
"""The 80 books of the 2026 list: makes the two tables from sources/list_2026.tsv and sources/quotations.tsv.
  python3 build/count.py                     writes the tables, then tests
  python3 build/count.py --check             writes nothing; exit 1 when a digit has changed
  python3 build/count.py --check list=FILE   also counts again in the list's page that you saved yourself as HTML
Python 3, standard library only."""
import csv, html, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WORDS = [('abortion', r'abortion'), ('pregnancy', r'pregnan'), ('marriage', r'marriage'), ('baby', r'\bbab(?:y|ies)\b|newborn|infant')]
def tsv(n):
    with open(f'{ROOT}/sources/{n}.tsv', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
BOOKS, QUO = tsv('list_2026'), tsv('quotations')
def has(w): return [b for b in BOOKS if w in b['words_in_the_description'].split(';')]
def quote(o): return next(q['exact_words'] for q in QUO if q['source_key'] == 'list' and q['order_in_list'] == o)
def tables():
    a = [['what_the_description_mentions', 'books_of_80', 'titles']] + [[w, str(len(has(w))), '; '.join(b['title'] for b in has(w)) or '-'] for w, _ in WORDS]
    sec = list(dict.fromkeys(b['section'] for b in BOOKS))
    c = [['part_of_the_list', 'books', 'youngest_age_given']] + [[s, str(sum(b['section'] == s for b in BOOKS)), str(min(int(b['age_from']) for b in BOOKS if b['section'] == s))] for s in sec]
    c += [['all', str(len(BOOKS)), str(min(int(b['age_from']) for b in BOOKS))], ['of these for age five or younger', str(sum(int(b['age_from']) <= 5 for b in BOOKS)), '0']]
    return {'1_what_80_descriptions_mention': a, '2_books_by_part_and_age': c}
def text(t): return '\n'.join('\t'.join(r) for r in t) + '\n'
def page(p):
    with open(p, encoding='utf-8') as f: s = f.read()
    s = re.sub(r'(?s)<(script|style).*?</\1>', '', s); s = re.sub(r'<(?:br|/p|/li|/h\d|/div)[^>]*>', '\n', s)
    L = [l.strip() for l in html.unescape(re.sub(r'<[^>]+>', '', s)).split('\n') if l.strip()]; out = {}
    for i, l in enumerate(L):
        m = re.search(r'\((97[89]\d{10})\)\.?\s*(\d+)\s*[-\u2013]\s*(\d+)', l)
        if m: out[m[1]] = (m[2], m[3], ';'.join(k for k, p in WORDS if re.search(p, L[i + 1], re.I)) or '-')
    return out
def check(files):
    bad = []
    def ok(what, got, want): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, t in tables().items():
        with open(f'{ROOT}/tables/{n}.tsv', encoding='utf-8') as f: ok(n, f.read() == text(t), True)
    ok('books', len({b['isbn'] for b in BOOKS}), 80)
    for w, n in (('abortion', 1), ('pregnancy', 3), ('marriage', 3), ('baby', 0)): ok(w, len(has(w)), n)
    ok('ages of the abortion book', [(b['age_from'], b['age_to']) for b in has('abortion')], [('5', '10')])
    ok('ages of the three with a pregnancy', {(b['age_from'], b['age_to']) for b in has('pregnancy')}, {('14', '18')})
    ok('books for age five or younger', sum(int(b['age_from']) <= 5 for b in BOOKS), 20)
    for k, p in files:
        if k == 'list': ok('the saved page says the same of each book', page(p) == {b['isbn']: (b['age_from'], b['age_to'], b['words_in_the_description']) for b in BOOKS}, True)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    a = sys.argv[1:]
    if '--check' not in a:
        for n, t in tables().items():
            with open(f'{ROOT}/tables/{n}.tsv', 'w', encoding='utf-8') as f: f.write(text(t))
    sys.exit(check([x.split('=', 1) for x in a if '=' in x]))
