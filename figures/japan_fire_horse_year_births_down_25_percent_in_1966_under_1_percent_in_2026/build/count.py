#!/usr/bin/env python3
"""Births in Japan and the Year of the Fire Horse: makes the tables from the rows in sources/ and checks every number of the page and the cards.
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables and with the printed numbers; exit 1 on any difference
Needs Python 3 and nothing else."""
import csv, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def rows(n):
    with open(f'{ROOT}/sources/{n}', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
Y = rows('births_by_year_1905_1907_and_1955_2025.tsv')
B = {int(r['year']): int(r['births']) for r in Y}
T = {int(r['year']): float(r['children_per_woman_at_that_years_pace']) for r in Y if r['children_per_woman_at_that_years_pace']}
M = {(r['count'].startswith('Japanese'), r['months']): (int(r['births_2025']), int(r['births_2026']), r['percent_printed']) for r in rows('births_2025_and_2026_monthly_reports.tsv')}
K = {r['what']: r['value_or_words'] for r in rows('words_and_numbers_of_kikkawa.tsv')}
YEARS = [y for y in sorted(B) if y >= 1955]
def pct(new, old, d=1): return f'{100 * new / old - 100:+.{d}f}'
def line(a, b, y): return B[a] + (B[b] - B[a]) * (y - a) / (b - a)
def moved(a, b):
    """births expected on a straight line between two years; what was missing in 1966, what came extra in 1965 and 1967"""
    d = {y: B[y] - line(a, b, y) for y in (1965, 1966, 1967)}
    return d, 100 * (d[1965] + d[1967]) / -d[1966]
def tables():
    t1 = [['year', 'births', 'change_from_the_year_before_percent', 'children_per_woman_at_that_years_pace', 'fewer_births_than_1966', 'fewer_children_per_woman_than_1966']]
    t1 += [[y, B[y], pct(B[y], B[y - 1]) if y - 1 in B else '', f'{T[y]:.2f}', 'yes' if B[y] < B[1966] else 'no', 'yes' if T[y] < T[1966] else 'no'] for y in YEARS]
    t2 = [['count', 'months', 'births_2025', 'births_2026', 'difference', 'percent']]
    t2 += [['Japanese in Japan only' if k[0] else 'all reports received', k[1], a, b, b - a, pct(b, a, 2)] for k, (a, b, _) in M.items()]
    a, b = [M[False, 'January to October'][i] - M[False, 'January to June'][i] for i in (0, 1)]
    t2.append(['all reports received', 'July to October (the difference of two rows above)', a, b, b - a, pct(b, a, 2)])
    t3 = [['straight_line_between', 'extra_in_1965', 'missing_in_1966', 'extra_in_1967', 'moved_as_percent_of_missing']]
    for x in ((1963, 1969), (1964, 1968)):
        d, s = moved(*x); t3.append([f'{x[0]} and {x[1]}', *(round(d[y]) for y in (1965, 1966, 1967)), round(s)])
    t4 = [['fire_horse_year', 'births_the_year_before', 'births_in_the_year', 'births_the_year_after', 'change_percent']] + [[y, B[y - 1], B[y], B[y + 1], pct(B[y], B[y - 1])] for y in (1906, 1966)]
    R = {'1_births_every_year_1955_2025.tsv': t1, '2_births_2025_against_2026.tsv': t2, '3_babies_only_moved_to_1965_and_1967.tsv': t3, '4_fire_horse_years_1906_and_1966.tsv': t4}
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in R.items()}
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    ok('every year from 1955 to 2025 is there', YEARS == list(range(1955, 2026)))
    ok('births 1965, 1966, 1967, 1986, 1987, 2024, 2025', [B[y] for y in (1965, 1966, 1967, 1986, 1987, 2024, 2025)], [1823697, 1360974, 1935647, 1382946, 1346658, 686173, 671270])
    ok('1966 against 1965', [B[1966] - B[1965], pct(B[1966], B[1965])], [-462723, '-25.4'])
    ok('1966 as a multiple of 2025', f'{B[1966] / B[2025]:.2f}', '2.03')
    ok('years with fewer births than 1966', [y for y in YEARS if B[y] < B[1966]], list(range(1987, 2026)))
    ok('years with fewer children per woman than 1966', [y for y in YEARS if T[y] < T[1966]], list(range(1989, 2026)))
    ok('children per woman 1965, 1966, 1967, 2025', [T[y] for y in (1965, 1966, 1967, 2025)], [2.14, 1.58, 2.23, 1.14])
    ok('printed percentages of 2026', all(f'{100 * b / a - 100:.1f}' in (p, p.replace('-0.0', '0.0')) for a, b, p in M.values()))
    ok('Japanese only, January to July', M[True, 'January to July'][1] - M[True, 'January to July'][0], -15)
    ok('all reports, January to October', M[False, 'January to October'][:2], (588274, 583728))
    d, s = moved(1963, 1969); ok('the line from 1963 to 1969 gives the numbers of Kikkawa', [round(abs(d[y]), -3) for y in (1965, 1966, 1967)], [float(K[k]) for k in ('more births than expected in 1965', 'fewer births than expected in 1966', 'more births than expected in 1967')])
    ok('moved, percent of missing, two lines', [round(s), round(moved(1964, 1968)[1])], [51, 39])
    ok('1906 against 1905', pct(B[1906], B[1905]), '-4.0')
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
