#!/usr/bin/env python3
"""Paternity tests in France: makes the tables from sources/passages.tsv and sources.tsv.
  python3 build/count.py                     writes tables/*.tsv
  python3 build/count.py --check             makes them again, compares them and the numbers of the page; exit 1 on any difference
  python3 build/count.py --check uk=FILE     also looks up each quotation of that source (key in sources.tsv) in a plain text you saved yourself
Python 3, standard library only."""
import csv, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/{n}.tsv', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
SRC = {r['source_key']: r for r in tsv('sources')}; QUO = {r['key']: r for r in tsv('sources/passages')}
def plain(s): return ' '.join(s.replace('\u2019', "'").replace('\xa0', ' ').replace('\u202f', ' ').split())
def words(k): return plain(QUO[k]['exact_words']).replace("l' article", "l'article")
def english(k): return QUO[k]['in_english']
def number(k, pattern):
    """a number taken out of the exact words of a passage"""
    return int(re.search(pattern, words(k)).group(1).replace(' ', ''))
PRISON_OR = number('article', r'ou de ([\d ]+) euros'); ASKING = number('article_asking', r'puni de ([\d ]+) €')
SECRET = number('secret_10000', r'au moins ([\d ]+) tests'); JUDGES = number('judges_1500', r'environ ([\d ]+) expertises'); YEARS = number('five_years', r'plus de (\d) ans')
def tables():
    a = lambda k: SRC[QUO[k]['source_key']]['address']
    T = {'1_who_is_punished_in_france.tsv': [['who', 'the_most_it_can_cost', 'law', 'address'],
            ['the person who has a test made without a judge', f'{ASKING} euros', 'Penal Code, article 226-28-1', a('article_asking')],
            ['whoever seeks the DNA identification, outside the cases of article 16-11 of the Civil Code', f'one year in prison or {PRISON_OR} euros', 'Penal Code, article 226-28', a('article')]],
         '2_tests_a_year.tsv': [['tests', 'a_year', 'year', 'who_says_so', 'address'],
            ['secret tests from France, at least', SECRET, 2007, 'a court expert, quoted by the Conseil d\'Etat in 2009', a('secret_10000')],
            ['tests ordered by judges, about', JUDGES, 'the years before 2009', 'Conseil d\'Etat, 2009', a('judges_1500')],
            ['secret tests for each one ordered by a judge', f'{SECRET / JUDGES:.1f}', '', 'our arithmetic', '']],
         '3_what_each_paper_says.tsv': [['key', 'where', 'exact_words', 'in_english', 'source', 'address']] + [[k, q['where'], q['exact_words'], q['in_english'], SRC[q['source_key']]['what'], a(k)] for k, q in QUO.items()]}
    return {n: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for n, v in T.items()}
def check(files):
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    with open(f'{ROOT}/README.md', encoding='utf-8') as f: page = f.read()
    ok('the fine or the prison term', (PRISON_OR, "un an d'emprisonnement ou de" in words('article')), (15000, True))
    ok('the fine for asking', ASKING, 3750); ok('secret tests and tests by judges', (SECRET, JUDGES, f'{SECRET / JUDGES:.1f}'), (10000, 1500, '6.7')); ok('years after which nobody in the family can contest', YEARS, 5)
    for v in (PRISON_OR, ASKING, SECRET, JUDGES): ok(f'{v:,} stands on the page', f'{v:,}' in page)
    ok('quotations', len(QUO), 22); ok('each quotation has its source', all(q['source_key'] in SRC for q in QUO.values()))
    for k, p in files:
        with open(p, encoding='utf-8', errors='replace') as f: t = plain(f.read()).replace(' ', '')
        for n, q in QUO.items():
            if q['source_key'] == k: ok(f'{n}: stands in the saved text', plain(q['exact_words']).replace(' ', '') in t)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    a = sys.argv[1:]
    if '--check' in a: sys.exit(check([x.split('=', 1) for x in a if '=' in x]))
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
