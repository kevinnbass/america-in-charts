#!/usr/bin/env python3
"""Detroit's cheapest homes and the limit of 50 percent: makes the tables from sources/ and checks the numbers of the page and the cards.
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables and with the numbers in words; exit 1 on any difference"""
import csv, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/sources/{n}', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t'))
FIFTHS = ['fifth_1_cheapest', 'fifth_2', 'fifth_3', 'fifth_4', 'fifth_5_most_expensive']
D = {(int(q['year']), q['what']): [float(q[k]) for k in FIFTHS] for q in tsv('cheapest_to_dearest_fifth_2009_2015.tsv')}
ALL = {int(q['year']): (int(q['sales_used_draft_2016']), float(q['percent_over_limit_draft_2016']), int(q['percent_over_limit_printed'])) for q in tsv('all_homes_by_year.tsv')}
F = {q['price_group']: (float(q['percent_foreclosed_if_assessed_at_the_limit']), float(q['percent_foreclosed'])) for q in tsv('foreclosure_rate_by_price_2009_2013.tsv')}
YEARS = list(range(2009, 2016)); LIMIT = 50
HOUSE = {'paid': 20000, 'taxed_as_if_worth': 46000, 'county_auction': 500}
def pct(y, what='mean_ratio', i=0): return round(100 * D[y, what][i])
def tables():
    a = [['year', 'legal_limit_percent', 'cheapest_fifth_average_percent', 'times_the_limit', 'cheapest_fifth_median_percent', 'cheapest_fifth_share_over_limit_percent', 'average_sale_price_dollars', 'most_expensive_fifth_average_percent']]
    a += [[y, LIMIT, pct(y), f'{pct(y) / LIMIT:.1f}', pct(y, 'median_ratio'), f"{D[y, 'percent_over_limit'][0]:.1f}", f"{D[y, 'mean_sale_price'][0]:.0f}", pct(y, i=4)] for y in YEARS]
    b = [['year', 'share_of_homes_sold_over_the_limit_percent_as_printed', 'the_same_in_the_2016_draft', 'sales_used_in_the_2016_draft']] + [[y, ALL[y][2], ALL[y][1], ALL[y][0]] for y in YEARS]
    c = [['what', 'dollars']] + [[k, v] for k, v in HOUSE.items()]
    d = [['price_group', 'percent_foreclosed', 'percent_foreclosed_if_assessed_at_the_limit', 'share_of_foreclosures_from_the_assessments_percent']] + [[g, F[g][1], F[g][0], f'{100 * (F[g][1] - F[g][0]) / F[g][1]:.1f}'] for g in ('1', 'all')]
    t = {'1_cheapest_fifth_against_the_limit.tsv': a, '2_homes_over_the_limit_by_year.tsv': b, '3_one_house.tsv': c, '4_the_estimate.tsv': d}
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in t.items()}
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    ok('average of the cheapest fifth, 2009 to 2015', [pct(y) for y in YEARS], [902, 1024, 58, 91, 270, 319, 242])
    ok('median of the cheapest fifth', [pct(y, 'median_ratio') for y in YEARS], [575, 742, 61, 81, 282, 277, 210])
    ok('the cheapest fifth is over the limit in every year', all(pct(y) > LIMIT and pct(y, 'median_ratio') > LIMIT for y in YEARS))
    ok('2009 in times the limit, two versions of the paper (9.02 and 8.87)', [f'{9.02 / .5:.1f}', f'{8.87 / .5:.1f}'], ['18.0', '17.7'])
    ok('most expensive fifth in 2009 under the limit, two versions (0.38 and 0.40)', max(0.38, 0.40) < .5)
    ok('fall of the averages from 2014 to 2015, lowest and highest, as the paper prints them (24 and 43)', [round(100 * (1 - D[2015, 'mean_ratio'][i] / D[2014, 'mean_ratio'][i])) for i in (0, 2)], [24, 43])
    ok('sales used in all', sum(v[0] for v in ALL.values()), 6211)
    ok('homes over the limit, lowest and highest year as printed', (min(v[2] for v in ALL.values()), max(v[2] for v in ALL.values())), (53, 84))
    ok('mean of the five groups gives the share of all homes, within 2 points', all(abs(sum(D[y, 'percent_over_limit']) / 5 - ALL[y][1]) < 2 for y in YEARS))
    ok('value against price of the house', HOUSE['taxed_as_if_worth'] / HOUSE['paid'], 2.3)
    ok('properties foreclosed of all properties, percent', round(100 * 100000 / 385000), 26)
    ok('share of foreclosures from the assessments: cheapest group, all', [round(100 * (F[g][1] - F[g][0]) / F[g][1]) for g in ('1', 'all')], [26, 9])
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
