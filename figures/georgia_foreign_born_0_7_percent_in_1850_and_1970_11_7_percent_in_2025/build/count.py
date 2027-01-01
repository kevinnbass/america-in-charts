#!/usr/bin/env python3
"""Foreign-born share of Georgia, 1850 to 2025: makes the tables from sources/ and checks every number of the page and the cards.
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables and with the numbers used; exit 1 on any difference"""
import csv, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from xls import sheet
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/sources/{n}', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t'))
def census():
    """{area: {year: (foreign-born, all residents)}} from the Census Bureau's table 14, two years side by side in each block"""
    C = sheet(f'{ROOT}/sources/census_table_14_states.xls'); out = {'Georgia': {}, 'United States': {}}; years = {}
    for r in range(1 + max(k[0] for k in C)):
        name = str(C.get((r, 0), '')).strip('. \xa0')
        if name.startswith('Region, division'): years = {c: int(float(str(C[r, c]).strip('*'))) for c in (1, 5)}
        if name in out:
            for c, y in years.items():
                total, native, foreign = (int(C[r, c + i]) for i in range(3)); assert native + foreign == total, (name, y); out[name][y] = (foreign, total)
    return out
def survey():
    """{area: {year: 23 cells of table B05003}}; every inner sum of the table must hold"""
    out = {'Georgia': {}, 'United States': {}}
    for q in tsv('acs_b05003_rows.tsv'):
        v = [0] + [int(q[f'B05003_{i:03}']) for i in range(1, 24)]
        assert v[1] == v[2] + v[13] and v[2] == v[3] + v[8] and v[13] == v[14] + v[19] and all(v[k] == v[k + 1] + v[k + 2] for k in (3, 5, 8, 10, 14, 16, 19, 21)), q['year']
        out[q['area']][int(q['year'])] = v
    return out
CE, SU = census(), survey()
born = lambda v: (v[5] + v[10] + v[16] + v[21], v[1])
def series(area): return {**CE[area], **{y: born(v) for y, v in SU[area].items()}}
GA, US = series('Georgia'), series('United States')
pct = lambda p: 100 * p[0] / p[1]
def share(area, year): return pct((GA if area == 'Georgia' else US)[year])
def groups(y):
    v = SU['Georgia'][y]; n = born(v)[0]; z = v[6] + v[11] + v[17] + v[22]
    return {'children_under_18': (v[5] + v[16], v[3] + v[14]), 'adults': (v[10] + v[21], v[8] + v[19]), 'naturalized_among_foreign_born': (z, n), 'not_citizens_among_foreign_born': (n - z, n)}
def kind(y): return 'census, every resident' if y < 1950 else 'census, sample' if y <= 2000 else 'survey, households only' if y == 2005 else 'survey'
def free():
    return {int(q['year']): (int(q['white']) + int(q['black_free']) + int(q['american_indian'].replace('NA', '0')), int(q['black_slave']), int(q['all_residents'])) for q in tsv('census_georgia_race_1850_1860.tsv')}
def tables():
    T = {'1_georgia_every_year_1850_to_2025.tsv': [['year', 'foreign_born', 'all_residents', 'percent', 'counted_by']] + [[y, *p, f'{pct(p):.2f}', kind(y)] for y, p in sorted(GA.items())],
         '2_georgia_and_the_united_states_percent.tsv': [['year', 'georgia_percent', 'united_states_foreign_born', 'united_states_all_residents', 'united_states_percent']] + [[y, f'{pct(GA[y]):.2f}', *p, f'{pct(p):.2f}'] for y, p in sorted(US.items())],
         '3_georgia_by_age_and_citizenship.tsv': [['year', 'group', 'count', 'out_of', 'percent']] + [[y, g, *p, f'{pct(p):.1f}'] for y in (2018, 2024, 2025) for g, p in groups(y).items()]}
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in T.items()}
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    r1 = lambda *y: [f'{share("Georgia", a):.1f}' for a in y]
    ok('the years there are', sorted(GA) == list(range(1850, 2001, 10)) + [y for y in range(2005, 2026) if y != 2020])
    ok('Georgia 1850, 1970 and 2025, counts', [GA[y] for y in (1850, 1970, 2025)], [(6488, 906185), (32988, 4589569), (1326029, 11302748)])
    ok('Georgia, percent, 1850 to 1970', r1(*range(1850, 1971, 10)), '0.7 1.1 0.9 0.7 0.7 0.6 0.6 0.6 0.5 0.4 0.5 0.6 0.7'.split())
    ok('Georgia, percent, 1980, 1990, 2000', r1(1980, 1990, 2000), ['1.7', '2.7', '7.1'])
    ok('Georgia, percent, 2005 to 2019', r1(*range(2005, 2020)), '9.0 9.2 9.1 9.4 9.4 9.7 9.6 9.5 9.7 9.9 10.0 10.1 10.2 10.1 10.3'.split())
    ok('Georgia, percent, 2021 to 2025', r1(*range(2021, 2026)), '10.0 10.7 11.6 11.9 11.7'.split())
    ok('United States 1970 and 2025', [f'{share("United States", y):.1f}' for y in (1970, 2025)], ['4.7', '14.7'])
    ok('times as high, 1970 to 2025, Georgia and country', [round(share(a, 2025) / share(a, 1970), 1) for a in ('Georgia', 'United States')], [16.3, 3.1])
    ok('points up to 2025 from 1970 and from 2000', [f'{share("Georgia", 2025) - share("Georgia", y):.1f}' for y in (1970, 2000)], ['11.0', '4.7'])
    up, grew = GA[2025][0] - GA[1970][0], GA[2025][1] - GA[1970][1]; ok('growth since 1970, foreign-born part of it, percent', (grew, up, round(100 * up / grew)), (6713179, 1293041, 19))
    f = free(); ok('1850 and 1860: free and enslaved people add up to all residents', all(a + b == c == GA[y][1] for y, (a, b, c) in f.items()))
    ok('enslaved people, 1850 and 1860', [f[y][1] for y in f], [381682, 462198]); ok('enslaved people, percent of Georgia, 1850', round(100 * f[1850][1] / f[1850][2]), 42)
    ok('foreign-born against free people only, 1850 and 1860', [f'{100 * GA[y][0] / f[y][0]:.1f}' for y in (1850, 1860)], ['1.2', '2.0'])
    g = {y: {k: f'{pct(p):.1f}' for k, p in groups(y).items()} for y in (2018, 2025)}
    ok('adults and children, 2018 and 2025', [g[y][k] for k in ('adults', 'children_under_18') for y in g], ['12.4', '14.1', '2.7', '3.3'])
    ok('naturalized and not citizens, 2025', [groups(2025)[k][0] for k in ('naturalized_among_foreign_born', 'not_citizens_among_foreign_born')] + [g[2025]['naturalized_among_foreign_born']], [673281, 652748, '50.8'])
    m = {int(q['year']): q for q in tsv('acs_b05002_georgia_margins.tsv')}
    ok('the second table of the survey gives the same people', all((int(q['foreign_born_B05002_E013']), int(q['all_residents_B05002_E001'])) == GA[y] and int(q['naturalized_B05002_E014']) == groups(y)['naturalized_among_foreign_born'][0] for y, q in m.items()))
    ok('2024 to 2025 and the margins of both years', (GA[2025][0] - GA[2024][0], m[2024]['margin_of_error_B05002_M013'], m[2025]['margin_of_error_B05002_M013']), (-7148, '25980', '31010'))
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
