#!/usr/bin/env python3
"""Men in Britain's measure of violence against women and girls: makes tables/ from sources/ and tests the numbers and words of the post.
  python3 build/count.py           writes the tables, then tests
  python3 build/count.py --check   writes nothing; exit 1 when something has changed
  python3 build/count.py --check note=FILE ons26=FILE ...   also looks up each passage in a text that you saved yourself (keys: sources.tsv)
Python 3, standard library only."""
import csv, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/{n}.tsv', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
SRC = {r['key']: r for r in tsv('sources')}; FIG = {r['key']: r for r in tsv('sources/figures')}; PAS = {r['key']: r for r in tsv('sources/passages')}
def mil(k): return float(FIG[k]['people_millions'])
def words(k): return PAS[k]['exact_words']
def share(): return 100 * mil('m26') / (mil('m26') + mil('w26'))
def span():
    """Lowest and highest share of men that the rounding to 0.1 million allows."""
    m, w = mil('m26'), mil('w26'); return 100 * (m - .05) / (m - .05 + w + .05), 100 * (m + .05) / (m + .05 + w - .05)
def tables():
    a = [['year_to_march', 'who', 'percent_of_people_16_and_over', 'people_millions', 'source', 'address']]
    a += [[r['year_to_march'], r['who'], r['percent_of_people_16_and_over'], r['people_millions'], SRC[r['source_key']]['what'], SRC[r['source_key']]['address']] for r in FIG.values()]
    b = [['date', 'page', 'exact_words', 'source', 'address']]
    b += [[r['date'], r['page'], r['exact_words'], SRC[r['source_key']]['what'], SRC[r['source_key']]['address']] for r in sorted(PAS.values(), key=lambda r: r['date'])]
    c = [['what', 'value'], ['men, percent of all victims in the measure, year to March 2026', f'{share():.1f}'], ['lowest that the rounding allows', f'{span()[0]:.1f}'], ['highest that the rounding allows', f'{span()[1]:.1f}']]
    return {n: '\n'.join('\t'.join(r) for r in t) + '\n' for n, t in (('1_who_is_in_the_measure', a), ('2_what_the_papers_say', b), ('3_share_of_men', c))}
def plain(s): return ' '.join(s.translate(str.maketrans({'\u2019': "'", '\u2018': "'", '\u201c': '"', '\u201d': '"', '\xa0': ' '})).split())
def check(files):
    bad = []
    def ok(what, got, want): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, t in tables().items():
        with open(f'{ROOT}/tables/{n}.tsv', encoding='utf-8') as f: ok(n, f.read() == t, True)
    ok('men, millions', mil('m26'), 2.1); ok('women, millions', mil('w26'), 3.2); ok('men and women make the total', round(mil('m26') + mil('w26'), 1), mil('a26'))
    ok('about 4 in 10', round(share() / 10), 4); ok('also at both ends of the rounding', [round(x / 10) for x in span()], [4, 4])
    for r in FIG.values():
        ok(f'{r["key"]}: the percentage stands in the sentence', r['percent_of_people_16_and_over'] + '%' in r['words_of_the_paper'], True)
    ok('the refusal', 'this could lead to duplication and poor coordination across multiple strategies, weakening the overall response for men and boys' in words('refusal'), True)
    ok('overlooked', 'can, and have been, overlooked' in words('overlooked'), True); ok('the term in 2022', 'this refers to all victims of any of these offences' in words('term_2022'), True)
    for k, p in files:
        with open(p, encoding='utf-8') as f: t = plain(f.read())
        for r in PAS.values():
            if r['source_key'] == k: ok(f'{k}: {r["key"]} is in the saved text', plain(r['exact_words']) in t, True)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    a = sys.argv[1:]
    if '--check' not in a:
        for n, t in tables().items():
            with open(f'{ROOT}/tables/{n}.tsv', 'w', encoding='utf-8') as f: f.write(t)
    sys.exit(check([x.split('=', 1) for x in a if '=' in x]))
