#!/usr/bin/env python3
"""Makes the two tables of this page from sources.tsv and sources/quotations.tsv, and tests days and words.
  python3 build/count.py           writes the tables, then tests
  python3 build/count.py --check   writes nothing; exit 1 when something has changed
  python3 build/count.py --check speech=FILE hertsgaard=FILE gazette_list=FILE   also looks up each quotation in a text that you saved yourself
Python 3, standard library only."""
import csv, os, sys
from datetime import date
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/{n}.tsv', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
SRC = {r['key']: r for r in tsv('sources')}; QUO = tsv('sources/quotations')
def words(n): return next(q['exact_words'] for q in QUO if q['order'] == str(n))
def title(k): return SRC[k]['source'].split('"', 1)[1].rsplit('"', 1)[0]
TELLS = {'nyt_reddit': ('Anthropic', 'news', 'Reddit accuses Anthropic of using data from its site without permission'),
  'nyt_earnings': ('the Times itself', 'news', "the company's own earnings"),
  'nyt_authors': ('Anthropic', 'news', "Anthropic settles the lawsuit of book authors for $1.5 billion; what the authors accused it of"),
  'nyt_perplexity': ('the Times itself', 'news', "the company's own lawsuit against an A.I. company"),
  'nyt_essay': ('Anthropic', 'opinion', 'an author who had sued Anthropic writes that it "had stolen our books"')}
def text(rows): return '\n'.join('\t'.join(r) for r in rows) + '\n'
def t1():
    return text([['date', 'who', 'exact_words', 'source', 'address']] + [[SRC[q['source_key']]['date'], q['who'], q['exact_words'], SRC[q['source_key']]['source'], SRC[q['source_key']]['address']] for q in QUO])
def t2():
    return text([['date', 'headline', 'about', 'kind', 'what_it_tells_in_our_words', 'address']] + sorted([SRC[k]['date'], title(k), a, b, c, SRC[k]['address']] for k, (a, b, c) in TELLS.items()))
TABLES = {'1_the_speech_and_the_report': t1, '2_what_the_times_printed': t2}
def plain(s): return ' '.join(s.translate(str.maketrans({'\u2019': "'", '\u2018': "'", '\u201c': '"', '\u201d': '"', '\u00a0': ' '})).split())
def check(files):
    bad = []
    def ok(what, got, want): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, f in TABLES.items():
        with open(f'{ROOT}/tables/{n}.tsv', encoding='utf-8') as h: ok('table ' + n, h.read() == f(), True)
    d = lambda a, b: (date.fromisoformat(SRC[b]['date']) - date.fromisoformat(SRC[a]['date'])).days
    ok('days from the speech to the column', d('speech', 'hertsgaard'), 19); ok('days from the speech to the essay', d('speech', 'nyt_essay'), 84)
    ok('pieces on Anthropic', sum(v[0] == 'Anthropic' for v in TELLS.values()), 3); ok('pieces on itself', sum(v[0] != 'Anthropic' for v in TELLS.values()), 2); ok('quotations', len(QUO), 7)
    ok('the sentence', words(1), 'Even Anthropic, often held up for its commitment to ethical A.I. development, has been unwilling to pay for the high-quality journalism it uses in its products.')
    ok('the report', words(2), "The Times itself didn't report on the speech.")
    for k, p in files:
        with open(p, encoding='utf-8') as f: t = plain(f.read())
        for q in QUO:
            if q['source_key'] == k: ok(f'{k}: quotation {q["order"]} is in the saved text', plain(q['exact_words']) in t, True)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    a = sys.argv[1:]
    if '--check' not in a:
        for n, f in TABLES.items():
            with open(f'{ROOT}/tables/{n}.tsv', 'w', encoding='utf-8') as h: h.write(f())
    sys.exit(check([x.split('=', 1) for x in a if '=' in x]))
