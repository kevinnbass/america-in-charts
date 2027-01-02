#!/usr/bin/env python3
"""Contracts reserved for companies owned by women (Python 3 alone).
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables, the page and the numbers of the cards; exit 1 on any difference"""
import collections, csv, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def rows(n):
    with open(f'{ROOT}/sources/{n}', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
YEARS = list(range(2011, 2027)); KINDS = ('WOSB', 'WOSBSS', 'EDWOSB', 'EDWOSBSS')
U = {int(r['fiscal_year']): {k: float(v) for k, v in r.items() if k != 'fiscal_year'} for r in rows('usaspending_by_year.tsv')}
CPI = {int(r['year']): float(r['index_1983_is_100']) for r in rows('consumer_price_index.tsv')}
FIRMS = {r['row']: int(r['companies_with_employees']) for r in rows('census_companies_by_sex_2024.tsv')}
VOTE = collections.Counter((r['party'], r['vote']) for r in rows('house_roll_call_603.tsv'))
AGENCY = collections.Counter()
for r in rows('usaspending_by_agency.tsv'): AGENCY[int(r['fiscal_year'])] += float(r['dollars'])
def paid(y): return sum(U[y][k] for k in KINDS)
def sole(y): return U[y]['WOSBSS'] + U[y]['EDWOSBSS']
def real(y, f=paid): return f(y) * CPI[2026] / CPI[y]
def total(f=paid): return sum(real(y, f) for y in YEARS)
def table():
    h = ['fiscal_year', 'reserved_dollars', 'of_these_without_bidding', 'price_index', 'reserved_in_2026_dollars', 'of_these_without_bidding_in_2026_dollars', 'percent_of_all_contract_dollars']
    return [h] + [[y, f'{paid(y):.0f}', f'{sole(y):.0f}', CPI[y], f'{real(y):.0f}', f'{real(y, sole):.0f}', f'{100 * paid(y) / U[y]["all_contracts"]:.3f}'] for y in YEARS]
def tables():
    T = {'1_reserved_contracts_by_year.tsv': table(), '2_companies_by_sex_of_owner_2024.tsv': [['owners', 'companies_with_employees']] + [[k, v] for k, v in FIRMS.items()],
         '3_house_vote_december_15_2000.tsv': [['party', 'yea', 'nay', 'not_voting']] + [[p, VOTE[p, 'Yea'], VOTE[p, 'Nay'], VOTE[p, 'Not Voting']] for p in 'DRI']}
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in T.items()}
def page_rows(): return [f'| {y} | ${paid(y) / 1e6:,.1f} million | ${real(y) / 1e6:,.1f} million | ${real(y, sole) / 1e6:,.1f} million | {100 * paid(y) / U[y]["all_contracts"]:.2f}% |' for y in YEARS]
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    with open(f'{ROOT}/README.md', encoding='utf-8') as f: page = f.read()
    ok('rows of the table on the page', [l for l in page.splitlines() if l.startswith('| 20')] == page_rows())
    ok('nothing reserved before fiscal 2011', [paid(y) for y in (2008, 2009, 2010)], [0, 0, 0])
    ok('the four kinds agree with the sum over the agencies, each year', all(abs(paid(y) - AGENCY[y]) < 1 for y in YEARS))
    ok('sum, billions', round(sum(map(paid, YEARS)) / 1e9, 2), 10.96); ok('sum in 2026 dollars, billions', round(total() / 1e9, 1), 12.9)
    ok('without bidding in 2026 dollars, billions', round(total(sole) / 1e9, 2), 1.25)
    ok('most in one year in 2026 dollars', max(YEARS, key=real), 2024); ok('that year, billions', round(real(2024) / 1e9, 2), 1.42); ok('2026, billions', round(real(2026) / 1e9, 2), 1.26)
    ok('companies half and half', FIRMS['Equally male-owned and female-owned'], 660805); ok('the groups make the total', sum(v for k, v in FIRMS.items() if k != 'Total'), FIRMS['Total'])
    ok('House vote, yea and nay', [sum(v for (p, w), v in VOTE.items() if w == x) for x in ('Yea', 'Nay')], [292, 60]); ok('House yea, Democrats and Republicans', [VOTE['D', 'Yea'], VOTE['R', 'Yea']], [157, 133])
    ok('2026, marked woman-owned, percent of all', round(100 * U[2026]['all_contracts_of_companies_marked_woman_owned'] / U[2026]['all_contracts'], 1), 4.3)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
    if '--rows' in sys.argv: print('\n'.join(page_rows()))
