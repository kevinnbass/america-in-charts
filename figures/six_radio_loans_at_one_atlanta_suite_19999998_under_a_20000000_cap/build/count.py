#!/usr/bin/env python3
"""Six radio loans at one Atlanta suite: makes the tables from the rows and passages in sources/ (Python 3 alone).
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables, the page and the cards; exit 1 on any difference"""
import csv, os, re, sys
from decimal import Decimal as D
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SUITE = '3280 PEACHTREE RD NW SUITE 2200'
def read(n):
    with open(f'{ROOT}/{n}', encoding='utf-8', newline='') as f: return list(csv.DictReader(f, delimiter='\t'))
LOANS = read('sources/radio_station_first_draw_loans_150k_and_more.tsv'); WORDS = {r['key']: r['value_or_words'] for r in read('sources/passages.tsv')}
SIX = sorted((r for r in LOANS if r['BorrowerAddress'].upper() == SUITE), key=lambda r: -D(r['InitialApprovalAmount']))
def total(rows, k='InitialApprovalAmount'): return sum(D(r[k]) for r in rows)
CAP = D(re.search(r'in no event receive more than \$([\d,]+)', WORDS['group_limit'])[1].replace(',', ''))
SIZE = D(WORDS['radio_size_limit_million_dollars']) * 10 ** 6
REVENUE = {y: D(WORDS[f'cumulus_revenue_{y}_dollars']) for y in (2020, 2021)}
def year(y): return [r for r in LOANS if r['DateApproved'].endswith(str(y))]
def day(s): m, d, y = s.split('/'); return f'{y}-{m}-{d}'
def name(r): return {'CUMULUS BROADCASTING LLC': 'Cumulus Broadcasting LLC', 'CMP SUSQUEHANNA LLC': 'CMP Susquehanna LLC', 'SAN FRANCISCO RADIO ASSETS LLC': 'San Francisco Radio Assets LLC', 'CHICAGO FM RADIO ASSETS LLC': 'Chicago FM Radio Assets LLC', 'CHICAGO RADIO ASSETS LLC': 'Chicago Radio Assets LLC', 'DC RADIO ASSETS LLC': 'DC Radio Assets LLC'}[r['BorrowerName']]
def tables():
    a = [['borrower', 'loan_number', 'paid_out', 'loan_dollars', 'employees_listed', 'forgiven_on', 'forgiven_dollars', 'bank', 'row_in_official_file']]
    a += [[name(r), r['LoanNumber'], day(r['DateApproved']), r['InitialApprovalAmount'], r['JobsReported'], day(r['ForgivenessDate']), r['ForgivenessAmount'], r['OriginatingLender'], r['row_in_file']] for r in SIX]
    a += [['all six', '', '', total(SIX), total(SIX, 'JobsReported'), '', total(SIX, 'ForgivenessAmount'), '', ''], ['limit for one corporate group', '', '', CAP, '', '', '', '', ''], ['limit minus the six loans', '', '', CAP - total(SIX), '', '', '', '', '']]
    b = [['year', 'radio_first_draw_loans_150k_and_more', 'dollars', 'of_it_the_six_loans_dollars', 'share_percent']] + [[y, len(year(y)), total(year(y)), total([r for r in SIX if r in year(y)]), round(100 * total([r for r in SIX if r in year(y)]) / total(year(y)), 1)] for y in (2020, 2021)]
    b += [['2020 and 2021', len(LOANS), total(LOANS), total(SIX), round(100 * total(SIX) / total(LOANS), 1)]]
    c = [['what', 'dollars', 'times_the_size_limit'], ['largest yearly receipts of a small radio station business, subsidiaries included', int(SIZE), 1]] + [[f'Cumulus Media, revenue {y}', REVENUE[y], round(REVENUE[y] / SIZE, 1)] for y in REVENUE]
    return {n: '\n'.join('\t'.join(map(str, r)) for r in t) + '\n' for n, t in (('1_six_loans.tsv', a), ('2_radio_first_draw_loans_by_year.tsv', b), ('3_size_limit_and_cumulus_revenue.tsv', c))}
def page_rows():
    m = lambda x: f'${D(x):,}'
    return [f'| {name(r)} | {day(r["DateApproved"])} | {m(r["InitialApprovalAmount"])} | {r["JobsReported"]} | {day(r["ForgivenessDate"])} | {m(r["ForgivenessAmount"])} |' for r in SIX] + [f'| **All six** | | **{m(total(SIX))}** | {total(SIX, "JobsReported"):,} | | **{m(total(SIX, "ForgivenessAmount"))}** |', f'| **Limit for one corporate group** | | **{m(CAP)}** | | | |']
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got if got is not True else '', '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    with open(f'{ROOT}/README.md', encoding='utf-8') as f: page = f.read()
    ok('rows of the table on the page', all(r in page for r in page_rows()))
    ok('six loans, six borrowers', [len(SIX), len({r['BorrowerName'] for r in SIX}), len({r['LoanNumber'] for r in SIX})], [6, 6, 6])
    ok('one bank, one code, first loans, fully paid out, not changed later', all(r['OriginatingLender'] == 'Fifth Third Bank' and r['NAICSCode'] == '515112' and r['ProcessingMethod'] == 'PPP' and r['UndisbursedAmount'] == '0' and r['InitialApprovalAmount'] == r['CurrentApprovalAmount'] and r['DateApproved'][:2] + r['DateApproved'][6:] == '032021' for r in SIX))
    ok('sum, limit, difference', [int(total(SIX)), int(CAP), int(CAP - total(SIX))], [19999998, 20000000, 2])
    ok('forgiven, all in October 2021, none below its loan', [str(total(SIX, 'ForgivenessAmount')), all(r['ForgivenessDate'][:2] + r['ForgivenessDate'][6:] == '102021' and D(r['ForgivenessAmount']) >= D(r['InitialApprovalAmount']) for r in SIX)], ['20107878.38', True])
    ok('radio loans and dollars, 2020 and 2021', [[len(year(y)), str(total(year(y)))] for y in (2020, 2021)], [[355, '165318866.37'], [62, '62894761.89']])
    ok('share of 2021, percent', str(round(100 * total(SIX) / total(year(2021)), 1)), '31.8')
    ok('size limit, Cumulus 2020 and 2021', [int(SIZE), int(REVENUE[2020]), int(REVENUE[2021])], [41500000, 816218000, 916467000])
    ok('words of Cumulus and the rule', '$20.0 million' in WORDS['cumulus_loans'] and 'Fifth Third Bank' in WORDS['cumulus_loans'] and '406 owned' in WORDS['cumulus_stations'] and 'common parent' in WORDS['group_limit'])
    for t in ('$19,999,998', '$20,000,000', '$20,107,878', '$41.5 million', '$916.5 million', '$816.2 million', '31.8%', '355', '$165.3 million', '$62.9 million', '1,141'): ok('on the page: ' + t, t in page)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
