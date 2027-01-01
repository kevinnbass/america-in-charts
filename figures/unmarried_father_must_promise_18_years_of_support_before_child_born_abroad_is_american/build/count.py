#!/usr/bin/env python3
"""What the law asks of an unmarried American father and mother: makes tables/ from sources/ and tests every quoted passage.
  python3 build/count.py           writes the tables, then tests
  python3 build/count.py --check   writes nothing; exit 1 when something has changed
  python3 build/count.py --check nguyen=FILE morales=FILE uscis=FILE fam=FILE form=FILE   also looks up each passage in a plain text that you saved yourself
Python 3, standard library only."""
import csv, html, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/{n}.tsv', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
SRC = {r['key']: r for r in tsv('sources')}; PAS = {r['key']: r for r in tsv('sources/passages')}
def words(k): return PAS[k]['exact_words']
# what is asked | of the father: passage or '' | of the mother: passage or ''
RULES = [('Be a U.S. citizen or national when the child is born', 'f_citizen', 'm_citizen'),
         ('Five years in the United States before the birth, two of them after age 14', 'five', 'u_mother5'),
         ('Prove the blood tie by "clear and convincing evidence"', 'f_blood', ''),
         ('Promise in writing to support the child until 18', 'f_promise', ''),
         ("One of three before the child's 18th birthday: an oath in writing that the child is his, a court ruling, or legitimation", 'f_under18', '')]
CASES = [('Tuan Anh Nguyen v. INS, 533 U.S. 53', '2001-06-11', 5, 0, 4, "the father's deadline: one of three steps before the child is 18", 'upheld', 'n_deadline'),
         ('Sessions v. Morales-Santana, 582 U.S. 47', '2017-06-12', 6, 2, 0, 'the shorter time in the United States for mothers', 'struck down; mothers got the longer time', 's_five')]
def only_father(): return sum(1 for r in RULES if r[1] and not r[2])
def both(): return sum(1 for r in RULES if r[1] and r[2])
def tables():
    a = [['what_is_asked', 'unmarried_father', 'unmarried_mother', 'where_for_the_father', 'where_for_the_mother']]
    w = lambda k: f"{SRC[PAS[k]['source']]['what'].split(',')[0]} {PAS[k]['source']} {PAS[k]['where']}" if k else ''
    a += [[q, 'yes' if f else 'no', 'yes' if m else 'no', w(f), w(m)] for q, f, m in RULES]
    b = [['case', 'day', 'justices_in_the_majority', 'justices_agreeing_only_on_the_remedy', 'justices_against', 'about', 'result', 'exact_words', 'where']]
    b += [[c, d, str(x), str(z), str(y), t, r, words(k), PAS[k]['where']] for c, d, x, z, y, t, r, k in CASES]
    c = [['source', 'where', 'exact_words', 'address']] + [[SRC[p['source']]['what'], p['where'], p['exact_words'], SRC[p['source']]['address']] for p in PAS.values()]
    return {n: '\n'.join('\t'.join(r) for r in t) + '\n' for n, t in (('1_what_the_law_asks', a), ('2_the_two_rulings', b), ('3_passages', c))}
def plain(s): return re.sub(r'\s+', '', re.sub(r'-\s+|\u00ad\s*', '', s).translate(str.maketrans({'\u2019': "'", '\u2018': "'", '\u201c': '"', '\u201d': '"', '\u2014': '-', '\u2013': '-'}))).replace('-', '')
def check(files):
    bad = []
    def ok(what, got, want): print('OK ' if got == want else 'BAD', what, got if len(str(got)) < 60 else '', '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, t in tables().items():
        with open(f'{ROOT}/tables/{n}.tsv', encoding='utf-8') as f: ok(f'table {n}', f.read() == t, True)
    ok('asked of both', both(), 2); ok('asked of the father alone', only_father(), 3); ok('rows add up', both() + only_father(), len(RULES))
    ok('asked of the mother alone', sum(1 for r in RULES if r[2] and not r[1]), 0)
    ok('justices in 2001', sum(CASES[0][2:5]), 9); ok('justices in 2017, one took no part', sum(CASES[1][2:5]), 8)
    ok('the promise runs to age', re.search(r'age of (\d+) years', words('f_promise')).group(1), '18')
    texts = {}
    for k in ('usc1409', 'usc1401'):
        with open(f"{ROOT}/sources/{SRC[k]['file_here']}", encoding='utf-8', errors='replace') as f: texts[k] = html.unescape(re.sub(r'<[^>]+>', '', f.read()))
    for k, p in files:
        with open(p, encoding='utf-8', errors='replace') as f: texts[k] = f.read()
    mother = texts['usc1409'].split('(c) Notwithstanding')[1].split('(June 27, 1952')[0]
    ok("the mother's paragraph has no word of support, writing or oath", [w for w in ('support', 'writing', 'oath', 'evidence') if w in mother], [])
    for k, r in PAS.items():
        if r['source'] in texts: ok(f"passage {k} stands in {r['source']}", plain(r['exact_words']) in plain(texts[r['source']]), True)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    a = sys.argv[1:]
    if '--check' not in a:
        for n, t in tables().items():
            with open(f'{ROOT}/tables/{n}.tsv', 'w', encoding='utf-8') as f: f.write(t)
    sys.exit(check([x.split('=', 1) for x in a if '=' in x]))
