#!/usr/bin/env python3
"""The loans of the Los Angeles Times and the rule on newspapers: makes the tables from sources/ (Python 3 alone).
  python3 build/count.py                     writes tables/*.tsv
  python3 build/count.py --check             counts again, compares with the tables, the page and the numbers of the cards; exit 1 on any difference
  python3 build/count.py --check sba=FOLDER  also counts again in the 13 official files (public_*_240930.csv) that you saved yourself; takes some minutes"""
import collections, csv, glob, os, sys
from datetime import date, timedelta
from decimal import Decimal as D
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/{n}', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
LOANS = tsv('sources/sba_newspaper_loans_5_million_and_more.tsv'); SIZES = tsv('sources/all_ppp_loans_by_size.tsv'); WORDS = {r['key']: r['exact_words'] for r in tsv('sources/passages.tsv')}
LAT, SDUT = '4048268605', '2258478706'; MEDIAN = D(20690); TOP = D(10000000)
def loan(n): return next(r for r in LOANS if r['LoanNumber'] == n)
def amount(n): return D(loan(n)['CurrentApprovalAmount'])
def day(s): m, d, y = map(int, s.split('/')); return date(y, m, d)
def total(): return sum(int(r['loans']) for r in SIZES)
def up_to(x): return sum(int(r['loans']) for r in SIZES if D(r['up_to_dollars']) <= x)
def interest_days(n): return (D(loan(n)['ForgivenessAmount']) - amount(n)) / (amount(n) * D('0.01') / 365)
def tables():
    a = [['loan_number', 'borrower', 'state', 'approved', 'amount_dollars', 'forgiveness_dollars', 'forgiveness_day', 'jobs_reported']] + [[r['LoanNumber'], r['BorrowerName'], r['BorrowerState'], day(r['DateApproved']), f"{D(r['CurrentApprovalAmount']):.2f}", f"{D(r['ForgivenessAmount']):.2f}", day(r['ForgivenessDate']), r['JobsReported']] for r in LOANS]
    b = [['more_than_dollars', 'up_to_dollars', 'loans', 'loans_up_to_here_percent']]; s = 0
    for r in SIZES: s += int(r['loans']); b.append([r['more_than_dollars'], r['up_to_dollars'], r['loans'], f'{100 * s / total():.2f}'])
    return {'1_newspaper_loans_of_5_million_dollars_and_more.tsv': a, '2_all_loans_by_size.tsv': b}
def text(t): return '\n'.join('\t'.join(map(str, r)) for r in t) + '\n'
def check(folder):
    bad = []
    def ok(what, got, want): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, t in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok(n, f.read() == text(t), True)
    ok('the Times: loan', amount(LAT), TOP); ok('approved', day(loan(LAT)['DateApproved']), date(2021, 3, 17)); ok('forgiveness', (loan(LAT)['ForgivenessAmount'], day(loan(LAT)['ForgivenessDate'])), ('10226849.32', date(2023, 6, 30)))
    ok('the Union-Tribune: loan', amount(SDUT), D(8621197)); ok('forgiveness, Union-Tribune', (loan(SDUT)['ForgivenessAmount'], day(loan(SDUT)['ForgivenessDate'])), ('8744245.33', date(2023, 7, 12)))
    ok('both', amount(LAT) + amount(SDUT), D(18621197)); ok('days between', (day(loan(SDUT)['DateApproved']) - day(loan(LAT)['DateApproved'])).days, 11)
    ok('interest of 1% a year, days, Times', round(interest_days(LAT)), 828); ok('the same, Union-Tribune', round(interest_days(SDUT)), 521)
    ok('newspaper loans at the maximum', sum(D(r['CurrentApprovalAmount']) == TOP for r in LOANS), 5); ok('newspaper loans of $5 million and more', len(LOANS), 14)
    ok('all loans', total(), 11468210); ok('half stands at the median', up_to(D('20000')) < total() / 2 <= up_to(MEDIAN), True)
    with open(f'{ROOT}/README.md', encoding='utf-8') as f: p = f.read()
    for w in ('$10,000,000', '$10,226,849.32', '$8,621,197', '$8,744,245.33', '$18,621,197', '$20,690', '11,468,210'): ok(f'page has {w}', w in p, True)
    for r in LOANS: ok(f"page row {r['LoanNumber']}", f"{D(r['CurrentApprovalAmount']):,.0f} | {D(r['ForgivenessAmount']):,.0f} |" in p, True)
    if folder:
        c = collections.Counter(); rows = []; files = sorted(glob.glob(f'{folder}/public_*_240930.csv')); ok('official files', len(files), 13)
        for n in files:
            with open(n, encoding='utf-8', errors='replace', newline='') as f:
                for r in csv.DictReader(f):
                    x = D(r['CurrentApprovalAmount']); c[x] += 1
                    if r['NAICSCode'] == '511110' and x >= 5000000: rows.append(r)
        ok('all loans, official files', sum(c.values()), total()); s = 0
        for x in sorted(c):
            s += c[x]
            if 2 * s >= total(): ok('median, official files', x, MEDIAN); break
        ok('newspaper rows, official files', sorted([r[k] for k in LOANS[0]] for r in rows) == sorted(list(r.values()) for r in LOANS), True)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    a = sys.argv[1:]
    if '--check' not in a:
        for n, t in tables().items():
            with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(text(t))
        sys.exit(0)
    sys.exit(check(next((x[4:] for x in a if x.startswith('sba=')), None)))
