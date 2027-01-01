#!/usr/bin/env python3
"""Births minus deaths and net immigration, United States: makes the tables from sources/ and checks every number of the post.
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables and with the numbers in the post; exit 1 on any difference"""
import csv, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def rows(n, d='\t'):
    with open(f'{ROOT}/sources/{n}', encoding='latin-1') as f: return list(csv.DictReader(f, delimiter=d))
def newest(): return next(r for r in rows('NST-EST2026-ALLDATA.csv', ',') if r['NAME'] == 'United States')
def series():
    """list of (position on the time axis, label, births, deaths, births minus deaths, net immigration, source), in people"""
    out = []
    for n, s in (('p25_706_years_1941_1970.tsv', 'P25-706'), ('p25_1023_years_1971_1987.tsv', 'P25-1023')):
        v = [[int(x) for x in r.values()] for r in rows(n)]
        for y, pop, nat, b, d, m in v:
            assert abs(b - d - nat) <= 1, ('printed parts do not fit', y); out.append((y, f'year to June {y}', b * 1000, d * 1000, nat * 1000, m * 1000, s))
    for r in rows('abstract_2000_table_4_calendar_years_1987_1999.tsv'):
        y, b, d, m = map(int, r.values())
        if y >= 1988: out.append((y + .5, f'calendar year {y}', b * 1000, d * 1000, (b - d) * 1000, m * 1000, 'Statistical Abstract 2000'))
    a = rows('abstract_2012_table_4_years_2002_2009.tsv'); t = [0, 0, 0]
    for r in a:
        y, *v = r.values(); v = [int(x) for x in v]; t = [p + q for p, q in zip(t, v)]
        if len(y) == 4: out.append((int(y), f'year to June {y}', v[0] * 1000, v[1] * 1000, (v[0] - v[1]) * 1000, v[2] * 1000, 'Statistical Abstract 2012'))
    u = next(r for r in csv.reader(open(f'{ROOT}/sources/nst-est2009-04.csv', encoding='latin-1')) if r and r[0] == 'United States'); g = lambda i: int(u[i].replace(',', ''))
    b, d, m = g(3) - t[0] * 1000, g(4) - t[1] * 1000, g(6) - t[2] * 1000
    out.append((2001, 'year to June 2001', round(b, -3), round(d, -3), round(b - d, -3), round(m, -3), 'ten-year sum minus the printed years'))
    for r in rows('vintage_2020_years_2011_2020.tsv'): y, b, d, n, m = map(int, r.values()); assert b - d == n; out.append((y, f'year to June {y}', b, d, n, m, 'Vintage 2020'))
    r = newest()
    for y in range(2021, 2027): b, d, n, m = (int(r[k + str(y)]) for k in ('BIRTHS', 'DEATHS', 'NATURALCHG', 'INTERNATIONALMIG')); assert b - d == n; out.append((y, f'year to June {y}', b, d, n, m, 'Vintage 2026'))
    return sorted(out)
