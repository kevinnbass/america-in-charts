#!/usr/bin/env python3
"""Doctors' offices by size of the firm they belong to: makes the tables from sources/ and checks the numbers of the page.
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables, the README and the numbers in words; exit 1 on any difference"""
import csv, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/sources/{n}', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t'))
# the letter in front of each size group: a) 1 to 4 ... f) 500 to 999, g) 1000 to 2499, h) 2500 to 4999, i) 5000 to 9999, j) 10000+
SIZE = {(int(q['year']), q['fsize'][0]): q for q in tsv('offices_of_physicians_by_firm_size.tsv')}
ALL = {int(q['year']): q for q in tsv('offices_of_physicians_all.tsv')}
YEARS = list(range(1978, 2024)); UNDER20, SMALLER, BIG, GIANT = 'abc', 'abcdef', 'ghij', 'j'
def n(y, groups, what='estabs'): return sum(int(SIZE[y, g][what]) for g in groups)
def total(y, what='estabs'): return int(ALL[y][what])
def share(y, groups=BIG, what='estabs'): return 100 * n(y, groups, what) / total(y, what)
def tables():
    t = {'1_offices_by_size_of_firm_1978_2023.tsv': [['year', 'offices', 'at_firms_under_1000', 'at_firms_1000_or_more', 'percent_1000_or_more', 'at_firms_10000_or_more', 'percent_10000_or_more', 'firms_10000_or_more']] +
         [[y, total(y), n(y, SMALLER), n(y, BIG), f'{share(y):.2f}', n(y, GIANT), f'{share(y, GIANT):.2f}', n(y, GIANT, 'firms')] for y in YEARS],
         '2_jobs_by_size_of_firm_1978_2023.tsv': [['year', 'jobs', 'at_firms_under_20', 'percent_under_20', 'at_firms_1000_or_more', 'percent_1000_or_more']] +
         [[y, total(y, 'emp'), n(y, UNDER20, 'emp'), f"{share(y, UNDER20, 'emp'):.1f}", n(y, BIG, 'emp'), f"{share(y, BIG, 'emp'):.1f}"] for y in YEARS]}
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in t.items()}
def readme_rows():
    a = [f'| {y} | {total(y):,} | {n(y, BIG):,} | {share(y):.2f}% | {n(y, GIANT):,} | {n(y, GIANT, "firms")} | {n(y, SMALLER):,} |' for y in YEARS]
    return a + [f"| {y} | {total(y, 'emp'):,} | {share(y, UNDER20, 'emp'):.1f}% | {share(y, BIG, 'emp'):.1f}% |" for y in YEARS]
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for k, x in tables().items():
        with open(f'{ROOT}/tables/{k}', encoding='utf-8') as f: ok('table ' + k, f.read() == x)
    with open(f'{ROOT}/README.md', encoding='utf-8') as f: page = f.read().split('\n')
    ok('rows of the README that differ', [r for r in readme_rows() if page.count(r) != 1] + [r for r in page if r[:4] in ('| 19', '| 20') and r not in readme_rows()], [])
    ok('every year and every size group is there', (sorted(ALL), sorted(SIZE)) == (YEARS, [(y, g) for y in YEARS for g in 'abcdefghij']))
    ok('offices and jobs of the size groups add up to the whole industry in every year', all(n(y, 'abcdefghij', w) == total(y, w) for y in YEARS for w in ('estabs', 'emp')))
    ok('firms of the size groups add up to more than the whole industry in every year (see LIMITS.md)', all(n(y, 'abcdefghij', 'firms') > total(y, 'firms') for y in YEARS)); ok('by how many in 2023', n(2023, 'abcdefghij', 'firms') - total(2023, 'firms'), 442)
    ok('never more firms than offices in a group', all(n(y, g, 'firms') <= n(y, g) for y in YEARS for g in 'abcdefghij'))
    ok('1978 and 2023, firms of 1,000 or more', [(n(y, BIG), total(y), f'{share(y):.2f}') for y in (1978, 2023)], [(207, 142943, '0.14'), (47779, 198477, '24.07')])
    ok('one office in how many, 1978', round(total(1978) / n(1978, BIG)), 691)
    ok('1978 and 2023, firms of 10,000 or more: offices, firms', [(n(y, GIANT), n(y, GIANT, 'firms')) for y in (1978, 2023)], [(25, 7), (34474, 198)])
    ok('years in which the share fell', [y for y in YEARS[1:] if share(y) < share(y - 1)], [2000, 2001, 2002])
    ok('share in 2000, 2010, 2014, 2015, 2019', [f'{share(y):.2f}' for y in (2000, 2010, 2014, 2015, 2019)], ['4.67', '6.79', '10.36', '12.70', '17.28'])
    ok('offices at smaller firms, 1978, 2010, 2023', [n(y, SMALLER) for y in (1978, 2010, 2023)], [142736, 193261, 150698]); ok('their share in 2023', f'{share(2023, SMALLER):.1f}', '75.9')
    ok('offices at firms under 20, 2023', (n(2023, UNDER20), f'{share(2023, UNDER20):.0f}'), (115040, '58'))
    ok('most offices at smaller firms', (max(YEARS, key=lambda y: n(y, SMALLER)), max(n(y, SMALLER) for y in YEARS)), (2007, 193561))
    ok('share of jobs under 20 and 1,000 or more, 1978 and 2023', [f"{share(y, g, 'emp'):.1f}" for y in (1978, 2023) for g in (UNDER20, BIG)], ['74.0', '3.0', '18.6', '46.3'])
    ok('years in which the big firms had more jobs than those under 20', [y for y in YEARS if n(y, BIG, 'emp') > n(y, UNDER20, 'emp')], list(range(2015, 2024)))
    ok('jobs per office at the big firms, 2023', f"{n(2023, BIG, 'emp') / n(2023, BIG):.1f}", '27.5')
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for k, x in tables().items():
        with open(f'{ROOT}/tables/{k}', 'w', encoding='utf-8') as f: f.write(x)
