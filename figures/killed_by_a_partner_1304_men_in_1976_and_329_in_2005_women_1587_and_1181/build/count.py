#!/usr/bin/env python3
"""Killed by a partner, 1976 to 2005: makes the tables from sources/ and checks the numbers of the page and the cards.
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables and with the numbers in words; exit 1 on any difference"""
import csv, os, sys
sys.dont_write_bytecode = True
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/sources/{n}', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
G = {int(q['year']): {k: int(v) for k, v in q.items() if k != 'year'} for q in tsv('bjs_victims_by_gender_1976_2005.tsv')}
B = {int(q['year']): {k: int(v) for k, v in q.items() if k != 'year'} for q in tsv('bjs_partner_victims_by_race_1976_2005.tsv')}
S, Q = tsv('study_of_48_cities_table_3_policy_rows.tsv'), {int(q['n']): q for q in tsv('passages.tsv')}
M, F, MO = 'men_killed_by_a_partner', 'women_killed_by_a_partner', 'men_all_other'
YEARS = list(range(1976, 2006))
def fall(a, b): return 100 * (b / a - 1)
def tables():
    def change(name, a, b): return [name, a, b, f'{fall(a, b):+.1f}']
    k = [('white men', 'white_men'), ('Black men', 'black_men'), ('white women', 'white_women'), ('Black women', 'black_women')]
    t = {'1_killed_by_a_partner_1976_2005.tsv': [['year', 'men', 'women', 'men_as_percent_of_both', 'all_other_murders_of_men']] + [[y, G[y][M], G[y][F], f'{100 * G[y][M] / (G[y][M] + G[y][F]):.1f}', G[y][MO]] for y in YEARS],
         '2_change_1976_to_2005.tsv': [['who', '1976', '2005', 'change_percent'], change('men killed by a partner', G[1976][M], G[2005][M]), change('women killed by a partner', G[1976][F], G[2005][F]), change('all other murders of men', G[1976][MO], G[2005][MO])] + [change(n + ' killed by a partner', B[1976][c], B[2005][c]) for n, c in k]}
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in t.items()}
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    ok('every year from 1976 to 2005', (sorted(G), sorted(B)), (YEARS, YEARS))
    ok('men 1976 and 2005', (G[1976][M], G[2005][M]), (1304, 329)); ok('women 1976 and 2005', (G[1976][F], G[2005][F]), (1587, 1181))
    ok('fall, men and women', (f'{fall(G[1976][M], G[2005][M]):.1f}', f'{fall(G[1976][F], G[2005][F]):.1f}'), ('-74.8', '-25.6'))
    ok('men for every six women in 1976', f'{6 * G[1976][M] / G[1976][F]:.1f}', '4.9')
    ok('all other murders of men', (G[1976][MO], G[2005][MO]), (12867, 12793)); ok('lowest and highest year of these', (min(G[y][MO] for y in YEARS), max(G[y][MO] for y in YEARS)), (11324, 18536))
    ok('partner and other add up to the total, one apart at most', all(abs(G[y][a] + G[y][b] - G[y][c]) <= 1 for y in YEARS for a, b, c in ((M, MO, 'men_total'), (F, 'women_all_other', 'women_total'))))
    ok('the table by race has never more than 20 fewer and 1 more', all(-20 <= sum(B[y][r + s] for r in ('white', 'black', 'other')) - G[y][k] <= 1 for y in YEARS for s, k in (('_men', M), ('_women', F))))
    ok('fall by race', [f'{fall(B[1976][c], B[2005][c]):.0f}' for c in ('black_men', 'white_men', 'black_women', 'white_women')], ['-83', '-61', '-52', '-6'])
    ok('rows of the city study on help, laws and welfare that went with fewer and with more', [sum(q['went_with'] == w for q in S) for w in ('fewer', 'more')], [13, 8])
    ok('the same, only men', [sum(q['went_with'] == w and q['victim'].endswith(' men') for q in S) for w in ('fewer', 'more')], [7, 3])
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
