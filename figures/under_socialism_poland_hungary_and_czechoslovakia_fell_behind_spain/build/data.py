"""Reads the saved sources and makes every table. The only numbers typed in are the ones for East Germany."""
import json, os, re, html
from xlsx_read import sheets
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC, TAB = os.path.join(H, 'sources'), os.path.join(H, 'tables')
SOUTH = ['ESP', 'PRT', 'GRC']
SOC = ['CSK', 'SUN', 'HUN', 'POL', 'BGR', 'YUG', 'ALB', 'ROU']
NAME = dict(CSK='Czechoslovakia', SUN='Soviet Union', HUN='Hungary', POL='Poland', BGR='Bulgaria', YUG='Yugoslavia', ALB='Albania', ROU='Romania', ESP='Spain', PRT='Portugal', GRC='Greece')
EU11 = dict(SI='Slovenia', CZ='Czechia', LT='Lithuania', EE='Estonia', PL='Poland', HR='Croatia', RO='Romania', HU='Hungary', SK='Slovakia', LV='Latvia', BG='Bulgaria')
SOUTH_ES = dict(ES='Spain', PT='Portugal', EL='Greece')
# the World Bank's own list, World Development Report 1996, page ix
LEFT28 = 'ALB BGR HRV CZE HUN MKD POL ROU SVK SVN ARM AZE BLR EST GEO KAZ KGZ LVA LTU MDA RUS TJK TKM UKR UZB CHN MNG VNM'.split()
TURNED = ['VEN', 'BOL', 'ECU', 'NIC', 'NPL']; STAYED = ['CUB', 'PRK']
# East Germany has no row in the Maddison Project files. These come from two works read by hand (sources.tsv), in 1990 dollars:
# Maddison, The World Economy (2001), table A-d: output in million dollars / thousand people; The Conference Board 2015, by Our World in Data
EAST = [('Maddison, The World Economy, table A-d', 1950, 51412 / 18388 * 1000), ('Maddison, The World Economy, table A-d', 1990, 82177 / 16111 * 1000), ('Conference Board 2015', 1950, 2102), ('Conference Board 2015', 1989, 8422)]
PARTS = dict(CSK=['CZE', 'SVK'], SUN='RUS UKR BLR EST LVA LTU MDA GEO ARM AZE KAZ KGZ TJK TKM UZB'.split())
def mpd(f, *cols):
    out = [{} for _ in cols]
    for r in sheets(os.path.join(SRC, f), 'Full data')['Full data'][1:]:
        for d, vi in zip(out, cols):
            if len(r) > vi and isinstance(r[vi], float): d.setdefault(r[0], {})[int(r[2])] = r[vi]
    return out
def mpd2010():
    s = sheets(os.path.join(SRC, 'md2010_horizontal.xlsx'), 'PerCapita GDP')['PerCapita GDP']
    yr = next(r for r in s if sum(isinstance(x, float) and 1800 < x < 2010 for x in r) > 50)
    back = {v: k for k, v in NAME.items()}; back['Total Former USSR'] = 'SUN'; d = {}
    for r in s:
        if r and isinstance(r[0], str) and r[0].strip() in back:
            d[back[r[0].strip()]] = {int(y): v for y, v in zip(yr, r) if isinstance(y, float) and isinstance(v, float)}
    return d
def wb(f):
    d = {}
    for r in json.load(open(os.path.join(SRC, f)))[1]:
        if r['value'] is not None: d.setdefault(r['countryiso3code'], {})[int(r['date'])] = r['value']
    return d
def eurostat(f):
    d = json.load(open(os.path.join(SRC, f))); assert d['id'][-1] == 'time' and d['id'][-2] == 'geo'
    g, t = d['dimension']['geo']['category']['index'], d['dimension']['time']['category']['index']
    return {c: {int(y): d['value'][str(g[c] * len(t) + t[y])] for y in t if str(g[c] * len(t) + t[y]) in d['value']} for c in g}
class Data:
    def __init__(s):
        s.m, = mpd('mpd2020.xlsx', 3); s.m18c, s.m18 = mpd('mpd2018.xlsx', 3, 4); s.m10 = mpd2010()
        s.ppp = wb('wb_gdp_per_person_ppp_2021.json'); s.usd = wb('wb_gdp_per_person_2015usd.json'); s.pop = wb('wb_population.json')
        s.es = eurostat('eurostat_prc_ppp_ind_1.json'); s.es2 = eurostat('eurostat_nama_10_pc.json')
        c = json.load(open(os.path.join(SRC, 'wb_countries.json')))[1]
        s.real = {x['id'] for x in c if x['region']['value'] != 'Aggregates'}; s.wbname = {x['id']: x['name'] for x in c}
        s.south = {y: sum(s.m[c][y] for c in SOUTH) / 3 for y in range(1950, 2019)}
    def rel(s, c, y): return 100 * s.m[c][y] / s.south[y]
    def old_border(s, c, y):
        p = PARTS.get(c, [c]); return sum(s.ppp[x][y] * s.pop[x][y] for x in p) / sum(s.pop[x][y] for x in p)
