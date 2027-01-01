#!/usr/bin/env python3
"""North Carolina and the other states: makes the tables from the saved Census files and tests every number that is used.
  python3 build/count.py            writes tables/*.tsv, then tests
  python3 build/count.py --check    writes nothing; fails (exit 1) when a number or a table has changed
Python 3, standard library only. Reads only sources/."""
import csv, os, re, sys
sys.dont_write_bytecode = True; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from xls import rows
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); S, T = os.path.join(ROOT, 'sources'), os.path.join(ROOT, 'tables')
N = 'North Carolina'; num = lambda x: round(float(str(x).replace(',', '')))
def census():
    """{(year, name): (people, native, foreign-born, printed percent)}; the workbook prints two years side by side"""
    out, yr = {}, None
    for r in rows(f'{S}/census_table_14_states.xls'):
        r = [str(x) for x in r] + [''] * 14; m = [re.match(r'(1[89]\d\d|2000)(\.0|\*)?$', r[k].strip()) for k in (1, 5)]
        if all(m): yr = [int(x[1]) for x in m]; continue
        for c, y in zip((1, 5), yr or []):
            name = re.sub(r'\.{3,}.*', '', r[0].strip('. \xa0')).strip(); v = [x.replace(',', '') for x in r[c:c + 4]]
            if name and all(re.fullmatch(r'\d+(\.\d+)?', x) for x in v): out[y, name] = (num(v[0]), num(v[1]), num(v[2]), round(float(v[3]), 1))
    return out
CEN = census()
def acs():
    """{(year, name): (people, foreign-born, margin of the share in points)} from table B05003: men and women, under 18 and over"""
    o = {}
    for r in csv.DictReader(open(f'{S}/acs_b05003_rows.tsv', encoding='utf-8'), delimiter='\t'):
        e = lambda i: int(r[f'E{i:03}']); p = e(1); assert p == e(2) + e(13) == sum(e(i) for i in (4, 5, 9, 10, 15, 16, 20, 21)), r['name']
        o[int(r['year']), r['name']] = (p, sum(e(i) for i in (5, 10, 16, 21)), 100 * sum(int(r[f'M{i:03}']) ** 2 for i in (5, 10, 16, 21)) ** .5 / p)
    return o
