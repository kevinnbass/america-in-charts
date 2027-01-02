#!/usr/bin/env python3
"""Dollar numbers in federal law and what prices did to them: makes the tables from sources/ (Python 3 alone).
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables, the page and the numbers of the cards; exit 1 on any difference"""
import csv, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def rows(p):
    with open(f'{ROOT}/{p}', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
CPI = {int(r['year']): float(r['consumer_price_index_1982_84_is_100']) for r in rows('sources/price_index.tsv')}; LAST = 2025
# key, what it is, first year it applied, dollars then, dollars now, law, on the card
NUMBERS = [
 ('donor', 'Most that one person may give a candidate for Congress, each election', 2003, 2000, 3500, '52 U.S.C. 30116(a)(1)(A) and (c)', 1),
 ('home', 'Tax-free profit when one owner sells a home', 1997, 250000, 250000, '26 U.S.C. 121(b)(1)', 1),
 ('award', 'Most a worker can be awarded for discrimination, biggest companies', 1991, 300000, 300000, '42 U.S.C. 1981a(b)(3)(D)', 1),
 ('line', 'Income line for taxing Social Security, single person', 1984, 25000, 25000, '26 U.S.C. 86(c)(1)(A)', 1),
 ('loss', 'Stock losses that can lower other income, each year', 1978, 3000, 3000, '26 U.S.C. 1211(b)(1)', 1),
 ('death', 'One-time Social Security payment after a death, at most', 1954, 255, 255, '42 U.S.C. 402(i)', 1),
 ('line2', 'Second income line for taxing Social Security, single person', 1994, 34000, 34000, '26 U.S.C. 86(c)(2)(A)', 0),
 ('wage', 'Federal minimum wage, an hour', 2009, 7.25, 7.25, '29 U.S.C. 206(a)(1)(C)', 0),
 ('witness', 'Pay of a witness in federal court, a day', 1990, 40, 40, '28 U.S.C. 1821(b)', 0),
 ('juror', 'Pay of a juror in federal court, a day', 1968, 20, 50, '28 U.S.C. 1871(b)(1)', 0)]
def kept(n): return n[3] * CPI[LAST] / CPI[n[2]]                 # what the first number would be in 2025 prices
def left(n): return 100 * n[4] / kept(n)                          # how much of it today's number is, percent
def line(y): return 25000 * CPI[LAST] / CPI[y]                    # the $25,000 tax line of year y in 2025 dollars
BARS = (1984, 1990, 1995, 2000, 2005, 2010, 2015, 2020, 2025)     # the years on CARD__v2.png
def money(x): return f'${x:,.2f}' if x != int(x) else f'${int(x):,}'
TAX = rows('sources/tax_returns.tsv')
def tax(y, c): return int(next(r for r in TAX if r['year'] == str(y))[c])
def tables():
    a = [['what', 'first_year', 'dollars_then', 'dollars_now', 'then_in_2025_prices', 'percent_of_the_first_value_left', 'law', 'on_the_card']] + [[n[1], n[2], n[3], n[4], f'{kept(n):.2f}', f'{left(n):.1f}', n[5], 'yes' if n[6] else 'no'] for n in NUMBERS]
    b = [['year', 'all_returns', 'returns_with_taxable_social_security', 'percent_of_all_returns']] + [[r['year'], r['all_returns'], r['returns_with_taxable_benefits'], f"{100 * int(r['returns_with_taxable_benefits']) / int(r['all_returns']):.1f}"] for r in TAX]
    c = [['year', 'price_index', 'line_in_the_law', 'line_in_2025_dollars']] + [[y, CPI[y], 25000, f'{line(y):.2f}'] for y in range(1984, LAST + 1)]
    return {n: '\n'.join('\t'.join(map(str, r)) for r in t) + '\n' for n, t in (('1_dollar_numbers_in_the_law.tsv', a), ('2_tax_returns_with_taxable_social_security_1995_2023.tsv', b), ('3_social_security_tax_line_in_2025_dollars.tsv', c))}
def page_rows():
    return [f'| {n[1]} | {n[2]} | {money(n[3])} | {money(n[4])} | {money(round(kept(n), 2) if n[3] < 100 else round(kept(n)))} | {left(n):.0f}% | {n[5]} |' for n in NUMBERS] + [f"| {r['year']} | {int(r['returns_with_taxable_benefits']):,} | {100 * int(r['returns_with_taxable_benefits']) / int(r['all_returns']):.1f}% |" for r in TAX]
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, '' if got is True else got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    with open(f'{ROOT}/README.md', encoding='utf-8') as f: page = [l for l in f.read().splitlines() if l.startswith('| ') and not l.startswith(('| What', '| Year', '| ---'))]
    ok('rows of the two tables on the page', page == page_rows())
    ok('percent left, as on the card', {n[0]: round(left(n)) for n in NUMBERS if n[6]}, {'donor': 100, 'home': 50, 'award': 42, 'line': 32, 'loss': 20, 'death': 8})
    ok('in 2025 prices', {n[0]: round(kept(n)) for n in NUMBERS if n[6]}, {'donor': 3499, 'home': 501402, 'award': 709031, 'line': 77454, 'loss': 14811, 'death': 3051})
    ok('index', [CPI[y] for y in (1954, 1978, 1984, 1991, 1997, 2003, 2025)], [26.9, 65.2, 103.9, 136.2, 160.5, 184.0, 321.9])
    bars = ', '.join(f'{y} ${line(y):,.0f}' for y in BARS)
    with open(f'{ROOT}/ALT__v2.txt', encoding='utf-8') as f: ok('the nine bars of CARD__v2.png, in words', bars in f.read())
    with open(f'{ROOT}/README.md', encoding='utf-8') as f: text = f.read()
    ok('the nine bars on the page', bars in text)
    ok('the tax line: times prices rose, percent gone', [f'{CPI[LAST] / CPI[1984]:.1f}', f'{100 - 100 * 25000 / line(1984):.0f}'], ['3.1', '68'])
    ok('the same on the page', all(t in text for t in ('so 68% of its worth is gone', '$25,000 x 321.9 / 103.9 = $77,454', 'it was worth $77,454 in 1984')))
    ok('years in which the line gained worth, dollars', {y: round(line(y) - line(y - 1)) for y in range(1985, LAST + 1) if line(y) > line(y - 1)}, {2009: 139})
    words = {r['place']: r['words'] for r in rows('sources/passages.tsv')}
    for k, t in (('26 U.S.C. 86(c)(1)', '$25,000'), ('42 U.S.C. 402(i)', '$255'), ('42 U.S.C. 1981a(b)(3)(D)', '$300,000'), ('26 U.S.C. 121(b)(1)', '$250,000'), ('26 U.S.C. 1211(b)(1)', '$3,000'), ('52 U.S.C. 30116, amendments of 2002', '$2,000'), ('Federal Election Commission, contribution limits for 2025-2026', '$3,500'), ('26 U.S.C. 86(c)(2)', '$34,000'), ('29 U.S.C. 206(a)(1)(C)', '$7.25'), ('28 U.S.C. 1871(b)(1)', '$50'), ('28 U.S.C. 1821(b)', '$40'), ('26 U.S.C. 86, notes, subsection (c) before the amendment of 1993', '$25,000'), ('26 U.S.C. 86(a)(1)(A)', 'one-half'), ('26 U.S.C. 86(a)(2)(B)', '85 percent'), ('Congressional Research Service, RL32552, June 12, 2020, on the thresholds', 'are not indexed for inflation or wage growth')): ok(f'{t} stands in {k}', t in words[k])
    ok('every year from 1995 to 2023', [int(r['year']) for r in TAX], list(range(1995, 2024)))
    ok('returns with taxable Social Security', [tax(y, 'returns_with_taxable_benefits') for y in (1995, 2000, 2023)], [6598033, 10608571, 25716763])
    ok('years below the year before', [y for y in range(1996, 2024) if tax(y, 'returns_with_taxable_benefits') < tax(y - 1, 'returns_with_taxable_benefits')], [2002])
    ok('the fine: first and by 2025', [10000 < 16536, '16,536' in words['31 CFR 1010.821, table']], [True, True])
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
