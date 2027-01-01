#!/usr/bin/env python3
"""Houston and the other big cities: makes the tables from the saved Census files and tests every number that is used.
  python3 build/count.py            writes tables/*.tsv, then tests
  python3 build/count.py --check    writes nothing; fails (exit 1) when a number or a table has changed
Python 3, standard library only. Reads only sources/."""
import csv, os, re, sys
sys.dont_write_bytecode = True; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from xls import rows
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); S, T = os.path.join(ROOT, 'sources'), os.path.join(ROOT, 'tables')
H = 'Houston city, TX'; num = lambda x: round(float(str(x).replace(',', '')))
def census(f, city):
    """{(year, name): (people, native, foreign-born, printed percent)}; the workbook prints two years side by side"""
    out, yr = {}, None; heads, cols = ((0, 6), ((1, 2), (7, 8))) if city else ((1, 5), ((0, 1), (0, 5)))
    for r in rows(f'{S}/{f}.xls'):
        r = [str(x) for x in r] + [''] * 14; m = [re.match(r'(1[89]\d\d|2000)(\.0|\*)?$', r[k].strip()) for k in heads]
        if all(m): yr = [int(x[1]) for x in m]; continue
        for (n, c), y in zip(cols, yr or []):
            name = re.sub(r'\.{3,}.*', '', r[n].strip('. \xa0')).strip(); v = [x.replace(',', '') for x in r[c:c + 4]]
            if name and all(re.fullmatch(r'\d+(\.\d+)?', x) for x in v): out[y, name] = (num(v[0]), num(v[1]), num(v[2]), round(float(v[3]), 1))
    return out
CITY, AREA = census('census_table_23_cities', True), census('census_table_14_states', False)
def acs():
    """{(year, name): (people, foreign-born, margin of the share in points)} from table B05003: men and women, under 18 and over"""
    o = {}
    for r in csv.DictReader(open(f'{S}/acs_b05003_rows.tsv', encoding='utf-8'), delimiter='\t'):
        e = lambda i: int(r[f'E{i:03}']); p = e(1); assert p == e(2) + e(13) == sum(e(i) for i in (4, 5, 9, 10, 15, 16, 20, 21)), r['name']
        o[int(r['year']), r['name']] = (p, sum(e(i) for i in (5, 10, 16, 21)), 100 * sum(int(r[f'M{i:03}']) ** 2 for i in (5, 10, 16, 21)) ** .5 / p)
    return o