def tables():
    s = series(); out = {}
    out['1_births_minus_deaths_and_net_immigration_1941_to_2026.tsv'] = [['period', 'births', 'deaths', 'births_minus_deaths', 'net_immigration', 'source']] + [list(r[1:]) for r in s]
    a = [r for r in s if 1951 <= r[0] <= 1960]; n, m = sum(r[4] for r in a), sum(r[5] for r in a); q = newest(); k = range(2020, 2027); n2, m2 = (sum(int(q[x + str(y)]) for y in k) for x in ('NATURALCHG', 'INTERNATIONALMIG'))
    out['2_who_made_america_grow.tsv'] = [['period', 'births_minus_deaths', 'net_immigration', 'percent_from_births_minus_deaths']] + [['July 1950 to June 1960', n, m, f'{100 * n / (n + m):.1f}'], ['April 2020 to June 2026', n2, m2, f'{100 * n2 / (n2 + m2):.1f}']]
    out['3_how_the_newest_years_were_revised.tsv'] = [['vintage', 'year_ending_june_30', 'births_minus_deaths', 'net_immigration']] + [list(r.values()) for r in rows('older_vintages_2023_to_2025.tsv')] + [[2026, y, q[f'NATURALCHG{y}'], q[f'INTERNATIONALMIG{y}']] for y in range(2021, 2027)]
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in out.items()}
def check():
    bad = []
    def ok(what, got, want):
        print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x, True)
    s = series(); d = {r[0]: r for r in s}; q = newest(); t = [l.split('\t') for l in tables()['2_who_made_america_grow.tsv'].split('\n')[1:3]]
    ok('births minus deaths, years to June 1957 and 2026', (d[1957][4], d[2026][4]), (2731000, 536225)); ok('down by percent', round(100 * (1 - d[2026][4] / d[1957][4])), 80)
    ok('1957 is the highest year', max(s, key=lambda r: r[4])[0], 1957); ok('births, 1957 and 2026', (d[1957][2], d[2026][2]), (4312000, 3582967)); ok('fewer births, thousands', round((d[1957][2] - d[2026][2]) / 1000), 729)
    ok('deaths, 1957 and 2026', (d[1957][3], d[2026][3]), (1581000, 3046742))
    ok('each of the six years since July 2020 is under every earlier year', max(d[y][4] for y in range(2021, 2027)) < min(r[4] for r in s if r[0] < 2021), True)
    ok('percent from births minus deaths, 1950s and since 2020', (t[0][3], t[1][3]), ('89.5', '23.0')); ok('net immigration above births minus deaths in every year 2021 to 2025', all(d[y][5] > d[y][4] for y in range(2021, 2026)), True)
    ok('years before 2021 in which it was', sum(r[5] > r[4] for r in s if r[0] < 2021), 0)
    ok('net immigration, years to June 2024 and 2026', (d[2024][5], d[2026][5]), (2734459, -28344))
    p = {y: int(q[f'POPESTIMATE{y}']) for y in range(2020, 2027)}; ok('growth in the year to July 2024', p[2024] - p[2023], 3249351)
    ok('growth in the year to July 2026, people and percent', (p[2026] - p[2025], round(100 * (p[2026] - p[2025]) / p[2025], 2)), (507881, 0.15))
    ok('growth to July 2026 is lower than to July 2021, percent', (p[2026] / p[2025] < p[2021] / p[2020], round(100 * (p[2021] / p[2020] - 1), 2)), (True, 0.16)); ok('lowest year before 2020', min((r[4], r[0]) for r in s if r[0] < 2020), (923115, 2019))
    # second way: the change of the population must be the sum of its parts, and the printed ten-year table must give the same 1950s
    ok('each year 2021 to 2026: population change is births minus deaths plus net immigration', all(p[y] - p[y - 1] == d[y][4] + d[y][5] for y in range(2021, 2027)), True)
    gap = lambda n, lo, hi: max(abs(b[1] - a[1] - a[2] - a[5]) for v in [[[int(x) for x in r.values()] for r in rows(n)]] for a, b in zip(v, v[1:]) if lo <= a[0] <= hi)
    ok('population change fits its parts: 1951 to 1959 within 14,000, 1941 to 1969 within 50,000, 1981 to 1986 within 3,000', (gap('p25_706_years_1941_1970.tsv', 1951, 1959), gap('p25_706_years_1941_1970.tsv', 1941, 1969), gap('p25_1023_years_1971_1987.tsv', 1981, 1986)), (14, 50, 3))
    ok('the 1970s: the printed change holds up to 478,000 a year more than its parts (the 1980 census found more people)', gap('p25_1023_years_1971_1987.tsv', 1971, 1980), 478)
    r = rows('p25_706_table_A_1950_1960.tsv')[0]; n, m = int(r['births']) - int(r['resident_deaths']), int(r['net_civilian_immigration']); ok('1950s from the ten-year table, percent', round(100 * n / (n + m), 1), 89.5); ok('1950s, births minus deaths a year, millions', round(n / 1e4, 1), 2.5)
    b = {int(r['calendar_year']): r for r in rows('abstract_2000_table_4_calendar_years_1987_1999.tsv')}[1987]; ok('1987 in two publications within 30,000', abs((int(b['births']) - int(b['deaths'])) * 1000 - d[1987][4]) <= 30000, True)
    w = rows('p25_706_years_1941_1970.tsv'); ok('twice as many people as in July 1957', round(p[2026] / (1000 * int(w[17]['population_at_start'])), 2), 1.99)
    o = {(r['vintage'], r['year_ending_june_30']): int(r['net_international_migration']) for r in rows('older_vintages_2023_to_2025.tsv')}; ok('net immigration to June 2023, first and newest count', (o['2023', '2023'], d[2023][5]), (1138989, 2264060))
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
    sys.exit(check())
