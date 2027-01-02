#!/usr/bin/env python3
"""Six cases of The New York Times: what it printed and what came.
  python3 build/count.py           writes the two tables, then tests
  python3 build/count.py --check   writes nothing; exit 1 when one digit or word has changed
  python3 build/count.py --check KEY=FILE ...   also looks up each quotation in a page that you saved yourself (KEY as in sources.tsv)
Python 3, standard library only."""
import csv, html, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/{n}.tsv', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
SRC = {r['key']: r for r in tsv('sources')}; QUO = tsv('sources/quotations'); CUBA = tsv('sources/green_cards_cuba')
def words(n): return next(q['exact_words'] for q in QUO if q['order'] == str(n))
def cuba(): return sum(int(r['green_cards_last_residence_cuba']) for r in CUBA)
NUMBERS = [('murdered Jews in the story on page 6, July 2, 1942', '700000', 'wieser'), ('Times stories about the Holocaust, September 1939 to May 1945', '1186', 'leff'),
 ('of them on page 1 and clearly naming Jews as the main victims', '6', 'leff'), ('Jews murdered in the Holocaust', '6000000', 'sixmillion'),
 ('people shot in the Soviet Union, 1937 and 1938', '681692', 'ahr'), ('percent of atomic bomb deaths from radiation, low', '15', 'ussbs'), ('percent of atomic bomb deaths from radiation, high', '20', 'ussbs'),
 ('green cards to people from Cuba, fiscal years 1960 to 2022', None, 'dhs'), ('dead in Cambodia, 1975 to 1979, about', '1700000', 'yale'), ('percent of Cambodia\'s population', '21', 'yale')]
def dump(rows): return '\n'.join('\t'.join(r) for r in rows) + '\n'
def t1(): return dump([['case', 'role', 'day', 'kind', 'exact_words', 'source', 'address']] + [[q['case'], q['role'], q['day'], q['kind'], q['exact_words'], SRC[q['source_key']]['source'], SRC[q['source_key']]['address']] for q in QUO])
def t2(): return dump([['what', 'number', 'source', 'address']] + [[w, n or str(cuba()), SRC[k]['source'], SRC[k]['address']] for w, n, k in NUMBERS])
T = {'1_what_it_printed_and_what_came': t1, '2_numbers': t2}
def plain(s): return re.sub(r'\s+', '', s.translate(str.maketrans({'\u2019': "'", '\u2018': "'", '\u201c': '"', '\u201d': '"', '\xa0': ' ', '\xad': ''}))).lower()
def check(files):
    bad = []
    def ok(what, got, want):
        print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, f in T.items():
        with open(f'{ROOT}/tables/{n}.tsv', encoding='utf-8') as h: ok('table ' + n, h.read() == f(), True)
    ok('quotations', len(QUO), 22); ok('sources', len(SRC), 22); ok('green cards', cuba(), 1570798)
    ok('the numbers', [n for _, n, _ in NUMBERS], ['700000', '1186', '6', '6000000', '681692', '15', '20', None, '1700000', '21'])
    for n, w in ((9, '700,000 Jews appeared on page 6'), (7, '681,692'), (10, 'six front-page'), (13, '15 to 20 percent'), (18, '1.7 million'), (20, 'War Department')): ok(f'quotation {n} has {w}', w in words(n), True)
    for k, p in files:
        with open(p, encoding='utf-8', errors='replace') as f: t = f.read()
        t = plain(html.unescape(re.sub(r'<[^>]+>', ' ', re.sub(r'(?s)<(script|style).*?</\1>', ' ', t))))
        for q in QUO:
            if q['order'] == '1' and k == 'scan1922': print('-- ', 'quotation 1 stands in the picture of the article on that page, not in its text'); continue
            if q['source_key'] == k: ok(f'{k}: quotation {q["order"]} is in the saved page', plain(q['exact_words']) in t, True)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    a = sys.argv[1:]
    if '--check' not in a:
        for n, f in T.items():
            with open(f'{ROOT}/tables/{n}.tsv', 'w', encoding='utf-8') as h: h.write(f())
    sys.exit(check([x.split('=', 1) for x in a if '=' in x]))