def tables(D):
    T = {}; f0 = lambda v: '' if v is None else f'{v:.0f}'
    y3 = (1950, 1989, 2018)
    r = [['country', 'group', 'income_1950', 'income_1989', 'income_2018', 'times_1950_1989', 'south100_1950', 'south100_1989', 'south100_2018']]
    for c in SOUTH + SOC:
        v = [D.m[c][y] for y in y3]
        r.append([NAME[c], 'southern Europe' if c in SOUTH else 'socialist until about 1989', *map(f0, v), f'{v[1]/v[0]:.2f}', *[f'{D.rel(c, y):.1f}' for y in y3]])
    T['eleven_countries_1950_1989_2018.tsv'] = r
    T['every_year_1950_2018.tsv'] = [['year', *[NAME[c] for c in SOUTH + SOC], 'average_of_Spain_Portugal_Greece']] + [[str(y), *[f0(D.m[c].get(y)) for c in SOUTH + SOC], f'{D.south[y]:.1f}'] for y in range(1950, 2019)]
    # every European country with a number for 1950 and 1989, so that nobody can say the three were picked
    E = 'AUT BEL CHE CYP DEU DNK ESP FIN FRA GBR GRC IRL ISL ITA LUX MLT NLD NOR PRT SWE TUR'.split() + SOC
    r = [['code', 'socialist', 'income_1950', 'income_1989', 'times']]
    for c in sorted(E, key=lambda c: -D.m[c][1950]): r.append([c, 'yes' if c in SOC else 'no', f0(D.m[c][1950]), f0(D.m[c][1989]), f'{D.m[c][1989]/D.m[c][1950]:.2f}'])
    T['all_of_europe_1950_1989.tsv'] = r
    r = [['edition', 'country', 'south100_1950', 'south100_1989', 'fell_back']]
    for n, X in (('2010 edition (1990 dollars)', D.m10), ('2018 edition, growth series', D.m18), ('2018 edition, multiple benchmarks', D.m18c), ('2020 edition (used here)', D.m)):
        for c in SOC:
            a, b = (100 * X[c][y] / (sum(X[t][y] for t in SOUTH) / 3) for y in (1950, 1989)); r.append([n, NAME[c], f'{a:.0f}', f'{b:.0f}', 'yes' if b < a else 'no'])
    T['other_editions.tsv'] = r
    r = [['base_year', *[NAME[c] for c in SOC], '(country as percent of the average of Spain, Portugal and Greece)']]
    for y in (1913, 1929, 1937, 1950, 1955, 1960, 1965, 1970, 1975, 1980, 1989, 2000, 2010, 2018):
        s = sum(D.m[c][y] for c in SOUTH) / 3; r.append([str(y), *[f'{100*D.m[c][y]/s:.0f}' if y in D.m[c] else '' for c in SOC], ''])
    T['other_start_years.tsv'] = r
    r = [['country', 'group', 1995, 2004, 2024, 2025, 'change_1995_2025']]
    for g, S in (('former socialist, now in the EU', EU11), ('southern Europe', SOUTH_ES)):
        for c in sorted(S, key=lambda c: -D.es[c][2025]): r.append([S[c], g, *[D.es[c][y] for y in (1995, 2004, 2024, 2025)], D.es[c][2025] - D.es[c][1995]])
    T['eu_1995_2025.tsv'] = [[str(x) for x in a] for a in r]
    r = [['country', 'group', 'series', 'income_1990', 'lowest', 'lowest_year', 'income_2025', 'times_1990_2025']]
    for g, S in (('left the planned economy (World Bank list, 1996)', LEFT28), ('often named as turning to socialism after 1989 (our list)', TURNED), ('never left', STAYED), ('for comparison', ['ESP', 'PRT', 'GRC', 'USA', 'WLD', 'LCN'])):
        for c in S:
            X, n = (D.ppp, '2021 international dollars') if 2025 in D.ppp.get(c, {}) else (D.usd, '2015 US dollars')
            x = {y: v for y, v in X.get(c, {}).items() if y >= 1990}
            if not x: r.append([D.wbname[c], g, 'no number', '', '', '', '', '']); continue
            e = max(x); lo = min(x, key=x.get)
            r.append([D.wbname[c], g, n + ('' if e == 2025 else f', last year {e}'), f0(x.get(1990)), f0(x[lo]), str(lo), f0(x[e]), f'{x[e]/x[1990]:.2f}' if 1990 in x else ''])
    T['left_turned_stayed_1990_2025.tsv'] = r
    r = [['country', 'spain100_1929', 'spain100_1950', 'spain100_1973', 'spain100_1989']]
    for c in ('POL', 'HUN', 'CSK'): r.append([NAME[c], *[f"{100*D.m[c][y]/D.m['ESP'][y]:.0f}" for y in (1929, 1950, 1973, 1989)]])
    T['three_against_spain_1929_to_1989.tsv'] = r
    r = [['year', *[NAME[c] for c in SOUTH + SOC[:4]], 'all_four_ahead_of_all_three']]
    for y in range(1948, 1962):
        r.append([str(y), *[f0(D.m[c][y]) for c in SOUTH + SOC[:4]], 'yes' if min(D.m[c][y] for c in SOC[:4]) > max(D.m[c][y] for c in SOUTH) else 'no'])
    T['four_against_three_1948_1961.tsv'] = r
    r = [['source', 'year', 'east_germany', 'spain', 'spain100']]
    sp = {**{y: D.m10['ESP'][y] for y in (1950, 1989, 1990)}}
    for n, y, v in EAST: r.append([n, str(y), f0(v), f0(sp[y]), f'{100*v/sp[y]:.0f}'])
    T['east_germany_1950_1990.tsv'] = r
    r = [['country', 'income_1989', 'spain_1989', 'was_part_of']]
    for c, n, p in (('SVN', 'Slovenia', 'Yugoslavia'), ('EST', 'Estonia', 'Soviet Union')): r.append([n, f0(D.m[c][1989]), f0(D.m['ESP'][1989]), p])
    T['parts_ahead_of_spain_1989.tsv'] = r
    return T
def words():
    w = re.sub(r'\s+', ' ', open(os.path.join(SRC, 'world_bank_from_plan_to_market_1996_extract.txt'), encoding='utf8').read())
    e = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', open(os.path.join(SRC, 'eu_history_1970_79.html'), errors='replace').read())))
    return w, e
