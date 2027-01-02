#!/usr/bin/env python3
"""The gap between men and women, and the gaps by race, in federal sentences: makes the tables from sources/ (Python 3 alone).
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables and the page; exit 1 on any difference"""
import csv, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def rows(n):
    with open(f'{ROOT}/sources/{n}', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
C = rows('commission_2023.tsv'); BY = rows('commission_2023_by_crime.tsv'); OLD = rows('earlier_reports.tsv'); PAP = rows('other_papers.tsv')
A = ('all sentences, length', 'probation only, likelihood', 'prison terms only, length')
def est(a, g): r = [x for x in C if x['analysis'] == a and x['group'] == g]; assert len(r) == 1, (a, g); return float(r[0]['estimate_percent'])
def same_base(e): return round(100 * (100 / (100 + e) - 1), 1) if e < 0 else e
def words(e, a): return f'{abs(e)}% ' + (('less', 'more')[e > 0] + ' likely' if a == A[1] else ('shorter', 'longer')[e > 0])
def tables():
    T = {'1_two_gaps_on_the_card.tsv': [['comparison', 'sentence_length_percent', 'on_the_same_base_percent']] + [[f'{g} against {r}', est(A[0], g), same_base(est(A[0], g))] for g, r in (('women', 'men'), ('Black men', 'white men'))],
         '2_every_comparison_2017_2021.tsv': [['analysis', 'group', 'against', 'estimate_percent', 'on_the_same_base_percent', 'significant', 'page']] + [[x['analysis'], x['group'], x['against'], x['estimate_percent'], same_base(float(x['estimate_percent'])), x['significant'], x['page']] for x in C],
         '3_by_crime_2017_2021.tsv': [list(BY[0])] + [list(x.values()) for x in BY],
         '4_earlier_reports.tsv': [list(OLD[0])] + [list(x.values()) for x in OLD],
         '5_other_papers.tsv': [list(PAP[0])] + [list(x.values()) for x in PAP]}
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in T.items()}
def page_rows():
    G = list(dict.fromkeys((x['group'], x['against']) for x in C)); ns = {(x['analysis'], x['group']) for x in C if x['significant'] == 'no'}
    o = [f'| {g[0].upper() + g[1:]} against {r} | ' + ' | '.join(words(est(a, g), a) + (' (not significant)' if (a, g) in ns else '') for a in A) + ' |' for g, r in G]
    return o + [f"| {x['crime'][0].upper() + x['crime'][1:]} | {x['group'][0].upper() + x['group'][1:]} against {x['against']} | {words(float(x['probation_likelihood_percent']), A[1])}{'' if x['probation_significant'] == 'yes' else ' (not significant)'} | {words(float(x['prison_length_percent']), A[2])}{'' if x['prison_significant'] == 'yes' else ' (not significant)'} |" for x in BY]
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    with open(f'{ROOT}/README.md', encoding='utf-8') as f: page = f.read().splitlines()
    for r in page_rows(): ok('on the page: ' + r, r in page)
    ok('women and Black men, all sentences', [est(A[0], 'women'), est(A[0], 'Black men')], [-29.2, 13.4])
    for a in (A[0], A[2]):
        ok(a + ': widest gap as printed', max((x for x in C if x['analysis'] == a), key=lambda x: abs(float(x['estimate_percent'])))['group'], 'women')
        ok(a + ': widest gap on the same base', max((x for x in C if x['analysis'] == a), key=lambda x: same_base(float(x['estimate_percent'])))['group'], 'women')
    ok('probation: widest as printed', max((x for x in C if x['analysis'] == A[1]), key=lambda x: abs(float(x['estimate_percent'])))['group'], 'women')
    ok('probation: widest on the same base', max((x for x in C if x['analysis'] == A[1]), key=lambda x: same_base(float(x['estimate_percent'])))['group'], 'Hispanic women')
    ok('men against women, percent longer', same_base(-29.2), 41.2)
    ok('probation, same base: women, Hispanic women', [same_base(est(A[1], g)) for g in ('women', 'Hispanic women')], [39.6, 42.2])
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
