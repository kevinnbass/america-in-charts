#!/usr/bin/env python3
"""Empty hotel beds (2021) and an empty building (2022): takes every number out of the inspectors' pages in sources/.
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables and the printed numbers; exit 1 on any difference
Needs Python 3 and nothing else."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def page(rep, n):
    with open(f'{ROOT}/sources/{rep}_page_{n:02d}.txt', encoding='utf-8') as f: return re.sub(r'\s+', ' ', f.read())
def get(rep, n, pat):
    """the numbers that a sentence of a page holds; stops when the sentence isn't there word for word"""
    m = re.search(pat, page(rep, n))
    if not m: raise SystemExit(f'NOT ON PAGE {n} OF {rep}: {pat}')
    return [float(x.replace(',', '')) for x in m.groups()]
H, B = 'OIG-22-37', 'OIG-23-45'
CONTRACT, = get(H, 2, r'an \$([\d.]+) million sole source contract')
BEDS, = get(H, 6, r'pay for up to ([\d,]+) beds regardless of how many beds were used')
LOW, HIGH = get(H, 6, r'average of (\d+) percent at one hotel in El Paso to an average of (\d+) percent at one hotel in Phoenix')
UNUSED, = get(H, 6, r'ICE spent \$([\d.]+) ?million')
CENTERS = {n: tuple(int(x) for x in get(H, 7, n + r' held an average of ([\d,]+) family members and had a capacity of holding ([\d,]+)')) for n in ('Dilley', 'Karnes', 'Berks')}
LIMIT, = get(H, 7, r'reduce usage to (\d+) percent of capacity')
DONNA, MONTHS = get(B, 8, r'CBP paid \$([\d.]+) million to maintain the facility during the (\d) months')
CUSTODY = [int(x) for x in re.search(r'(\d{4}) (\d{4}) 3000 2500 (\d{4}) (\d{4}) (\d{4}) 2000 .*? (\d{4}) in custody 1500 .*? (\d{3}) 500', page(B, 9)).groups()]
CUSTODY = dict(zip(('2022-07', '2022-09', '2022-10', '2022-11', '2022-12', '2022-08', '2023-01'), CUSTODY))
held, room = (sum(CENTERS[n][i] for n in ('Dilley', 'Karnes')) for i in (0, 1))
TEXAS = 100 * held / room
def tables():
    T = {'1_hotels_2021.tsv': [['what', 'number', 'unit', 'page'], ['Contract with Endeavors', f'{CONTRACT:g}', 'million dollars', 2], ['Beds ICE had to pay for, at most', f'{BEDS:.0f}', 'beds', 6], ['Emptiest hotel, in El Paso, beds used on average', f'{LOW:.0f}', 'percent', 6], ['Fullest hotel, in Phoenix, beds used on average', f'{HIGH:.0f}', 'percent', 6], ['Spent on unused beds at six hotels, April to June 2021', f'{UNUSED:g}', 'million dollars', 6]],
         '2_family_centers_2021.tsv': [['center', 'held_on_average', 'capacity', 'percent_of_capacity', 'page']] + [[n, a, c, f'{int(1000 * a / c + .5) / 10:.1f}', 7] for n, (a, c) in CENTERS.items()] + [['Dilley and Karnes together', held, room, f'{TEXAS:.1f}', '7, added up here']],
         '3_donna_2022.tsv': [['what', 'number', 'unit', 'page'], ['Paid to keep the empty building', f'{DONNA:g}', 'million dollars', 8], ['Time on hold', f'{MONTHS:.0f}', 'months', 8], ['Both cases together', f'{UNUSED + DONNA:.2f}', 'million dollars', 'added up here']],
         '4_people_in_custody_rio_grande_valley.tsv': [['month', 'average_daily_number', 'page']] + [[m, v, 9] for m, v in sorted(CUSTODY.items())]}
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in T.items()}
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    ok('contract, million dollars', CONTRACT, 86.9); ok('beds to pay for', BEDS, 1239.0); ok('emptiest and fullest hotel, percent', (LOW, HIGH), (21.0, 45.0))
    ok('unused beds, million dollars', UNUSED, 16.98); ok('family centers', CENTERS, {'Dilley': (540, 2400), 'Karnes': (150, 830), 'Berks': (6, 96)})
    ok('two Texas centers', (held, room, f'{TEXAS:.1f}'), (690, 3230, '21.4')); ok('limit in the Covid guidance, percent', LIMIT, 75.0)
    ok('empty building, million dollars and months', (DONNA, MONTHS), (4.2, 3.0)); ok('both together', f'{UNUSED + DONNA:.2f}', '21.18')
    ok('people in custody, July 2022 to January 2023', [v for _, v in sorted(CUSTODY.items())], [2914, 1896, 2846, 2031, 1980, 1906, 883])
    W = [(H, 2, 'Endeavors is a non-profit faith-based organization'), (H, 5, 'Endeavors provided a proposal without such a request from ICE'), (H, 6, 'neither that contractor nor any other contractor was given the opportunity to submit a proposal'),
         (H, 6, 'no experience providing the services covered by the sole source contract, including hotel beds'), (H, 6, 'only had experience providing staffing for other migrant services'), (H, 6, 'none of the facilities used more than half of the number of beds ICE paid for'), (H, 12, 'used a valid exception to competition given the urgency of the migrant crisis'),
         (B, 8, 'recommended the Donna temporary facility be closed due to the unsustainably high cost and a drastic reduction in encounters'), (B, 8, 'keep the empty temporary facility on site'), (B, 8, 'CBP reopened the facility at the end of December 2022'), (B, 10, 'CBP concurred with both recommendations')]
    for r, n, w in W: ok(f'{r} page {n}: "{w[:60]}..."', w in page(r, n).replace('  ', ' '))
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
