#!/usr/bin/env python3
"""Shop class and boys: makes the tables from sources/ and checks every number of the post.
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables and with the numbers in the post; exit 1 on any difference"""
import csv, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
YEARS = (1990, 2000, 2005, 2009, 2019)
TRADES = ('ACOCRED', 'MFGCRED', 'TDLCRED')  # architecture and construction; manufacturing; transportation, distribution, and logistics
def tsv(n):
    with open(f'{ROOT}/sources/{n}', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t'))
SHARE = {(int(r['year']), r['variables'], r['category']): (float(r['percent']), float(r['standard_error'])) for r in tsv('naep_transcript_study_shares.tsv') if r['percent']}
CREDIT = {(int(r['year']), r['code'], r['sex']): (float(r['credits']), float(r['standard_error'])) for r in tsv('naep_transcript_study_credits.tsv')}
def chain(y, sex, engineering=False):
    """the steps of: none in transport, then none in manufacturing among those, then none in construction among those (then none in engineering)"""
    s = [SHARE[y, 'TDLC1+SEX', f'No+{sex}'], SHARE[y, 'MFGC1+TDLC1+SEX', f'No+No+{sex}'], SHARE[y, 'ACOC1+MFGC1+TDLC1+SEX', f'No+No+No+{sex}']]
    return s + [SHARE[y, 'ENTC1+ACOC1+MFGC1+TDLC1+SEX', f'No+No+No+No+{sex}']] if engineering else s
def shop(y, sex='Male', engineering=False):
    """percent of graduates with at least one credit in construction, manufacturing or transport; nobody is counted twice"""
    p = 1
    for v, _ in chain(y, sex, engineering): p *= v / 100
    return 100 - 100 * p
def margin(y, sex='Male'):
    """rough standard error, in points, with the steps taken as independent"""
    c = chain(y, sex); return (100 - shop(y, sex)) * sum((e / v) ** 2 for v, e in c) ** .5
def one(y, var, sex='Male'): return SHARE[y, var + '+SEX', 'Yes+' + sex][0]
def credits(y, codes, sex='Male'): return sum(CREDIT[y, c, sex][0] for c in ((codes,) if isinstance(codes, str) else codes))
def more_boys():
    """boys of the class of 2019 who would have a shop credit at the share of 1990 (public and private graduates, the base of the study)"""
    g = int(tsv('high_school_graduates_2019.tsv')[0]['all']); return g * SHARE[2019, 'SEX', 'Male'][0] / 100 * (shop(1990) - shop(2019)) / 100
FIELDS = [('ACOC1', 'architecture and construction'), ('MFGC1', 'manufacturing'), ('TDLC1', 'transportation, distribution, and logistics'), ('ENTC1', 'engineering and technology'), ('ITC1', 'information technology'), ('HCSC1', 'health care sciences'), ('CTE1', 'any career and technical education')]
def tables():
    f = lambda v: f'{v:.1f}'
    out = {'1_graduates_with_a_shop_class_credit_1990_2019.tsv': [['class_of', 'boys_percent', 'boys_standard_error', 'girls_percent', 'girls_standard_error', 'boys_percent_with_engineering', 'girls_percent_with_engineering']] + [[y, f(shop(y)), f(margin(y)), f(shop(y, 'Female')), f(margin(y, 'Female')), f(shop(y, 'Male', True)), f(shop(y, 'Female', True))] for y in YEARS]}
    def cell(y, v, s):
        k = (y, v + '+SEX', 'Yes+' + s); return f(SHARE[k][0]) if k in SHARE else 'under 0.5'
    out['2_graduates_with_a_credit_by_field.tsv'] = [['field', 'sex'] + list(YEARS)] + [[n, s] + [cell(y, v, x) for y in YEARS] for v, n in FIELDS for x, s in (('Male', 'boys'), ('Female', 'girls'))]
    names = {r['code']: r['field'] for r in tsv('naep_transcript_study_credits.tsv')}
    rows = [[n, s] + [f'{credits(y, c, x):.2f}' for y in YEARS] for c, n in [(TRADES, 'construction, manufacturing and transportation together')] + list(names.items()) for x, s in (('Male', 'boys'), ('Female', 'girls'))]
    out['3_average_credits_by_field.tsv'] = [['field', 'sex'] + list(YEARS)] + rows
    out['4_older_count_trade_and_industry_1982_1998.tsv'] = [['class_of', 'boys_percent', 'girls_percent']] + [[r['graduates_of'], r['male_percent'], r['female_percent']] for r in tsv('transcript_tabulations_1982_1998.tsv')]
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in out.items()}
def check():
    bad = []
    def ok(what, got, want): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x, True)
    ok('boys with a shop credit, 1990 to 2019', [round(shop(y)) for y in YEARS], [38, 35, 29, 26, 22]); ok('girls with a shop credit', [round(shop(y, 'Female')) for y in YEARS], [5, 7, 4, 4, 3])
    ok('lower in every study than in the one before', all(shop(b) < shop(a) for a, b in zip(YEARS, YEARS[1:])), True)
    ok('the fall is more than ten times its margin', (shop(1990) - shop(2019)) > 10 * (margin(1990) ** 2 + margin(2019) ** 2) ** .5, True)
    ok('boys with engineering counted in, 1990 and 2019', (round(shop(1990, 'Male', True)), round(shop(2019, 'Male', True))), (48, 37))
    ok('more boys at the share of 1990, thousand', round(more_boys() / 1000), 309)
    ok('boys: shop credits 1990 and 2019', (round(credits(1990, TRADES), 1), round(credits(2019, TRADES), 1)), (1.2, 0.7))
    ok('boys: shop credits down, percent', round(100 - 100 * credits(2019, TRADES) / credits(1990, TRADES)), 46)
    ok('boys: all credits 1990 and 2019', (round(credits(1990, 'TCRED'), 1), round(credits(2019, 'TCRED'), 1)), (23.4, 27.9))
    ok('boys: math and science credits 1990 and 2019', tuple(round(credits(y, ('MTHCRED', 'SCICRED')), 1) for y in (1990, 2019)), (6.1, 7.8))
    ok('boys: all career credits 1990 and 2019', tuple(round(credits(y, 'CTECRED'), 1) for y in (1990, 2019)), (3.8, 3.5))
    ok('boys: computer credit 1990 and 2019', (round(one(1990, 'ITC1')), round(one(2019, 'ITC1'))), (22, 34)); ok('boys: health care credit 2019', round(one(2019, 'HCSC1')), 7); ok('boys: engineering credit 1990 and 2019', (round(one(1990, 'ENTC1')), round(one(2019, 'ENTC1'))), (18, 20))
    for r in tsv('report_2019_at_least_one_credit_by_sex.tsv'):
        v = {n: v for v, n in FIELDS}[r['field']]; ok(f"the printed report agrees: {r['field']}, {r['sex']}", [abs(one(y, v, r['sex']) - float(r[str(y)])) <= .51 for y in (1990, 2000, 2009, 2019)], [True] * 4)
    o = {int(r['graduates_of']): round(float(r['male_percent'])) for r in tsv('transcript_tabulations_1982_1998.tsv')}; ok('older count, boys, 1982 and 1990', (o[1982], o[1990]), (55, 47))
    three = lambda y: 100 - SHARE[y, 'TDLC3+SEX', 'No+Male'][0] * SHARE[y, 'MFGC3+TDLC3+SEX', 'No+No+Male'][0] * SHARE[y, 'ACOC3+MFGC3+TDLC3+SEX', 'No+No+No+Male'][0] / 1e4; ok('boys with three or more credits in one of the shop fields, 1990 and 2019', (round(three(1990)), round(three(2019))), (13, 7))
    h = tsv('cte_table_h181_public_graduates.tsv'); ok('second source, boys, construction + engineering and production + repair, 1992, 2004, 2013', [round(sum(float(r['male_' + y]) for r in h), 2) for y in ('1992', '2004', '2013')], [1.49, 1.26, 1.04])
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