ACS = acs(); pct = lambda v: 100 * v[1] / v[0]
def series(name, d): return {y: (v[0], v[2]) for (y, n), v in sorted(d.items()) if n == name} | {y: v for (y, n), v in sorted(ACS.items()) if n == name}
HOU = series(H, CITY); TEX = series('Texas', AREA); USA = series('United States', AREA)
BIG = [n for (y, n) in CITY if y == 1970]
def tables():
    t = {}
    src = lambda y: 'census' if y <= 2000 else 'survey'
    rowset = lambda s: [[y, v[0], v[1], f'{pct(v):.1f}', f'{v[2]:.1f}' if len(v) > 2 else '', src(y)] for y, v in s.items()]
    head = ['year', 'people', 'foreign_born', 'percent_foreign_born', 'margin_in_points', 'census_or_survey']
    t['1_houston_1920_to_2025.tsv'] = [head] + rowset(HOU)
    t['2_fifty_biggest_cities_of_1970_then_and_2025.tsv'] = [['city', 'percent_foreign_born_1970', 'percent_foreign_born_2025', 'margin_2025_in_points', 'foreign_born_1970', 'foreign_born_2025']] + [[n, f'{100 * CITY[1970, n][2] / CITY[1970, n][0]:.1f}', f'{pct(ACS[2025, n]):.1f}', f'{ACS[2025, n][2]:.1f}', CITY[1970, n][2], ACS[2025, n][1]] for n in sorted(BIG, key=lambda n: -pct(ACS[2025, n]))]
    t['3_texas_and_united_states_1850_to_2025.tsv'] = [['place'] + head] + [[p] + r for p, s in (('Texas', TEX), ('United States', USA)) for r in rowset(s)]
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in t.items()}
def test():
    bad = 0
    def ok(what, got, want):
        nonlocal bad; good = got == want; bad += not good; print('OK ' if good else 'BAD', what, got, '' if good else f'expected {want}')
    r = lambda s, *ys: [round(pct(s[y])) for y in ys]
    ok('Houston 1970 and 2025, percent', r(HOU, 1970, 2025), [3, 30]); ok('Houston 1970 and 2025, foreign-born people', (HOU[1970][1], HOU[2025][1]), (37501, 718529))
    ok('Houston 1940, 1950, 1960, 1980, 1990, 2000', r(HOU, 1940, 1950, 1960, 1980, 1990, 2000), [4, 3, 3, 10, 18, 26]); ok('Houston 1920, 1930', r(HOU, 1920, 1930), [9, 6])
    g, f = HOU[2025][0] - HOU[1970][0], HOU[2025][1] - HOU[1970][1]; ok('Houston grew by; percent of it foreign-born', (g, round(100 * f / g)), (1164366, 58))
    ok('United States foreign-born, 1970 and 2025, millions', (round(USA[1970][1] / 1e6, 1), round(USA[2025][1] / 1e6, 1)), (9.6, 50.4)); ok('Texas 1970 and 2025, percent', (round(pct(TEX[1970]), 1), round(pct(TEX[2025]), 1)), (2.8, 18.5))
    a = {n: (100 * CITY[1970, n][2] / CITY[1970, n][0], pct(ACS[2025, n])) for n in BIG}
    ok('biggest cities of 1970: all, share went up', (len(a), sum(y > x for x, y in a.values())), (50, 48)); ok('the two where it did not', sorted(n for n, (x, y) in a.items() if y <= x), ['Cleveland city, OH', 'Rochester city, NY'])
    ok('at least tripled', sum(y >= 3 * x for x, y in a.values()), 28)
    for n, w in (('New York city, NY', [18, 36]), ('Dallas city, TX', [2, 25]), ('Nashville-Davidson, TN', [1, 15])): ok(n, [round(x) for x in a[n]], w)
    # second way: the printed percent, native plus foreign-born, and another survey table
    ok('every city row: native and foreign-born give the total (3 off at most), printed percent is ours', all(abs(v[1] + v[2] - v[0]) <= 3 and abs(100 * v[2] / v[0] - v[3]) <= .051 for v in CITY.values()), True)
    q = {int(x['year']): x for x in csv.DictReader(open(f'{S}/acs_b05011_houston.tsv', encoding='utf-8'), delimiter='\t')}
    ok('table B05011 gives the same Houston counts, 2018 to 2025', all(int(x['foreign_born']) == HOU[y][1] == int(x['not_a_citizen']) + int(x['naturalized']) for y, x in q.items()) and len(q) == 7, True)
    ok('Houston 2025, percent of the foreign-born who are citizens', round(100 * int(q[2025]['naturalized']) / HOU[2025][1]), 36)
    ok('since 1980 no count of Houston is under 9 percent, since 2006 none under 27 or over 31', min(pct(v) for y, v in HOU.items() if y >= 1980) > 9 and all(27 < pct(v) < 31 for y, v in HOU.items() if y >= 2006), True)
    sp = ' '.join(open(f'{S}/johnson_speech_1965_10_03.txt', encoding='utf-8').read().split())
    for z in ('This bill that we will sign today is not a revolutionary bill. It does not affect the lives of millions.', 'It will not reshape the structure of our daily lives'): ok('in the speech', z in sp, True)
    land = re.search(r'Houston city, TX.*?\s([\d,]+)\s+([\d.]+)\s', open(f'{S}/census_1970_city_land_area.txt').read()); z = open(f'{S}/gazetteer_2025_houston.txt').read().split('\n')
    ok('Houston land, square miles, 1970 and 2025', (float(land[2]), float(dict(zip(z[0].split('|'), z[1].split('|')))['ALAND_SQMI'])), (433.9, 640.819))
    return bad
if __name__ == '__main__':
    t = tables(); bad = 0
    if '--check' in sys.argv:
        for n, x in t.items(): same = open(f'{T}/{n}', encoding='utf-8').read() == x; bad += not same; print('OK ' if same else 'BAD', 'table', n)
    else:
        os.makedirs(T, exist_ok=True)
        for n, x in t.items(): open(f'{T}/{n}', 'w', encoding='utf-8').write(x)
    bad += test(); print('ALL OK' if not bad else f'{bad} BAD'); sys.exit(1 if bad else 0)
