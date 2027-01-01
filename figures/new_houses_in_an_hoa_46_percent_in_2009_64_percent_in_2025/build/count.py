#!/usr/bin/env python3
"""New houses in a homeowners association: makes the tables from the official workbook in sources/ (Python 3 alone).
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables, the page and the numbers of the cards; exit 1 on any difference"""
import csv, hashlib, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import book
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FILE = f'{ROOT}/sources/association_cust.xls'; B = book.read(FILE); YEARS = list(range(2009, 2026))
KINDS = {'all': 'SFTotalAssoc', 'for_sale': 'SFForSaleAssoc', 'contractor': 'SFContrAssoc', 'owner': 'SFOwnerAssoc'}
AREAS = {'United States': 8, 'Northeast': 29, 'Midwest': 50, 'South': 71, 'West': 92}
def row(kind, year, area='United States'):
    """(all houses, in an association, outside one: thousands; share in an association, share outside: percent)"""
    s, top = B[KINDS[kind]], AREAS[area]; r = top + 2 + year - 2009; assert s[f'B{top}'] == area and s[f'A{r}'] == year and s['F4' if 'F4' in s else 'E4'] == 'Percent distribution' and 'thousands' in s['B4'], (kind, area, year)
    return [s[c + str(r)] if isinstance(s[c + str(r)], str) else int(s[c + str(r)]) for c in 'BCDFG']
def share(kind, year, area='United States'): return row(kind, year, area)[3]
def error(kind): s = B[KINDS[kind]]; assert s['A28'] == 'RSE/SE'; return int(s['F28'])
def four(year):
    """houses by kind, and those in an association, thousands; the fourth group is what is left, houses built for rent among them"""
    a = {k: row(k, year)[:2] for k in KINDS}; a['rest'] = [a['all'][i] - sum(a[k][i] for k in ('for_sale', 'contractor', 'owner')) for i in (0, 1)]; return a
def old_mix():
    """share in 2025 if the four kinds of houses had the weights of 2009"""
    a, b = four(2009), four(2025); return 100 * sum(a[k][0] / a['all'][0] * b[k][1] / b[k][0] for k in ('for_sale', 'contractor', 'owner', 'rest'))
def tables():
    T = {'1_new_houses_in_an_hoa_2009_2025.tsv': [['year', 'houses_finished_thousands', 'in_an_hoa_thousands', 'outside_thousands', 'in_an_hoa_percent', 'outside_percent']] + [[y] + row('all', y) for y in YEARS],
         '2_by_kind_of_house_2009_2025.tsv': [['year'] + [f'{k}_{w}' for k in ('for_sale', 'contractor', 'owner') for w in ('houses_thousands', 'in_an_hoa_thousands', 'in_an_hoa_percent')]] + [[y] + [row(k, y)[i] for k in ('for_sale', 'contractor', 'owner') for i in (0, 1, 3)] for y in YEARS],
         '3_by_region_percent_in_an_hoa_2009_2025.tsv': [['year'] + [a.lower().replace(' ', '_') for a in AREAS]] + [[y] + [share('all', y, a) for a in AREAS] for y in YEARS]}
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in T.items()}
def page_rows():
    o = []
    for y in YEARS: n, i, x, p, _ = row('all', y); o.append(f'| {y} | {p}% | {i},000 | {x},000 | {n * 1000:,} | {share("for_sale", y)}% | {share("contractor", y)}% | {share("owner", y)}% |')
    return o + [f'| {a} | {share("all", 2009, a)}% | {share("all", 2025, a)}% |' for a in list(AREAS)[1:]]
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    with open(f'{ROOT}/sources.tsv', encoding='utf-8') as f: pin = next(csv.DictReader(f, delimiter='\t'))['sha256_of_the_official_file']
    with open(FILE, 'rb') as f: ok('the workbook is the official file', hashlib.sha256(f.read()).hexdigest() == pin)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    with open(f'{ROOT}/README.md', encoding='utf-8') as f: page = f.read().splitlines()
    ok('rows of the two tables on the page', [l for l in page if l.startswith(('| 20', '| No', '| Mi', '| So', '| We'))] == page_rows())
    ok('every year, all houses', [share('all', y) for y in YEARS], [46, 50, 49, 54, 58, 59, 60, 59, 61, 64, 62, 65, 67, 66, 65, 67, 64])
    ok('in and outside an association make 100 percent', all(sum(row(k, y)[3:]) == 100 for k in KINDS for y in YEARS))
    ok('printed shares agree with the rounded houses, within 0.6 points', all(abs(100 * row('all', y)[1] / row('all', y)[0] - share('all', y)) < .6 for y in YEARS))
    ok('houses in an association and outside, thousands', [row('all', y)[1:3] for y in (2009, 2025)], [[241, 279], [644, 361]])
    ok('years below the year before', [y for y in YEARS[1:] if share('all', y) < share('all', y - 1)], [2011, 2016, 2019, 2022, 2023, 2025])
    ok('years at 67 percent, the most', [y for y in YEARS if share('all', y) == max(share('all', z) for z in YEARS)], [2021, 2024])
    ok('for sale, contractor, owner', [[share(k, y) for y in (2009, 2025)] for k in ('for_sale', 'contractor', 'owner')], [[62, 78], [20, 24], [12, 14]])
    ok('standard errors, points', [error(k) for k in KINDS], [3, 4, 4, 2])
    ok('built for sale, percent of all', [round(100 * row('for_sale', y)[0] / row('all', y)[0]) for y in (2009, 2025)], [64, 72])
    ok('2025 with the mix of 2009, percent', round(old_mix()), 58)
    ok('fewest houses finished', min(YEARS, key=lambda y: row('all', y)[0]), 2011)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
