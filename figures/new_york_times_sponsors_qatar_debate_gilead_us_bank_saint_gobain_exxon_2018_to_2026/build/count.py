#!/usr/bin/env python3
"""Who sponsored or bought what at The New York Times, and one public record on each: makes the tables from sources/ and tests every number of the post.
  python3 build/count.py           writes the tables, then tests
  python3 build/count.py --check   writes nothing; exit 1 when one digit has changed
Python 3, standard library only."""
import csv, os, sys
from datetime import date
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/{n}.tsv', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
SRC = {r['key']: r for r in tsv('sources')}; QUO = tsv('sources/quotations'); SPO = tsv('sources/sponsors'); PAY = tsv('sources/payments')
def words(n): return next(q['exact_words'] for q in QUO if q['order'] == str(n))
def days(a, b): return (date.fromisoformat(b) - date.fromisoformat(a)).days
def one(name): return [r for r in SPO if r['sponsor'] == name]
def put(rows): return '\n'.join('\t'.join(r) for r in rows) + '\n'
def tables():
    a = [['sponsor', 'what_it_sponsored_or_bought', 'day_or_month', 'public_record', 'day_of_the_record', 'dollars_in_the_record', 'days_from_record_to_event', 'paper_on_the_sponsor', 'paper_on_the_record']]
    for r in SPO:
        d = str(days(r['day_of_the_record'], r['day_or_month'])) if len(r['day_of_the_record']) == len(r['day_or_month']) == 10 else ''
        a.append([r['sponsor'], r['what_it_sponsored_or_bought'], r['day_or_month'], r['public_record'], r['day_of_the_record'], r['dollars_in_the_record'], d, SRC[r['source_key']]['address'], SRC[r['record_source_key']]['address']])
    b = [['payer', 'period_begin', 'period_end', 'paid_to', 'words_in_the_return', 'dollars', 'address']] + [[r[k] for k in ('payer', 'period_begin', 'period_end', 'paid_to', 'words_in_the_return', 'dollars')] + [SRC[r['source_key']]['address']] for r in PAY]
    c = [['order', 'exact_words', 'source', 'address']] + [[q['order'], q['exact_words'], SRC[q['source_key']]['source'], SRC[q['source_key']]['address']] for q in QUO]
    return {'1_sponsors_and_public_records': put(a), '2_two_payments_in_tax_returns': put(b), '3_quotations': put(c)}
def check():
    bad = []
    def ok(what, got, want): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, t in tables().items():
        with open(f'{ROOT}/tables/{n}.tsv', encoding='utf-8') as f: ok(n, f.read() == t, True)
    g = one('Gilead Sciences')[0]; u = one('U.S. Bank'); e = one('Exxon')[0]
    ok('days from the settlement to the festival', days(g['day_of_the_record'], g['day_or_month']), 8)
    ok('days from the sponsor release to the settlement', days('2025-04-15', g['day_of_the_record']), 14)
    ok('dollars of the settlement', g['dollars_in_the_record'], '202000000')
    ok('summits with U.S. Bank', [r['day_or_month'][:4] for r in u], ['2022', '2023', '2024', '2025', '2026'])
    ok('dollars of the fine', {r['dollars_in_the_record'] for r in u}, {'37500000'}); ok('days from the fine to the sponsor release', days('2022-07-28', '2022-10-18'), 82)
    ok('Exxon: presentation, then campaign', (e['day_of_the_record'], e['day_or_month']), ('2018-08', '2018-09'))
    ok('payments', [int(r['dollars']) for r in PAY], [1288313, 215466]); ok('museum in millions', round(1288313 / 1e6, 2), 1.29)
    ok('the motion', 'it is time for the U.S. to step aside' in words(1), True); ok('157 programs', '157' in words(11), True)
    ok('the budget', words(29).startswith('$5,000,000'), True); ok('quotations', len(QUO), 29)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' not in sys.argv:
        os.makedirs(f'{ROOT}/tables', exist_ok=True)
        for n, t in tables().items():
            with open(f'{ROOT}/tables/{n}.tsv', 'w', encoding='utf-8') as f: f.write(t)
    sys.exit(check())
