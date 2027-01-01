#!/usr/bin/env python3
"""Homes without a mortgage and their property tax, 2025: makes the tables from the official rows in sources/ (Python 3 alone).
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables, the page and the numbers of the cards; exit 1 on any difference"""
import csv, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def rows(t):
    """{place: ([estimates, counted from 1], [margins of error, counted from 1])}"""
    with open(f'{ROOT}/sources/acs_2025_{t}_rows.tsv', encoding='utf-8') as f: r = list(csv.reader(f, delimiter='\t'))
    assert r[0][2::2] == [f'{t.upper()}_E{i:03}' for i in range(1, len(r[0]) // 2)] and r[0][3::2] == [f'{t.upper()}_M{i:03}' for i in range(1, len(r[0]) // 2)], t
    return {x[0]: ([0] + [int(v) for v in x[2::2]], [0] + [int(v) for v in x[3::2]]) for x in r[2:]}
TAX, COST, AGE, MONTH, LOW = (rows(t) for t in ('b25102', 'b25140', 'b25027', 'b25088', 'b25101'))
US = 'United States'; PLACES = [p for p in TAX if p != US]
SIZES = (('No property tax', 15, 8), ('Less than $800', 10, 3), ('$800 to $1,499', 11, 4), ('$1,500 to $1,999', 12, 5), ('$2,000 to $2,999', 13, 6), ('$3,000 or more', 14, 7))
def pct(a, b): return 100 * a / b
def share(p): e, _ = TAX[p]; return pct(e[14], e[9])
def error(p):
    """margin of error of the share, 90 percent, by the Census Bureau's formula for a proportion"""
    e, m = TAX[p]; s = e[14] / e[9]; d = m[14] ** 2 - s * s * m[9] ** 2; return 100 * (d if d > 0 else m[14] ** 2 + s * s * m[9] ** 2) ** .5 / e[9]
def order(): return sorted(PLACES, key=lambda p: (-share(p), p))
t, c, a, m, l = TAX[US][0], COST[US][0], AGE[US][0], MONTH[US][0], LOW[US][0]
OLD = a[16] + a[17]
def facts():
    return [['Homes without a mortgage', f'{t[9]:,}', '', 'B25102 column 9'],
            ['With a property tax bill of $3,000 or more', f'{t[14]:,}', f'{pct(t[14], t[9]):.1f}%', 'B25102 column 14'],
            ['With no property tax', f'{t[15]:,}', f'{pct(t[15], t[9]):.1f}%', 'B25102 column 15'],
            ['Owner 65 or older', f'{OLD:,}', f'{pct(OLD, a[10]):.1f}%', 'B25027 columns 16 and 17'],
            ['Housing costs over half of the income', f'{c[8]:,}', f'{pct(c[8], c[6]):.1f}%', 'B25140 column 8'],
            ['Housing costs at most 30 percent of the income', f'{c[6] - c[7] - c[9]:,}', f'{pct(c[6] - c[7] - c[9], c[6]):.1f}%', 'B25140 columns 6, 7 and 9'],
            ['No income, a net loss: share not calculated', f'{c[9]:,}', f'{pct(c[9], c[6]):.1f}%', 'B25140 column 9']]
def tables():
    T = {'1_property_tax_by_size_of_the_bill_2025.tsv': [['property_tax_in_the_year', 'homes_without_a_mortgage', 'percent', 'homes_with_a_mortgage', 'percent']] + [[n, t[i], f'{pct(t[i], t[9]):.2f}', t[j], f'{pct(t[j], t[2]):.2f}'] for n, i, j in SIZES],
         '2_every_state_tax_of_3000_dollars_or_more_2025.tsv': [['place', 'homes_without_a_mortgage', 'with_3000_dollars_or_more', 'percent', 'margin_of_error_points', 'no_property_tax']] + [[p, TAX[p][0][9], TAX[p][0][14], f'{share(p):.2f}', f'{error(p):.2f}', TAX[p][0][15]] for p in [US] + order()],
         '3_homes_without_a_mortgage_2025.tsv': [['what', 'homes', 'percent', 'where']] + [[x[0], x[1].replace(',', ''), x[2].rstrip('%'), x[3]] for x in facts()],
         '4_median_monthly_housing_cost_2025.tsv': [['homes', 'dollars_a_month', 'margin_of_error']] + [['without a mortgage', m[3], MONTH[US][1][3]], ['with a mortgage', m[2], MONTH[US][1][2]]]}
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in T.items()}
def page_rows():
    o = [f'| {x[0]} | {x[1]} | {x[2]} | {x[3]} |' for x in facts()]
    o += [f'| {n} | {t[i]:,} | {pct(t[i], t[9]):.1f}% |' for n, i, _ in SIZES]
    return o + [f'| {p} | {share(p):.1f}% | {error(p):.1f} | {TAX[p][0][14]:,} | {TAX[p][0][9]:,} |' for p in order()]
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    with open(f'{ROOT}/README.md', encoding='utf-8') as f: page = f.read().splitlines()
    want = page_rows(); ok('rows of the three tables on the page', [x for x in page if x in set(want)] == want and sum(x.startswith('| ') for x in page) == len(want) + 3)
    ok('places', len(PLACES), 51)
    ok('sizes of the bill add up, every place', all(sum(e[10:]) == e[9] and sum(e[3:9]) == e[2] and e[2] + e[9] == e[1] for e, _ in TAX.values()))
    ok('the places add up to the country', [sum(TAX[p][0][i] for p in PLACES) for i in (9, 14)], [t[9], t[14]])
    ok('the tables have the same homes without a mortgage', t[9] == c[6] == a[10] == l[24] == 35883325)
    ok('tax of $3,000 or more', t[14], 15502609); ok('housing costs over half of the income', c[8], 2672340)
    ok('owner 65 or older', [OLD, round(pct(OLD, a[10]))], [20007278, 56])
    ok('median monthly cost without and with', [m[3], m[2]], [703, 2163])
    ok('New Jersey, Connecticut, West Virginia', [round(share(p)) for p in ('New Jersey', 'Connecticut', 'West Virginia')], [88, 88, 3])
    ok('the highest two and the lowest', [set(order()[:2]), order()[-1]], [{'New Jersey', 'Connecticut'}, 'West Virginia'])
    ok('under $20,000 and $75,000 or more, costs at least 30 percent', [round(pct(l[28], l[25])), round(pct(l[44], l[41]))], [80, 1])
    with open(f'{ROOT}/sources/words_and_school_money.tsv', encoding='utf-8') as f: s = [r['as_printed'] for r in csv.DictReader(f, delimiter='\t') if r['source'] == 'nces_table_235_10']
    v = [int(x.replace(',', '')) for x in s[0].split(' | ')]; ok('property tax, percent of local and of all school money', [round(pct(v[4], v[3])), round(pct(v[4], v[0]), 1)], [79, float(s[1])])
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
