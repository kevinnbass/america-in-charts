#!/usr/bin/env python3
"""Gifts through the Goldman Sachs Philanthropy Fund to five groups: makes the tables from the rows in sources/ (Python 3 alone).
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables, the page and the cards; exit 1 on any difference"""
import csv, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def rows(n):
    with open(f'{ROOT}/sources/{n}', encoding='utf-8', newline='') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
CHECKS = [(int(r['year']), r['group'], int(r['dollars']), r['purpose_as_printed']) for r in rows('fund_checks.tsv')]
GIFTS = {int(r['year']): int(r['dollars']) for r in rows('gifts_reported.tsv')}
CPI = {int(r['year']): float(r['cpi_yearly_average']) for r in rows('cpi.tsv')}
F = "The People's Forum"; GROUPS = ['Justice and Education Fund', F, 'Tricontinental', 'CODEPINK', 'BreakThrough BT Media']
YEARS, SIX = range(2017, 2024), range(2017, 2023)
def got(g, y): return sum(d for a, b, d, _ in CHECKS if (a, b) == (y, g))
def total(g=None, ys=YEARS): return sum(d for a, b, d, _ in CHECKS if a in ys and g in (None, b))
def real(g=None, ys=YEARS): return sum(d * CPI[2022] / CPI[a] for a, b, d, _ in CHECKS if a in ys and g in (None, b))
def share(): return 100 * total(F, SIX) / sum(GIFTS[y] for y in SIX)
def tables():
    T = {'1_the_peoples_forum_by_year.tsv': [['year', 'from_the_fund_dollars', 'all_gifts_it_reported_dollars', 'everybody_else_dollars', 'from_the_fund_percent']] + [[y, got(F, y), GIFTS[y], GIFTS[y] - got(F, y), f'{100 * got(F, y) / GIFTS[y]:.1f}'] for y in SIX] + [['2017 to 2022', total(F, SIX), sum(GIFTS[y] for y in SIX), sum(GIFTS[y] for y in SIX) - total(F, SIX), f'{share():.1f}']],
         '2_five_groups_by_year_dollars_as_printed.tsv': [['year'] + GROUPS + ['all_five']] + [[y] + [got(g, y) for g in GROUPS] + [total(None, [y])] for y in YEARS] + [['2017 to 2023'] + [total(g) for g in GROUPS] + [total()]],
         '3_in_dollars_of_2022.tsv': [['group', 'dollars_as_printed', 'dollars_of_2022']] + [[g, total(g), round(real(g))] for g in GROUPS] + [['all_five', total(), round(real())]]}
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in T.items()}
def page_rows():
    o = [f'| {y} | ${got(F, y):,} | ${GIFTS[y]:,} | {100 * got(F, y) / GIFTS[y]:.1f}% |' for y in SIX] + [f'| **2017 to 2022** | **${total(F, SIX):,}** | **${sum(GIFTS[y] for y in SIX):,}** | **{share():.1f}%** |']
    return o + [f'| {g} | ${total(g):,} | {sum(b == g for _, b, _, _ in CHECKS)} | ${real(g) / 1e6:.1f} million |' for g in GROUPS] + [f'| **All five** | **${total():,}** | **{len(CHECKS)}** | **${real() / 1e6:.1f} million** |']
def check():
    bad = []
    def ok(w, a, b=True): print('OK ' if a == b else 'BAD', w, a, '' if a == b else f'wanted {b}'); a == b or bad.append(w)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    with open(f'{ROOT}/README.md', encoding='utf-8') as f: page = f.read().splitlines()
    ok('rows of the two tables on the page', [l for l in page if l.startswith('| ') and '$' in l] == page_rows())
    ok('the fund to The People\'s Forum', [got(F, y) for y in SIX], [2500000, 4400000, 12000000, 0, 0, 3540000])
    ok('gifts that The People\'s Forum reported', [GIFTS[y] for y in SIX], [3975734, 4411800, 15026419, 10502, 292922, 4012601])
    ok('the fund never gave more than the gifts reported', all(got(F, y) <= GIFTS[y] for y in SIX))
    ok('sum and share', [total(F, SIX), round(share(), 1)], [22440000, 80.9])
    ok('five groups', [total(g) for g in GROUPS] + [total()], [68773701, 22440000, 16760000, 1330000, 1098000, 110401701])
    ok('CODEPINK 2022', [(d, p) for a, b, d, p in CHECKS if (a, b) == (2022, 'CODEPINK')], [(150000, 'ENVIRONMENT & ANIMAL PROTECTION')])
    L = {}
    for r in rows('gifts_in_every_return.tsv'): L.setdefault(int(r['gifts_of_year']), set()).add(int(r['dollars']))
    ok('later returns print the same gifts for a year', all(len(v) == 1 for v in L.values()))
    ok('largest gap between Part I and Schedule A, dollars', max(abs(GIFTS[y] - min(L[y])) for y in SIX), 13880)
    ok('checks to the five groups in the whole returns', [int(r['checks_to_the_five_groups']) for r in rows('fund_returns_whole.tsv')], [3, 4, 4, 2, 2, 5, 3, 0])
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
