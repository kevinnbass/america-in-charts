#!/usr/bin/env python3
"""About 300 VA decisions signed with no document opened: makes the tables from sources/ and checks every number of the page and the cards.
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables and with the printed numbers; exit 1 on any difference
  python3 build/count.py --check report=FILE   also looks up each passage in the text of the report that you saved yourself (pdftotext -layout)
Python 3, standard library only."""
import csv, os, re, sys
from decimal import Decimal as Dec, ROUND_HALF_UP
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/sources/{n}.tsv', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
PASS = {r['key']: r for r in tsv('report_passages')}
CELL = {(r['table'], r['row'], r['column']): Dec(r['value']) for r in tsv('report_tables')}
STATUS = tsv('status_of_the_recommendations')
WORDS = {'four': 4, 'six': 6}
def words(k): return PASS[k]['exact_words']
def num(k, pattern):
    """the one number that stands at this place of a passage"""
    m = re.search(pattern, words(k)); v = m[1].replace(',', ''); return Dec(WORDS.get(v, v))
DECISIONS = num('population', r'included ([\d,]+) rating')
UNOPENED = num('about_300', r'about (\d+) rating')
OPENED = num('documents_by_kind', r'approximately ([\d,]+) documents')
KINDS = [('claim applications', num('documents_by_kind', r'and (\d+) were claim')), ('military separation documents', num('documents_by_kind', r'only (\w+) were military')), ('power of attorney forms', num('documents_by_kind', r'(\w+) were power'))]
DRAWN, WRONG, PAY = CELL['sample', 'decisions', 'drawn'], num('sample_errors', r', (\d+) contained'), CELL['D.2', 'payment_errors', 'sample_count']
SCORE, NARR = num('quality_score', r'about ([\d.]+) percent'), num('narratives', r'About (\d+) percent')
YEARS = ('2022', '2023', '2024')
def rnd(x, n='1'): return Dec(x).quantize(Dec(n), ROUND_HALF_UP)
def tables():
    c = lambda t, r, k: CELL[t, r, k]
    T = {'1_decisions_signed_january_to_june_2024.tsv': [['what', 'number', 'page_of_the_report'],
           ['decisions signed by one senior reviewer', DECISIONS, 40], ['of these, no document opened before signing (about)', UNOPENED, 7], ['documents opened in the six months (about)', OPENED, 7]] + [[f'of these, {k}', v, 7] for k, v in KINDS] + [['of these, written summaries of the decision, percent (about)', NARR, 7]],
         '2_sample_of_32.tsv': [['what', 'number', 'page_of_the_report'], ['decisions drawn at random', DRAWN, 40], ['only the written summary opened', num('sample_opened', r'In (\d+) of'), 14], ['no document opened', DRAWN - num('sample_opened', r'In (\d+) of'), 14], ['at least one mistake', WRONG, 14], ['no mistake', DRAWN - WRONG, 14], ['wrong payment, too much or too little', PAY, 42],
           ['projected to all decisions: at least one mistake', c('D.1', 'at_least_one_error', 'estimate'), 42], ['lower limit, 90 percent confidence', c('D.1', 'at_least_one_error', 'lower_limit'), 42], ['upper limit, 90 percent confidence', c('D.1', 'at_least_one_error', 'upper_limit'), 42],
           ['wrong payments, lower limit in dollars', c('D.2', 'payment_errors', 'lower_limit_dollars'), 42]],
         '3_minutes_and_claims_by_fiscal_year.tsv': [['fiscal_year', 'reviewer_minutes_per_sign_off', 'other_senior_reviewers_nationwide_minutes', 'reviewer_claims_signed', 'other_senior_reviewers_nationwide_average_claims']] + [[y, c('1', y, 'reviewer_minutes'), c('1', y, 'national_others_minutes'), c('2', y, 'reviewer_claims'), c('2', y, 'national_others_average_claims')] for y in YEARS]}
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in T.items()}
def plain(s): return re.sub(r'(?<=[a-z%"][.,])\d{1,2}(?= )', '', ' '.join(s.translate(str.maketrans({'\u2019': "'", '\u2018': "'", '\u201c': '"', '\u201d': '"'})).split()))
def check(files):
    bad = []
    def ok(what, got, want): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x, True)
    ok('decisions, no document opened, documents opened', [int(DECISIONS), int(UNOPENED), int(OPENED)], [15599, 300, 17700])
    ok('applications, military papers, powers of attorney', [int(v) for _, v in KINDS], [28, 6, 4]); ok('summaries, percent', int(NARR), 91)
    ok('sample: drawn, with a mistake, wrong payment', [int(DRAWN), int(WRONG), int(PAY)], [32, 27, 4]); ok('the table agrees with the sentence', CELL['D.1', 'at_least_one_error', 'sample_count'], WRONG)
    ok('sample: one of 32 with no document opened', int(DRAWN - num('sample_opened', r'In (\d+) of')), 1)
    ok('27 of 32 in percent', str(rnd(100 * WRONG / DRAWN)), '84'); ok('projected to 15,599', rnd(WRONG / DRAWN * DECISIONS), CELL['D.1', 'at_least_one_error', 'estimate'])
    ok('limits in percent', [str(rnd(100 * CELL['D.1', 'at_least_one_error', k] / DECISIONS)) for k in ('lower_limit', 'upper_limit')], ['73', '95']); ok('limits', [int(CELL['D.1', 'at_least_one_error', k]) for k in ('lower_limit', 'upper_limit')], [11437, 14886])
    ok('payments: estimate minus margin', CELL['D.2', 'payment_errors', 'estimate_dollars'] - CELL['D.2', 'payment_errors', 'margin_dollars'], CELL['D.2', 'payment_errors', 'lower_limit_dollars']); ok('payments, lower limit', int(CELL['D.2', 'payment_errors', 'lower_limit_dollars']), 2160514)
    ok('claims add up', [sum(CELL['2', y, k] for y in YEARS) for k in ('reviewer_claims', 'national_others_average_claims')], [CELL['2', 'total', k] for k in ('reviewer_claims', 'national_others_average_claims')])
    ok('claims of the reviewer', [int(CELL['2', y, 'reviewer_claims']) for y in YEARS + ('total',)], [17448, 39638, 28225, 85311]); ok('claims, average of the others', [int(CELL['2', y, 'national_others_average_claims']) for y in YEARS + ('total',)], [1222, 1509, 1801, 4532])
    ok('minutes', [[str(CELL['1', y, k]) for k in ('reviewer_minutes', 'national_others_minutes')] for y in YEARS], [['6.3', '21.7'], ['3.6', '20.9'], ['4.2', '20.8']])
    ok('quality score', [str(SCORE), str(rnd(SCORE))], ['96.9', '97']); ok('simple claims, percent', int(num('simple_claims', r'about (\d+) percent')), 55); ok('claims sent back for correction', int(num('va_29_claims', r'list of (\d+) claims')), 29)
    ok('recommendations closed', [(r['status'], r['closed']) for r in STATUS], [('Closed-Implemented', '2026-08-06')] * 2)
    for k, p in files:
        with open(p, encoding='utf-8') as f: t = {m[1]: plain(x) for x in f.read().split('\f') for m in [re.search(r'Page ([0-9ivx]+) \|', x)] if m}
        for q in PASS.values(): ok(f'passage {q["key"]} is on page {q["page"]}', q['exact_words'] in t[q['page']], True)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    a = sys.argv[1:]
    if '--check' not in a:
        os.makedirs(f'{ROOT}/tables', exist_ok=True)
        for n, x in tables().items():
            with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
    sys.exit(check([x.split('=', 1) for x in a if '=' in x]))