ACS = acs(); pct = lambda v: 100 * v[1] / v[0]
STATES = sorted({n for y, n in ACS if y == 2025} - {'United States', 'District of Columbia'})
def series(name): return {y: (v[0], v[2]) for (y, n), v in sorted(CEN.items()) if n == name} | {y: v for (y, n), v in sorted(ACS.items()) if n == name}
NC = series(N); USA = series('United States')
CENSUSES = range(1850, 2001, 10); share = lambda y, n: 100 * CEN[y, n][2] / CEN[y, n][0]
THEN = {n: share(1970, n) for n in STATES}; NOW = {n: pct(ACS[2025, n]) for n in STATES}
def tables():
    t = {}; src = lambda y: 'census' if y <= 2000 else 'survey'
    rowset = lambda s: [[y, v[0], v[1], f'{pct(v):.2f}', f'{v[2]:.2f}' if len(v) > 2 else '', src(y)] for y, v in s.items()]
    head = ['year', 'people', 'foreign_born', 'percent_foreign_born', 'margin_in_points', 'census_or_survey']
    t['1_north_carolina_1850_to_2025.tsv'] = [head] + rowset(NC)
    t['2_fifty_states_1970_and_2025.tsv'] = [['state', 'percent_foreign_born_1970', 'percent_foreign_born_2025', 'margin_2025_in_points', 'times_as_high', 'foreign_born_1970', 'foreign_born_2025']] + [[n, f'{THEN[n]:.2f}', f'{NOW[n]:.2f}', f'{ACS[2025, n][2]:.2f}', f'{NOW[n] / THEN[n]:.1f}', CEN[1970, n][2], ACS[2025, n][1]] for n in sorted(STATES, key=lambda n: -NOW[n] / THEN[n])]
    t['3_every_state_every_census_1850_to_2000_percent.tsv'] = [['state'] + list(CENSUSES)] + [[n] + [f'{share(y, n):.2f}' if (y, n) in CEN else '' for y in CENSUSES] for n in STATES]
    t['4_united_states_1850_to_2025.tsv'] = [head] + rowset(USA)
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in t.items()}
def test():
    bad = 0
    def ok(what, got, want):
        nonlocal bad; good = got == want; bad += not good; print('OK ' if good else 'BAD', what, got, '' if good else f'expected {want}')
    r = lambda *ys: [round(pct(NC[y])) for y in ys]; one = lambda y: round(NC[y][0] / NC[y][1])
    ok('one in how many, 1970 and 2025', (one(1970), one(2025)), (178, 10)); ok('people born abroad, 1970 and 2025', (NC[1970][1], NC[2025][1]), (28620, 1105839))
    ok('percent, 1970 and 2025', (round(pct(NC[1970]), 1), round(pct(NC[2025]), 1)), (0.6, 9.9)); ok('of 1,000 people, 1970 and 2025', (round(10 * pct(NC[1970])), round(10 * pct(NC[2025]))), (6, 99))
    ok('percent 1980, 1990, 2000, 2010, 2025', r(1980, 1990, 2000, 2010, 2025), [1, 2, 5, 8, 10])
    early = [y for y in CENSUSES if y <= 1970]; ok('thirteen censuses 1850 to 1970, the highest share', (len(early), round(max(pct(NC[y]) for y in early), 2)), (13, 0.56))
    ok('states under 1 percent in every census to 1970', [n for n in STATES if all(share(y, n) < 1 for y in early if (y, n) in CEN)], [N])
    ok('smallest share of all states counted, 1850 to 1940', all(min((share(y, n), n) for n in STATES if (y, n) in CEN)[1] == N for y in range(1850, 1941, 10)), True)
    ok('not the smallest in 1950, 1960, 1970', [min((share(y, n), n) for n in STATES)[1] == N if y > 1950 else min((share(y, n), n) for n in STATES if (y, n) in CEN)[1] == N for y in (1950, 1960, 1970)], [False] * 3)
    ok('states, higher in 2025 than in 1970; the one that is not', (len(STATES), sum(NOW[n] > THEN[n] for n in STATES), [n for n in STATES if NOW[n] <= THEN[n]]), (50, 49, ['Montana']))
    ok('five states that multiplied most', [(n, round(THEN[n], 1), round(NOW[n], 1)) for n in sorted(STATES, key=lambda n: -NOW[n] / THEN[n])[:5]], [(N, .6, 9.9), ('Georgia', .7, 11.7), ('Tennessee', .5, 6.8), ('Arkansas', .4, 5.7), ('South Carolina', .6, 6.6)])
    ok('states that rose by more points; states with a larger share in 2025', (sum(NOW[n] - THEN[n] > NOW[N] - THEN[N] for n in STATES), sum(NOW[n] > NOW[N] for n in STATES)), (12, 19))
    close = [n for n in STATES if 0 < NOW[n] - THEN[n] <= ACS[2025, n][2]]; ok('states whose rise is inside the margin of 2025', close, CLOSE)
    g, f = NC[2025][0] - NC[1970][0], NC[2025][1] - NC[1970][1]; ok('North Carolina grew by; percent of it born abroad', (g, round(100 * f / g)), (6115932, 18))
    ok('United States, percent, 1970 and 2025', (round(pct(USA[1970]), 1), round(pct(USA[2025]), 1)), (4.7, 14.7))
    ok('margin of North Carolina in 2025, points; 2024 and 2025 percent', (round(NC[2025][2], 2), round(pct(NC[2024]), 2), round(pct(NC[2025]), 2)), (0.19, 9.90, 9.88))
    # second way: the printed percent, native plus foreign-born, and another survey table
    ok('every row used: native and foreign-born give the total (3 off at most), printed percent is ours', all(abs(v[1] + v[2] - v[0]) <= 3 and abs(100 * v[2] / v[0] - v[3]) <= .051 for (y, n), v in CEN.items() if n in STATES), True)
    q = {int(x['year']): x for x in csv.DictReader(open(f'{S}/acs_b05011_north_carolina.tsv', encoding='utf-8'), delimiter='\t')}
    ok('table B05011 gives the same counts, 2018 to 2025', all(int(x['foreign_born']) == NC[y][1] == int(x['not_a_citizen']) + int(x['naturalized']) for y, x in q.items()) and len(q) == 7, True)
    ok('2025, naturalized citizens; percent of the foreign-born', (int(q[2025]['naturalized']), round(100 * int(q[2025]['naturalized']) / NC[2025][1])), (483313, 44))
    return bad
CLOSE = []
if __name__ == '__main__':
    t = tables(); bad = 0
    if '--check' in sys.argv:
        for n, x in t.items(): same = open(f'{T}/{n}', encoding='utf-8').read() == x; bad += not same; print('OK ' if same else 'BAD', 'table', n)
    else:
        os.makedirs(T, exist_ok=True)
        for n, x in t.items(): open(f'{T}/{n}', 'w', encoding='utf-8').write(x)
    bad += test(); print('ALL OK' if not bad else f'{bad} BAD'); sys.exit(1 if bad else 0)
