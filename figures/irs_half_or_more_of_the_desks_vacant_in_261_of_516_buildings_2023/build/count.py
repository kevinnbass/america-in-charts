#!/usr/bin/env python3
"""Vacant desks at the IRS: makes the tables from sources/ and checks the numbers of the page and the cards.
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables and with the printed numbers; exit 1 on any difference"""
import csv, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/sources/{n}', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t'))
I = lambda s: int(s.replace(',', ''))
B = {q['workstation_occupancy_rate']: q for q in tsv('report_figure_3_buildings.tsv')}
HALF, MORE, ALL = (I(B[k]['buildings']) for k in ('50 percent or less', 'More than 50 percent', 'Total'))
W = {int(q['fiscal_year']): {k: I(v) for k, v in q.items() if k != 'fiscal_year'} for q in tsv('report_figure_2_workstations.tsv')}
YEARS = sorted(W)
def share(y): return 100 * W[y]['vacant'] / W[y]['total']
def passages(): return ' '.join(q['passage'] for q in tsv('report_passages.tsv'))
def tables():
    t = {'1_buildings_by_vacant_desks_september_2023.tsv': [['desks_vacant', 'buildings', 'share_percent'], ['half or more', HALF, f'{100 * HALF / ALL:.2f}'], ['fewer than half', MORE, f'{100 * MORE / ALL:.2f}'], ['all', ALL, '100.00']],
         '2_desks_2018_2023.tsv': [['fiscal_year', 'vacant', 'occupied', 'total', 'vacant_percent']] + [[y, W[y]['vacant'], W[y]['occupied'], W[y]['total'], f'{share(y):.2f}'] for y in YEARS]}
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in t.items()}
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    ok('buildings', (HALF, MORE, ALL), (261, 255, 516)); ok('the two groups add up', HALF + MORE, ALL); ok('share of buildings', f'{100 * HALF / ALL:.2f}', '50.58')
    ok('every year from 2018 to 2023', YEARS, list(range(2018, 2024)))
    for y in YEARS:
        ok(f'{y}: vacant + occupied = total', W[y]['vacant'] + W[y]['occupied'], W[y]['total']); ok(f'{y}: occupancy as printed', round(100 - share(y)), W[y]['printed_occupancy_percent'])
    ok('vacant share, every year', [f'{share(y):.2f}' for y in YEARS], ['34.95', '34.53', '33.62', '35.01', '36.34', '39.91'])
    ok('desks given up 2018 to 2023', W[2018]['total'] - W[2023]['total'], 12157); ok('vacant desks 2018 less 2023', W[2018]['vacant'] - W[2023]['vacant'], 200)
    ok('occupied desks lost in the year to September 2023', W[2022]['occupied'] - W[2023]['occupied'], 5780)
    ok('desks over a limit of 20 percent', f"{W[2023]['vacant'] - 0.2 * W[2023]['total']:.0f}", '16244')
    ok('planned cut in percent of space', f'{100 * 0.421 / 22.3:.1f}', '1.9'); ok('space given up in percent', f'{100 * (24.3 - 22.3) / 24.3:.1f}', '8.2')
    p = passages(); ok('numbers stand in the passages', [n for n in ('$600 million', '516 office buildings', '20 percent of total', '14,169', '8,424', '421,000', '16,405', '31,273', '80 hours') if n not in p], [])
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
