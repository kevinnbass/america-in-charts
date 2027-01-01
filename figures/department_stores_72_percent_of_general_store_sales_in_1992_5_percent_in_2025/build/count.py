#!/usr/bin/env python3
"""Department stores among general merchandise stores: makes the tables from the official files in sources/ (Python 3 alone).
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables, the page and the numbers of the cards; exit 1 on any difference"""
import csv, hashlib, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import book
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); SRC = f'{ROOT}/sources'
B = book.read(f'{SRC}/mrtssales92-present.xlsx'); A = book.read(f'{SRC}/marts_current.xlsx')['Table 1.']
YEARS = list(range(1992, 2026)); ROWS = {'all': (52, '452'), 'department': (53, '4522'), 'clubs': (56, '452311'), 'other': (57, '452319')}; MON = 'CDEFGHIJKLMN'
def months(kind, year, n):
    s = B[str(year)]; r, code = ROWS[kind]; assert s[f'A{r}'] == code and s['B6'] == 'NOT ADJUSTED' and 'millions' in s['A2'] and str(year) in s['A1'], (kind, year)
    return sum(int(s[f'{c}{r}']) for c in MON[:n])
def sales(kind, year):
    """full year, millions of dollars; the twelve months must make the printed total"""
    v = months(kind, year, 12); assert v == int(B[str(year)][f'O{ROWS[kind][0]}']), (kind, year); return v
def share(kind, year): return 100 * sales(kind, year) / sales('all', year)
def eleven(kind, year):
    """January to November; 2026 is the printed eleven-month total of the advance table"""
    if year < 2026: return months(kind, year, 11)
    r = {'all': 55, 'department': 56}[kind]; assert A['C7'] == '11 Month Total' and A['C9'] == '2026' and A[f'A{r}'] == ROWS[kind][1]
    v = int(A[f'C{r}']); assert v == months(kind, 2026, 10) + int(A[f'E{r}']); return v
def stores():
    with open(f'{SRC}/bds2023_general_merchandise.tsv', encoding='utf-8') as f: d = {(int(r['year']), r['vcnaics4']): int(r['estabs']) for r in csv.DictReader(f, delimiter='\t')}
    return {y: (d[y, '4522'], d[y, '4523']) for y in range(1992, 2024)}
def tables():
    T = {'1_sales_and_shares_full_years_1992_2025.tsv': [['year', 'general_stores_million_dollars', 'department_stores_million_dollars', 'clubs_and_supercenters_million_dollars', 'other_general_stores_million_dollars', 'department_stores_percent', 'clubs_and_supercenters_percent', 'other_percent']] + [[y] + [sales(k, y) for k in ROWS] + [f'{share(k, y):.1f}' for k in ('department', 'clubs', 'other')] for y in YEARS],
         '2_january_to_november_1992_2026.tsv': [['year', 'general_stores_million_dollars', 'department_stores_million_dollars', 'department_stores_percent']] + [[y, eleven('all', y), eleven('department', y), f'{100 * eleven("department", y) / eleven("all", y):.1f}'] for y in YEARS + [2026]],
         '3_number_of_stores_1992_2023.tsv': [['year', 'department_stores', 'other_general_stores_with_clubs_and_supercenters']] + [[y, *v] for y, v in stores().items()]}
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in T.items()}
def page_rows(): return [f'| {y} | {share("department", y):.1f}% | {share("clubs", y):.1f}% | {share("other", y):.1f}% | {sales("department", y):,} | {sales("clubs", y):,} | {sales("all", y):,} |' for y in YEARS]
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    with open(f'{ROOT}/sources.tsv', encoding='utf-8') as f: pin = {r['file_here']: r['sha256_of_the_official_file'] for r in csv.DictReader(f, delimiter='\t')}
    for n in ('mrtssales92-present.xlsx', 'marts_current.xlsx'):
        with open(f'{SRC}/{n}', 'rb') as f: ok(n + ' is the official file', hashlib.sha256(f.read()).hexdigest() == pin[n])
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    with open(f'{ROOT}/README.md', encoding='utf-8') as f: page = f.read()
    ok('rows of the table on the page', [l for l in page.splitlines() if l.startswith(('| 19', '| 20'))] == page_rows())
    ok('the three kinds make the whole, every year', all(sum(sales(k, y) for k in ('department', 'clubs', 'other')) == sales('all', y) for y in YEARS))
    r = lambda k, y: round(share(k, y)); d = {y: share('department', y) for y in YEARS}
    ok('department stores, percent, 1992 and 2025', [r('department', y) for y in (1992, 2025)], [72, 5])
    ok('clubs and supercenters, percent, 1992 and 2025', [r('clubs', y) for y in (1992, 2025)], [16, 84])
    ok('first year clubs and supercenters sold more', min(y for y in YEARS if sales('clubs', y) > sales('department', y)), 2003)
    ok('years the department share rose', [y for y in YEARS[1:] if d[y] > d[y - 1]], [2021, 2023])
    ok('lowest full year', min(d, key=d.get), 2020)
    ok('department stores, billions, 1992, 2000, 2020, 2025', [round(sales('department', y) / 1000) for y in (1992, 2000, 2020, 2025)], [177, 232, 32, 47])
    ok('best year of department stores', max(YEARS, key=lambda y: sales('department', y)), 2000)
    ok('best year of department stores is under a third of clubs and supercenters 2025', 3 * sales('department', 2000) < sales('clubs', 2025))
    ok('clubs and supercenters, billions, 1992 and 2025', [round(sales('clubs', y) / 1000) for y in (1992, 2025)], [40, 787])
    ok('January to November 2026, percent', f'{100 * eleven("department", 2026) / eleven("all", 2026):.1f}', '4.6')
    ok('January to November, 2026 over 2025, percent', [f'{100 * eleven(k, 2026) / eleven(k, 2025) - 100:.1f}' for k in ('department', 'all')], ['0.7', '3.6'])
    ok('stores 1992 and 2023', [stores()[y] for y in (1992, 2023)], [(6639, 27349), (2356, 56039)])
    for w in ('6,639', '2,356', '27,349', '56,039', '$232 billion', '$47 billion', '$787 billion', '4.6%'): ok('on the page: ' + w, w in page)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
