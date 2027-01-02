#!/usr/bin/env python3
"""Lotto Texas, April 2023: makes the tables from the state's rows in sources/ (Python 3 alone).
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables, the page and the numbers of the cards; exit 1 on any difference"""
import csv, math, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/sources/{n}', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
FOUR = {'192446': 'Hooked on MT, Colleyville', '173466': 'Luck Zone, Round Rock', '187369': 'Lottery.com, Spicewood', '182571': 'ALTX Management, Waco'}
SHOPS = {r['retailer_number']: int(r['net_sales_dollars']) for r in tsv('lotto_texas_april_2023_by_shop.tsv')}
MONTH = {r['month']: (int(r['net_sales_dollars']), int(r['shops'])) for r in tsv('lotto_texas_by_month.tsv')}
GAMES, ALL, CLAIMS = tsv('four_shops_by_month_and_game.tsv'), tsv('all_games_by_month.tsv'), tsv('claims_drawing_april_22_2023.tsv')
YEAR = [f'2023-{m:02d}' for m in range(1, 13)]
def four(month, lotto=True, shop=None): return sum(float(r['net_sales_dollars']) for r in GAMES if r['month'] == month and (not lotto or r['game'].startswith('Lotto Texas')) and shop in (None, r['retailer_number']))
def every(month): return sum(float(r['net_sales_dollars']) for r in ALL if r['month'] == month)
def prizes(right, company=None): return sum(int(r['prizes']) for r in CLAIMS if r['numbers_right'] == right and (company is None or company == r['claimed_by'].startswith('the company')))
def tables():
    T = {'1_lotto_texas_sales_by_month_2023.tsv': [['month', 'all_shops_dollars', 'shops_with_sales', 'four_shops_dollars', 'other_shops_dollars', 'four_shops_percent']] + [[m, MONTH[m][0], MONTH[m][1], f'{four(m):.0f}', f'{MONTH[m][0] - four(m):.0f}', f'{100 * four(m) / MONTH[m][0]:.1f}'] for m in YEAR],
         '2_the_four_shops_march_to_may_2023.tsv': [['shop', 'march_dollars', 'april_dollars', 'may_dollars']] + [[n] + [f'{four(m, shop=s):.0f}' for m in YEAR[2:5]] for s, n in FOUR.items()],
         '3_prizes_paid_drawing_of_april_22_2023.tsv': [['numbers_right', 'prizes_paid', 'to_the_company_that_claimed_the_jackpot']] + [[k, prizes(k), prizes(k, True)] for k in ('6/6', '5/6', '4/6', '3/6')]}
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in T.items()}
def rows():
    d = lambda v: f'${v:,.0f}'
    return [f'| {m} | {d(MONTH[m][0])} | {MONTH[m][1]:,} | {d(four(m))} | {100 * four(m) / MONTH[m][0]:.1f}% |' for m in YEAR] + [f'| {n} | ' + ' | '.join(d(four(m, shop=s)) for m in YEAR[2:5]) + ' |' for s, n in FOUR.items()]
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    with open(f'{ROOT}/README.md', encoding='utf-8') as f: page = f.read().splitlines()
    ok('rows of the two tables on the page', [l for l in page if l.startswith(('| 2023', '| Hook', '| Luck', '| Lott', '| ALTX'))] == rows())
    ok('shops with sales in April 2023', len(SHOPS), 19102); ok('shop rows add up to the month', sum(SHOPS.values()), MONTH['2023-04'][0]); ok('all shops, dollars', sum(SHOPS.values()), 54992125)
    ok('four shops, dollars', sum(SHOPS[s] for s in FOUR), 32003120); ok('the same from the other extract', four('2023-04'), 32003120.0)
    ok('four shops, percent in March, April, May', [f'{100 * four(m) / MONTH[m][0]:.1f}' for m in YEAR[2:5]], ['4.1', '58.2', '0.2'])
    ok('other shops, March and April', [MONTH[m][0] - four(m) for m in YEAR[2:4]], [25236130.0, 22989005.0])
    ok('fly-fishing shop, March, April, May', [four(m, shop='192446') for m in YEAR[2:5]], [483656.0, 14750793.0, 104.0]); ok('the same, all games', [four(m, False, '192446') for m in YEAR[3:5]], [14759618.0, 8944.0])
    ok('all games, April: four shops, all shops, percent', [four('2023-04', False), every('2023-04'), f"{100 * four('2023-04', False) / every('2023-04'):.1f}"], [33426152.5, 740664238.5, '4.5'])
    top = sorted(SHOPS, key=SHOPS.get, reverse=True); ok('places of the four shops by sales', sorted(top.index(s) + 1 for s in FOUR), [1, 2, 3, 5]); ok('the four biggest shops, percent', f'{100 * sum(SHOPS[s] for s in top[:4]) / sum(SHOPS.values()):.1f}', '59.2')
    ok('prizes for five right, to the company', [prizes('5/6'), prizes('5/6', True)], [309, 289]); ok('all of them from the four shops', {r['retailer_number'] for r in CLAIMS if r['retailer_number']} == set(FOUR)); ok('tickets with five right in a full set', 6 * 48, 288)
    ok('combinations', math.comb(54, 6), 25827165); ok('the jackpot, cash', [r['dollars'] for r in CLAIMS if r['numbers_right'] == '6/6'], ['57804374.37'])
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
