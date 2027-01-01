#!/usr/bin/env python3
"""Matured savings bonds nobody has cashed: makes the tables from sources/ and checks the numbers of the page and the cards.
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables and with the numbers in words; exit 1 on any difference"""
import csv, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/sources/{n}', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
MONTHS = tsv('savings_bonds_report_all_series_monthly.tsv'); SERIES = tsv('savings_bonds_report_by_series_2026_11_30.tsv'); OWED = {r['record_date']: float(r['outstanding_million_dollars']) for r in tsv('debt_statement_matured_savings_securities.tsv')}
WORDS = {r['id']: r['words'] for r in tsv('passages.tsv')}
U, M, C, O = 'matured_unredeemed_cnt', 'bonds_matured_cnt', 'matured_redeemed_cnt', 'bonds_out_cnt'
COUNT = {r['record_date']: int(r[U]) for r in MONTHS}; BY = {r['record_date']: r for r in MONTHS}; DAYS = sorted(COUNT); LAST = DAYS[-1]; CLOSED = '2025-09-30'
def share(d): return 100 * COUNT[d] / int(BY[d][O])
def cashed(r): return 100 * int(r[C]) / int(r[M])
def tables():
    ends = [DAYS[0]] + [d for d in DAYS if d[5:7] == '12'] + [LAST]
    t = {'1_matured_uncashed_bonds_every_month.tsv': [['month_end', 'matured_and_uncashed']] + [[d, COUNT[d]] for d in DAYS],
         '2_year_ends.tsv': [['date', 'matured_and_uncashed', 'percent_of_all_bonds_still_out', 'percent_of_matured_bonds_that_were_cashed']] + [[d, COUNT[d], f'{share(d):.1f}', f'{cashed(BY[d]):.1f}'] for d in ends],
         '3_by_series_november_2026.tsv': [['series', 'matured', 'cashed', 'not_cashed', 'percent_cashed']] + [[r['series_desc'], r[M], r[C], r[U], f'{cashed(r):.1f}'] for r in SERIES if int(r[M])],
         '4_dollars_owed.tsv': [['date', 'million_dollars_of_that_day']] + [[d, f'{v:.1f}'] for d, v in sorted(OWED.items())]}
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in t.items()}
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    ok('months in the report', len({d[:7] for d in DAYS}), 94); ok('first and last', (DAYS[0], LAST), ('2019-01-31', '2026-11-30'))
    ok('the only month the report leaves out', [f'{y}-{m:02}' for y in range(2019, 2027) for m in range(1, 13) if f'{y}-{m:02}' <= '2026-11' and f'{y}-{m:02}' not in {d[:7] for d in DAYS}], ['2023-10'])
    ok('uncashed, first, day the tool closed, last', [COUNT[d] for d in (DAYS[0], CLOSED, LAST)], [67348648, 100115211, 103607088]); ok('in millions', [f'{COUNT[d] / 1e6:.1f}' for d in (DAYS[0], CLOSED, LAST)], ['67.3', '100.1', '103.6'])
    ok('months in which it fell', [b for a, b in zip(DAYS, DAYS[1:]) if COUNT[b] < COUNT[a]], ['2024-02-29']); ok('the last month is the highest', max(DAYS, key=COUNT.get), LAST)
    ok('matured = cashed + not cashed, every month', all(int(r[M]) == int(r[C]) + int(r[U]) for r in MONTHS if r['record_date'] >= '2019')); ok('the series add up', sum(int(r[U]) for r in SERIES if r['series_desc'] != 'All Series'), COUNT[LAST])
    ok('uncashed Series EE and E', [int(r[U]) for r in SERIES if r['series_desc'] in ('Series EE', 'Series E')], [19682902, 83291215]); ok('share of bonds still out, first and last', [f'{share(d):.0f}' for d in (DAYS[0], LAST)], ['17', '39']); ok('matured bonds that were cashed', f'{cashed(BY[LAST]):.1f}', '98.3')
    ok('rise in the 14 months before and after the tool closed, in millions', [f'{(COUNT[b] - COUNT[a]) / 1e6:.1f}' for a, b in (('2024-07-31', CLOSED), (CLOSED, LAST))], ['4.0', '3.5'])
    ok('billions owed', [f'{OWED[d] / 1e3:.1f}' for d in ('2023-12-31', CLOSED, LAST)], ['39.2', '36.3', '34.6'])
    ok('the rule on lost bonds, both versions', all(w in WORDS[k] for k in ('lost_bond_ee_hh', 'lost_bond_older') for w in ('No claim filed six years or more after the final maturity', 'unless the claimant supplies the serial number')))
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
