#!/usr/bin/env python3
"""Callbacks for men and women: makes the tables from sources/ and checks the numbers of the page and the cards.
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables and with the numbers in words; exit 1 on any difference"""
import csv, os, sys
from decimal import Decimal as D, ROUND_HALF_UP
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/sources/{n}', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
FIRMS, IND = tsv('table_f6_97_companies.tsv'), {q['industry_code']: q for q in tsv('table_f3_19_industries.tsv')}
M, W, G = 'men_contacted', 'women_contacted', 'log_gap_men_minus_women'
CLOTHES = [q for q in FIRMS if q['industry_code'] == '56']; OTHERS = [q for q in FIRMS if q['industry_code'] != '56']
def mean(rows, k): return sum(D(q[k]) for q in rows) / len(rows)
def per100(x): return int((x * 100).quantize(D(1), ROUND_HALF_UP))
def one(x): return str((x * 100).quantize(D('0.1'), ROUND_HALF_UP))
MEN4 = [q for q in FIRMS if q['grade_without_industry'] in '12']; WOMEN4 = [q for q in FIRMS if q['grade_without_industry'] == '4']
def tables():
    g = [['group', 'companies', 'applications', 'men_called_back_per_100', 'women_called_back_per_100', 'men_minus_women']]
    for n, r in (('clothing chains', CLOTHES), ('all other companies', OTHERS), ('all companies', FIRMS)): g.append([n, len(r), sum(int(q['applications']) for q in r), one(mean(r, M)), one(mean(r, W)), one(mean(r, M) - mean(r, W))])
    i = []
    for c, q in IND.items():
        r = [x for x in FIRMS if x['industry_code'] == c]; i.append([q['industry'], c, len(r), sum(int(x['applications']) for x in r), one(mean(r, M)), one(mean(r, W)), one(mean(r, M) - mean(r, W)), f'{mean(r, G):.3f}'])
    i.sort(key=lambda v: D(v[6]))
    h = ['company', 'applications', 'men_called_back_per_100', 'women_called_back_per_100']; f = lambda q: [q['company'], q['applications'], per100(D(q[M])), per100(D(q[W]))]
    t = {'1_clothing_chains_and_the_rest.tsv': g, '2_by_industry.tsv': [['industry', 'industry_code', 'companies', 'applications', 'men_called_back_per_100', 'women_called_back_per_100', 'men_minus_women', 'average_log_gap']] + i,
         '3_five_clothing_chains.tsv': [h] + [f(q) for q in CLOTHES], '4_eight_companies_with_a_strong_preference.tsv': [h + ['graded_as_favoring']] + [f(q) + ['men'] for q in MEN4] + [f(q) + ['women'] for q in WOMEN4],
         '5_all_97_companies.tsv': [h + ['industry']] + [f(q) + [IND[q['industry_code']]['industry']] for q in FIRMS]}
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in t.items()}
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    ok('companies and applications, as the 2024 study prints them', (len(FIRMS), sum(int(q['applications']) for q in FIRMS)), (97, 78910))
    ok('every industry has the companies and applications that the study prints', [c for c, q in IND.items() if (len([x for x in FIRMS if x['industry_code'] == c]), sum(int(x['applications']) for x in FIRMS if x['industry_code'] == c)) != (int(q['companies']), int(q['applications']))], [])
    ok('average of all 97, printed as 0.244 and 0.248', [f'{mean(FIRMS, k):.3f}' for k in (M, W)], ['0.244', '0.248'])
    ok('clothing chains, men and women per 100', (len(CLOTHES), one(mean(CLOTHES, M)), one(mean(CLOTHES, W))), (5, '21.0', '30.0'))
    ok('other companies, men and women per 100', (len(OTHERS), one(mean(OTHERS, M)), one(mean(OTHERS, W))), (92, '24.6', '24.5'))
    ok('clothing chains that called women back more often', sum(D(q[W]) > D(q[M]) for q in CLOTHES), 5)
    ok('Ascena, men and women', [(q[M], q[W]) for q in FIRMS if q['company'].startswith('Ascena')], [('0.21', '0.42')])
    ok('Builders FirstSource, men and women', [(q[M], q[W]) for q in FIRMS if q['company'].startswith('Builders')], [('0.11', '0.02')])
    ok('graded as strongly favoring men, women', (len(MEN4), len(WOMEN4)), (4, 4))
    d = sorted((abs(mean([x for x in FIRMS if x['industry_code'] == c], M) - mean([x for x in FIRMS if x['industry_code'] == c], W)), c) for c in IND)
    ok('largest and second largest gap between men and women', [(c, one(v)) for v, c in d[:-3:-1]], [('56', '9.0'), ('48', '4.8')])
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
