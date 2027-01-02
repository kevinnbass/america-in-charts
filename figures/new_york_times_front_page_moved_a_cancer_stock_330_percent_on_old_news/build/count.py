#!/usr/bin/env python3
"""EntreMed's stock, the discovery and the front page: makes the tables from sources/printed_numbers.tsv (Python 3 alone).
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables and the page; exit 1 on any difference"""
import csv, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
with open(f'{ROOT}/sources/printed_numbers.tsv', encoding='utf-8') as f: R = {r['key']: r for r in csv.DictReader(f, delimiter='\t')}
N = {k: float(r['value']) for k, r in R.items()}
def up(a, b): return 100 * (N[b] / N[a] - 1)
PRICES = [('November 26, 1997', 'nov26', 'the day before the report in Nature'), ('November 28, 1997', 'nov28', 'the first trading day after it'), ('May 1, 1998', 'may1', 'the Friday before the front page'),
          ('May 4, 1998', 'may4', 'the Monday after the front page'), ('May 8, 1998', 'may8', 'the end of that week'), ('November 11, 1998', 'nov11', 'the day before the report on failed repeats'), ('November 12, 1998', 'nov12', 'the day of that report')]
DAY = [('EntreMed', 'up_front_page'), ('Seven other biotech stocks, those up more than 25%', 'seven'), ('The 134 other stocks in the biotech index, average', 'index'), ('Bristol-Myers Squibb', 'bmy'), ('The whole Nasdaq', 'nasdaq')]
def made():
    return [('discovery, dollars a share', f"{N['nov28'] - N['nov26']:.2f}"), ('front page, dollars a share', f"{N['may4'] - N['may1']:.2f}"), ('front page against discovery, times', f"{(N['may4'] - N['may1']) / (N['nov28'] - N['nov26']):.1f}"),
            ('discovery, percent', f"{up('nov26', 'nov28'):.1f}"), ('front page, percent', f"{up('may1', 'may4'):.1f}"), ('bought at the Monday opening, by Friday, percent', f"{up('may4_open', 'may8'):.1f}"),
            ('fall on November 12, 1998, percent', f"{up('nov11', 'nov12'):.1f}"), ('November 12, 1998 against May 1, 1998, times', f"{N['nov12'] / N['may1']:.2f}"), ('$1.80 of 2004 in dollars of 1998', f"{N['oct2004'] * N['cpi1998'] / N['cpi2004']:.2f}")]
def tables():
    T = {'1_closing_prices.tsv': [['day', 'closing_price_dollars', 'what']] + [[d, R[k]['value'], w] for d, k, w in PRICES],
         '2_monday_may_4_1998.tsv': [['who', 'rise_percent']] + [[w, R[k]['value']] for w, k in DAY], '3_worked_out_here.tsv': [['what', 'value']] + [list(x) for x in made()]}
    return {k: '\n'.join('\t'.join(r) for r in v) + '\n' for k, v in T.items()}
def page_rows(): return [f"| {d} | ${N[k]:.2f} | {w} |" for d, k, w in PRICES] + [f"| {w} | {R[k]['value']}% |" for w, k in DAY] + [f'| {a} | {b} |' for a, b in made()]
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    with open(f'{ROOT}/README.md', encoding='utf-8') as f: page = f.read().splitlines()
    for r in page_rows(): ok('row on the page: ' + r, page.count(r), 1)
    ok('the prices give the printed rise of the discovery', round(up('nov26', 'nov28'), 1), N['up_discovery']); ok('the prices give the printed rise of the front page, within a point', abs(up('may1', 'may4') - N['up_front_page']) < 1)
    ok('the prices give the printed fall, rounded', round(-up('nov11', 'nov12')), int(N['down_failed']))
    ok('worked out here', [b for _, b in made()], ['3.38', '39.75', '11.8', '28.4', '329.5', '-60.9', '-23.8', '2.06', '1.55'])
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
