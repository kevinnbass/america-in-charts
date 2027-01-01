#!/usr/bin/env python3
"""Small new houses built for sale: takes every number out of the Census Bureau's own workbook in sources/ (Python 3, nothing else).
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables, the table in README.md and the numbers in the text; exit 1 on any difference"""
import hashlib, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, ROOT + '/build')
from read_xls import book
FILE, SHA = ROOT + '/sources/census_square_feet_new_single_family_houses.xls', '81c9156cde3dcfc43e5cc97c827fd83c1f076d5fc621feb6f50ba955c44e5735'
B = book(FILE); YEARS = range(1999, 2026); REGIONS = ('United States', 'Northeast', 'Midwest', 'South', 'West')
def whole(x): assert x == int(x), x; return int(x)
def sizes(sheet):
    """{(region, year): (all houses, under 1,400, 4,000 or more, percent under 1,400, percent 4,000 or more)}, houses in thousands"""
    c = B[sheet]; assert [c[5, 3].strip(), c[6, 3], c[5, 10].strip(), c[6, 10], c[5, 8], c[6, 8]] == ['Under', 1400, 'Under', 1400, 4000, 'or more'], 'columns moved'
    out, region = {}, None
    for r in range(7, 162):
        if c.get((r, 2)) in REGIONS: region = c[r, 2]
        y = c.get((r, 1))
        if isinstance(y, float):
            assert (region, int(y)) not in out; n = [c[r, k] for k in (2, 3, 8, 10, 15)]
            out[region, int(y)] = tuple(whole(x) if isinstance(x, float) else x for x in n)
    return out
SALE, ALL, OWNER = sizes('SFForSaleSqFt'), sizes('SFTotalSqFt'), sizes('SFOwnerSqFt')
def medians(): return {int(y): whole(B['SFForSaleMedAvgSqFt'][r, 2]) for (r, k), y in B['SFForSaleMedAvgSqFt'].items() if k == 1 and isinstance(y, float)}
US = 'United States'; SHARE = {y: SALE[US, y][3] for y in YEARS}; SMALL = {y: SALE[US, y][1] for y in YEARS}
def tables():
    m = medians()
    T = {'1_built_for_sale_every_year.tsv': [['year', 'percent_under_1400_sq_ft', 'houses_under_1400_sq_ft_thousands', 'all_houses_built_for_sale_thousands', 'houses_4000_sq_ft_or_more_thousands', 'median_sq_ft']] + [[y, SHARE[y], SMALL[y], SALE[US, y][0], SALE[US, y][2], m[y]] for y in YEARS],
         '2_all_new_single_family_houses_every_year.tsv': [['year', 'all_percent_under_1400_sq_ft', 'all_houses_under_1400_sq_ft_thousands', 'all_houses_thousands', 'owner_built_percent_under_1400_sq_ft']] + [[y, ALL[US, y][3], ALL[US, y][1], ALL[US, y][0], OWNER[US, y][3]] for y in YEARS],
         '3_built_for_sale_by_region_percent_under_1400_sq_ft.tsv': [['year'] + [r.lower() for r in REGIONS[1:]]] + [[y] + [SALE[r, y][3] for r in REGIONS[1:]] for y in YEARS]}
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in T.items()}
def readme_rows(): return [f'| {y} | {SHARE[y]}% | {SMALL[y]},000 | {SALE[US, y][0]:,},000 | {ALL[US, y][3]}% |' for y in YEARS]
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    with open(FILE, 'rb') as f: ok('the official file is unchanged', hashlib.sha256(f.read()).hexdigest() == SHA)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    with open(ROOT + '/README.md', encoding='utf-8') as f: ok('table in README.md', re.findall(r'^\| \d{4} \|.*$', f.read(), re.M) == readme_rows())
    ok('1999 and 2025, percent', [SHARE[1999], SHARE[2025]], [14, 5]); ok('1999 and 2025, thousands of thousands', [SMALL[1999], SALE[US, 1999][0], SMALL[2025], SALE[US, 2025][0]], [124, 885, 33, 721])
    ok('every percent fits its two counts, rounding allowed for', all((SMALL[y] - .5) / (SALE[US, y][0] + .5) * 100 <= SHARE[y] + .5 and (SMALL[y] + .5) / (SALE[US, y][0] - .5) * 100 >= SHARE[y] - .5 for y in YEARS))
    ok('the six sizes add up to the total, within 3 thousand', all(abs(sum(B['SFForSaleSqFt'][y - 1990, k] for k in range(3, 9)) - SALE[US, y][0]) <= 3 and B['SFForSaleSqFt'][y - 1990, 1] == y for y in YEARS))
    ok('the low: 3 percent', [y for y in YEARS if SHARE[y] == min(SHARE.values())], [2015, 2016, 2017, 2018, 2022, 2023]); ok('2010 and 2019', [SHARE[2010], SHARE[2019], SMALL[2019]], [8, 4, 24]); ok('2004, 2005', [SHARE[2004], SHARE[2005]], [11, 9]); ok('2024', [SHARE[2024], SMALL[2024]], [4, 32])
    ok('all new single-family houses', [ALL[US, 1999][3], ALL[US, 2025][3], ALL[US, 1999][1], ALL[US, 1999][0], ALL[US, 2025][1], ALL[US, 2025][0]], [15, 11, 197, 1270, 107, 1005]); ok('owner-built', [OWNER[US, 1999][3], OWNER[US, 2025][3]], [15, 27])
    ok('regions', [(SALE[r, 1999][3], SALE[r, 2025][3]) for r in REGIONS[1:]], [(11, 2), (18, 8), (13, 4), (14, 5)]); ok('4,000 square feet or more', [SALE[US, 1999][2], SALE[US, 2025][2]], [32, 43])
    m = medians(); ok('median', [m[1999], m[2015], m[2025]], [2012, 2540, 2216]); ok('median peak', max(m, key=m.get), 2015); ok('sampling error of the share, in points, and of the count, in percent', [B['SFForSaleSqFt'][37, 10], B['SFForSaleSqFt'][37, 3]], [1, 12])
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
