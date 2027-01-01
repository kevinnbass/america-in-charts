#!/usr/bin/env python3
"""Estimated median age at first marriage, women and men, 1890 to 2026: makes the tables from the Census Bureau's own workbook, sources/ms2.xls.
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables, the page and the cards' numbers; exit 1 on any difference"""
import hashlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from read_workbook import cells
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CELL = cells(f'{ROOT}/sources/ms2.xls')
ONE = lambda v: f'{v:.1f}'
def printed():
    """every line of the table as printed: (year, the bureau's label, line of the sheet, men, women)"""
    out = []
    for (r, c), v in sorted(CELL.items()):
        if c != 1 or (r, 3) not in CELL: continue
        label = str(int(v)) if isinstance(v, float) else v.strip(); m = re.fullmatch(r'(\d{4})( Census|[rst])?', label)
        if m: out.append((int(m[1]), label, r, CELL[r, 2], CELL[r, 3]))
    return sorted(out, key=lambda q: (q[0], -q[2]))
def series(who):
    """{year: age}; where a year is printed twice, the line the bureau marks as revised (r)"""
    i, out = {'men': 3, 'women': 4}[who], {}
    for q in printed():
        if q[0] not in out or q[1].endswith('r'): out[q[0]] = q[i]
    return out
WOMEN, MEN = series('women'), series('men')
YEARS = sorted(WOMEN)
counted = lambda y: 'census' if y <= 1940 else 'yearly survey'
def tables():
    T = {'1_age_at_first_marriage_every_year.tsv': [['year', 'women', 'men', 'counted_by']] + [[y, ONE(WOMEN[y]), ONE(MEN[y]), counted(y)] for y in YEARS],
         '2_years_printed_twice.tsv': [['year', 'line_in_the_table', 'women', 'men', 'used_here']] + [[y, l, ONE(w), ONE(m), 'yes' if l.endswith('r') else 'no'] for y, l, _, m, w in printed() if sum(p[0] == y for p in printed()) > 1]}
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in T.items()}
def grid():
    """the table of the page: one line a decade, one column a year"""
    L = ['| Women | ' + ' | '.join(f'…{i}' for i in range(10)) + ' |', '|---' * 11 + '|']
    for d in range(1890, 2030, 10): L.append(f'| {d}s | ' + ' | '.join(ONE(WOMEN[d + i]) if d + i in WOMEN else '' for i in range(10)) + ' |')
    return '\n'.join(L)
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    text = lambda p: open(f'{ROOT}/{p}', encoding='utf-8').read()
    ok('the workbook is the one named in sources.tsv', hashlib.sha256(open(f'{ROOT}/sources/ms2.xls', 'rb').read()).hexdigest() in text('sources.tsv'))
    ok('column heads', [CELL[8, 2][:5], CELL[8, 3][:7]], ["Men's", "Women's"])
    for n, x in tables().items(): ok('table ' + n, text('tables/' + n) == x)
    ok('the table of every year on the page', grid() in text('README.md'))
    ok('years', YEARS == list(range(1890, 1941, 10)) + list(range(1947, 2027)) and sorted(MEN) == YEARS); ok('number of years', len(YEARS), 86)
    w, m = WOMEN, MEN
    ok('women, 1890 and 2026', [w[1890], w[2026]], [22.0, 28.6]); ok('rise', ONE(w[2026] - w[1890]), '6.6')
    ok('men, 1890 and 2026', [m[1890], m[2026]], [26.1, 30.5]); ok('rise, men', ONE(m[2026] - m[1890]), '4.4')
    ok('women, lowest', [(y, v) for y, v in w.items() if v == min(w.values())], [(1956, 20.1)]); ok('from the lowest', ONE(w[2026] - w[1956]), '8.5')
    ok('women, highest', [(y, v) for y, v in w.items() if v == max(w.values())], [(y, 28.6) for y in (2021, 2024, 2026)])
    ok('men, lowest', [(y, v) for y, v in m.items() if v == min(m.values())], [(1956, 22.5), (1959, 22.5)]); ok('men, highest', [(y, v) for y, v in m.items() if v == max(m.values())], [(2025, 30.8)])
    ok('women, 1980', w[1980], 22.0); ok('women, 1960, 1976, 1979, 1981', [w[y] for y in (1960, 1976, 1979, 1981)], [20.3, 21.3, 22.1, 22.3])
    ok('women, 2021 to 2026', [w[y] for y in range(2021, 2027)], [28.6, 28.2, 28.4, 28.6, 28.4, 28.6])
    ok('the bureau\'s news release: 1976 and 2026', [m[1976], w[1976], m[2026], w[2026]], [23.8, 21.3, 30.5, 28.6])
    s = [round(w[b] - w[a], 1) for a, b in zip(YEARS, YEARS[1:])]; ok('steps of the women\'s line up, level, down', [sum(x > 0 for x in s), sum(x == 0 for x in s), sum(x < 0 for x in s)], [48, 22, 15])
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    if '--grid' in sys.argv: print(grid()); sys.exit()
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
