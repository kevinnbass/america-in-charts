#!/usr/bin/env python3
"""The stock exchange rule, the exception for news outlets, and the newspaper loans: makes the tables from sources/ and checks the numbers of the page and the cards.
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables and with the numbers in words; exit 1 on any difference
Python 3, standard library only."""
import csv, os, sys
from decimal import Decimal as D
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/sources/{n}', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
LAW_DAY = '2020-12-27'
GAN, BIG, WORDS = tsv('gannett_34_loans.tsv'), tsv('newspaper_loans_5_million_and_more.tsv'), {r['key']: r for r in tsv('passages.tsv')}
def words(k): return WORDS[k]['exact_words']
def total(rows, k='approved_dollars'): return sum(D(r[k]) for r in rows)
def after(rows): return [r for r in rows if r['approved'] > LAW_DAY]
def before(rows): return [r for r in rows if r['approved'] <= LAW_DAY]
def states(): return sorted({r['state'] for r in GAN})
def tables():
    s = [['state', 'loans', 'approved_dollars', 'forgiven_dollars']] + [[x, len(g), total(g), total(g, 'forgiven_dollars')] for x in states() for g in [[r for r in GAN if r['state'] == x]]]
    s.append(['all', len(GAN), total(GAN), total(GAN, 'forgiven_dollars')])
    b = [['borrower', 'approved', 'before_or_after_the_exception', 'approved_dollars', 'forgiven_dollars', 'forgiven_on']] + [[r['borrower'], r['approved'], 'after' if r in after(BIG) else 'before', r['approved_dollars'], r['forgiven_dollars'], r['forgiven_on']] for r in BIG]
    p = [['rule', 'page', 'exact_words']] + [[k, WORDS[k]['page'], words(k)] for k in ('barred', 'owner', 'size', 'promise', 'restaurants', 'cap', 'internet')]
    return {n: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for n, v in (('1_gannett_loans_by_state.tsv', s), ('2_newspaper_loans_5_million_and_more.tsv', b), ('3_words_of_the_rules.tsv', p))}
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    ok('loans to the Gannett companies', (len(GAN), len({r['loan_number'] for r in GAN}), len({r['borrower'] for r in GAN})), (34, 34, 34)); ok('states', len(states()), 26)
    ok('their sum', str(total(GAN)), '16360000'); ok('the sum that Gannett reported, in millions', f'{total(GAN) / 1000000:.1f}', '16.4'); ok('Gannett says so', '$16.4 million' in words('gannett'))
    ok('forgiven, with interest', str(total(GAN, 'forgiven_dollars')), '16416341.10'); ok('each forgiven at least in full', all(D(r['forgiven_dollars']) >= D(r['approved_dollars']) for r in GAN)); ok('all forgiven in 2021', {r['forgiven_on'][:4] for r in GAN}, {'2021'})
    ok('first and last approval', (min(r['approved'] for r in GAN), max(r['approved'] for r in GAN)), ('2021-04-15', '2021-05-07')); ok('smallest and largest', (min(int(r['approved_dollars']) for r in GAN), max(int(r['approved_dollars']) for r in GAN)), (77500, 3137500))
    ok('below the cap for one corporate group', total(GAN) < 20000000); ok('newspaper loans of $5 million and more', (len(BIG), len(after(BIG)), len(before(BIG))), (14, 8, 6))
    ok('loans of exactly $10 million, after and before', (sum(D(r['approved_dollars']) == 10000000 for r in after(BIG)), sum(D(r['approved_dollars']) == 10000000 for r in before(BIG))), (4, 1))
    ok('their sums, after and before', (str(total(after(BIG))), str(total(before(BIG)))), ('71477077', '47426189.49')); ok('not forgiven in full', [r['borrower'] for r in BIG if D(r['forgiven_dollars']) < D(r['approved_dollars'])], ['PAXTON MEDIA GROUP LLC'])
    ok('the words that bar', 'shall be ineligible to receive a covered loan' in words('barred')); ok('the words that except', 'shall not consider' in words('owner') and 'owns or controls' in words('owner'))
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
