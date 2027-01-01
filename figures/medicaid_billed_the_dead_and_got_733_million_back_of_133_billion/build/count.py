#!/usr/bin/env python3
"""Medicaid's collections from the estates of dead patients: makes the tables from sources/ (Python 3 alone).
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables, the page and the numbers of the cards; exit 1 on any difference"""
import csv, hashlib, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
YEARS = list(range(2015, 2020))
def rows():
    """{state: (care, recovered)}, each {year: thousands of dollars}"""
    with open(f'{ROOT}/sources/macpac_table_3e_1.tsv', encoding='utf-8') as f:
        return {r['state']: ({y: int(r[f'care_spending_fy{y}']) for y in YEARS}, {y: int(r[f'estate_recoveries_fy{y}']) for y in YEARS}) for r in csv.DictReader(f, delimiter='\t')}
R = rows(); T = R['Total']; STATES = [s for s in R if s != 'Total']
def share(s, y): return 100 * R[s][1][y] / R[s][0][y]
def papers():
    with open(f'{ROOT}/sources/passages.tsv', encoding='utf-8') as f: return f.read()
def tables():
    a = [['fiscal_year', 'long_term_care_spending_thousands', 'recovered_from_estates_thousands', 'recovered_percent', 'states_added_up_care', 'states_added_up_recovered']]
    a += [[y, T[0][y], T[1][y], f'{share("Total", y):.3f}', sum(R[s][0][y] for s in STATES), sum(R[s][1][y] for s in STATES)] for y in YEARS]
    b = [['state', 'long_term_care_spending_fy2019_thousands', 'recovered_fy2019_thousands', 'recovered_percent']] + [[s, R[s][0][2019], R[s][1][2019], f'{share(s, 2019):.3f}'] for s in STATES]
    return {'1_all_states_2015_2019.tsv': '\n'.join('\t'.join(map(str, r)) for r in a) + '\n', '2_by_state_2019.tsv': '\n'.join('\t'.join(map(str, r)) for r in b) + '\n', '3_what_the_papers_say.tsv': papers()}
def page_rows(): return [f'| {y} | ${T[0][y] / 1e6:.1f} billion | ${T[1][y] / 1e3:.1f} million | {share("Total", y):.2f}% |' for y in YEARS]
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    with open(f'{ROOT}/sources.tsv', encoding='utf-8') as f: pins = {r['file_here']: r['sha256_of_the_file_here'] for r in csv.DictReader(f, delimiter='\t') if r['file_here'] != 'passages.tsv only'}
    for n, h in pins.items():
        with open(f'{ROOT}/sources/{n}', 'rb') as f: ok('source ' + n, hashlib.sha256(f.read()).hexdigest() == h)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    with open(f'{ROOT}/README.md', encoding='utf-8') as f: page = f.read().splitlines()
    ok('rows of the yearly table on the page', [l for l in page if l.startswith(tuple(f'| {y} | $' for y in YEARS))] == page_rows())
    ok('50 states and the District of Columbia', len(STATES), 51)
    ok('states add up to the printed totals, within 5 thousand dollars', all(abs(sum(R[s][i][y] for s in STATES) - T[i][y]) <= 5 for y in YEARS for i in (0, 1)))
    ok('fiscal 2019, thousands of dollars', (T[0][2019], T[1][2019]), (133124413, 733440))
    ok('share of 2019, percent', round(share('Total', 2019), 3), 0.551)
    ok('left for the taxpayer in 2019, percent', round(100 - share('Total', 2019), 2), 99.45)
    ok('lowest and highest share, percent', [round(f(share('Total', y) for y in YEARS), 2) for f in (min, max)], [0.53, 0.62])
    ok('West Virginia 2019', (*[R['West Virginia'][i][2019] for i in (0, 1)], round(share('West Virginia', 2019), 3)), (1362255, 210, 0.015))
    ok('states with nothing in 2019', [s for s in STATES if R[s][1][2019] == 0], ['Delaware', 'Vermont'])
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
