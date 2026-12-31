#!/usr/bin/env python3
"""Half of Americans 25 to 34 owned homes in 1980, and in 2026 it is 30 percent: makes the tables from the saved sources.
  python3 build/count.py                  writes tables/*.tsv
  python3 build/count.py --check          makes the tables again and compares them, tests the main numbers a second way, compares each number in the tables of README.md with its own cell, makes the counted sentences of README.md and ALT.txt again, and compares the other numbers above "## Sources" with a fixed list
  python3 build/count.py --papers FOLDER  counts 1980 and 2026 again from the two raw federal files in FOLDER, 80PUMS_B.ZIP and asecpub26csv.zip (needs numpy)
Reads only this folder, or FOLDER. The files people_by_age_home_and_place.tsv and married_25_to_34.tsv in sources/ were made by count_census.py, count_people.py, count_acs.py and count_married.py from the raw files named in sources.tsv."""
import csv, os, re, sys, zipfile
import xml.etree.ElementTree as X
from collections import defaultdict
sys.dont_write_bytecode = True
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); S, T = os.path.join(ROOT, 'sources'), os.path.join(ROOT, 'tables')
read = lambda p: open(p, encoding='utf-8').read()
OWN, RENT, HEAD = (1,), (2, 3), ('householder', 'spouse')
AGES = ((18, 24), (18, 34), (25, 34), (30, 34), (35, 44), (45, 54), (55, 64), (65, 80))            # 80 stands for 80 and older

def people():
    """(year, file) -> (age, tenure, place) -> [people, person records]; people in group quarters are left out"""
    d = defaultdict(lambda: defaultdict(lambda: [0.0, 0]))
    for r in csv.DictReader(open(f'{S}/people_by_age_home_and_place.tsv', encoding='utf-8'), delimiter='\t'):
        if r['place'] != 'group quarters':
            v = d[int(r['year']), r['file']][int(r['age']), int(r['tenure']), r['place']]; v[0] += float(r['people']); v[1] += int(r['records'])
    return d
def total(y, lo, hi, ten=None, place=None, k=0): return sum(v[k] for (a, t, p), v in y.items() if lo <= a <= hi and (ten is None or t in ten) and (place is None or p in place))
def share(y, lo, hi, ten, place): return 100 * total(y, lo, hi, ten, place) / total(y, lo, hi)
name = lambda a: f'{a[0]}_to_{a[1]}' if a[1] < 80 else '65_and_older'
FILE = {'census': 'census, one in a hundred', 'basic': 'Current Population Survey, March', 'asec': 'Current Population Survey, March supplement', 'acs': 'American Community Survey'}

def sheet(path):
    """rows of the first sheet of a workbook: number -> column letter -> text"""
    N = '{http://schemas.openxmlformats.org/spreadsheetml/2006/main}'; z = zipfile.ZipFile(path); out = {}
    ss = [''.join(t.text or '' for t in s.iter(N + 't')) for s in X.fromstring(z.read('xl/sharedStrings.xml'))]
    for r in X.fromstring(z.read('xl/worksheets/sheet1.xml')).iter(N + 'row'):
        o = {}
        for c in r.iter(N + 'c'):
            v = c.find(N + 'v')
            if v is not None: o[re.match('[A-Z]+', c.get('r'))[0]] = ss[int(v.text)] if c.get('t') == 's' else v.text
        out[int(r.get('r'))] = o
    return out
def rates():
    """the official count of households, table 12: year -> group -> (households, owners), thousands; a revised year takes the revised column"""
    d, cur = defaultdict(dict), []
    for o in sheet(f'{S}/hvs_histtab12.xlsx').values():
        a = o.get('A', '')
        if a.startswith('Age of House'): cur = [(k, int(v[:4])) for k, v in o.items() if k != 'A']
        m = re.match(r'[.…]*(Less than 25|25 to 29|30 to 34|Less than 35|35 to 44|65 years and over)', a)
        if m:
            for k, y in cur:
                if k in o: d[y][m[1]] = (float(o[k]), float(o[chr(ord(k) + 1)]))
    return d
def income():
    """median income of households headed by somebody 25 to 34, dollars of the year; where a year stands twice, the first line, the newer method"""
    d, on = {}, False
    for o in sheet(f'{S}/h10ar.xlsx').values():
        a = o.get('A', '')
        if re.match(r'\d+ to \d+ Years|65 Years', a): on = a.startswith('25 to 34')
        if on and re.match(r'(19|20)\d\d', a): d.setdefault(int(a[:4]), int(float(o['C'])))
    return d
def price(): return {int(o['A']): int(float(o['B'])) for o in sheet(f'{S}/nrs_price_cust.xlsx').values() if re.fullmatch(r'(19|20)\d\d', o.get('A', '')) and 'B' in o}
def married(): return {(int(r['year']), r['married']): (int(r['people_25_to_34']), int(r['owners']), int(r['records'])) for r in csv.DictReader(open(f'{S}/married_25_to_34.tsv', encoding='utf-8'), delimiter='\t')}

def tables():
    P = people(); yrs = sorted(P, key=lambda k: (k[1] == 'acs', k[0])); t = {}
    t['1_owners_by_age_1980_2026.tsv'] = [['year', 'file'] + [f'percent_owners_{name(a)}' for a in AGES] + ['people_25_to_34', 'owners_25_to_34', 'records_25_to_34']] + [
        [y[0], FILE[y[1]]] + [f'{share(P[y], *a, OWN, HEAD):.1f}' for a in AGES] + [f'{total(P[y], 25, 34):.0f}', f'{total(P[y], 25, 34, OWN, HEAD):.0f}', total(P[y], 25, 34, k=1)] for y in yrs]
    t['2_where_people_25_to_34_live.tsv'] = [['year', 'file', 'percent_own', 'percent_rent', 'percent_in_their_parents_home', 'percent_unmarried_partner_of_the_householder_owned_home', 'percent_unmarried_partner_rented_home', 'percent_with_others', 'percent_own_with_partners', 'percent_rent_with_partners']] + [
        [y[0], FILE[y[1]]] + [f'{share(P[y], 25, 34, a, b):.1f}' if not ('partner' in b and (y[0] < 1990 or y[1] == 'basic')) else '' for a, b in ((OWN, HEAD), (RENT, HEAD), (None, ('child',)), (OWN, ('partner',)), (RENT, ('partner',)), (None, ('other',)), (OWN, HEAD + ('partner',)), (RENT, HEAD + ('partner',)))] for y in yrs]
    R = rates(); add = lambda y, g: [sum(R[y][x][i] for x in g) for i in (0, 1)]
    t['3_official_rate_households_1982_2025.tsv'] = [['year', 'percent_owners_householder_under_35', '25_to_34', '35_to_44', '65_and_older']] + [
        [y] + [f'{100 * b / a:.1f}' for g in (['Less than 35'], ['25 to 29', '30 to 34'], ['35 to 44'], ['65 years and over']) for a, b in [add(y, g)]] for y in sorted(R)]
    M = married(); rows = []
    for y in (1980, 2000, 2026):
        m, n = M[y, 'married'], M[y, 'not married']; s = m[0] / (m[0] + n[0]); m0, n0 = M[1980, 'married'], M[1980, 'not married']; s0 = m0[0] / (m0[0] + n0[0])
        rows.append([y, f'{100 * s:.1f}', f'{100 * m[1] / m[0]:.1f}', f'{100 * n[1] / n[0]:.1f}', f'{100 * (m[1] + n[1]) / (m[0] + n[0]):.1f}', f'{100 * (s * m0[1] / m0[0] + (1 - s) * n0[1] / n0[0]):.1f}', f'{100 * (s0 * m[1] / m[0] + (1 - s0) * n[1] / n[0]):.1f}', m[2] + n[2]])
    t['4_married_or_not_25_to_34.tsv'] = [['year', 'percent_married', 'percent_owners_among_the_married', 'percent_owners_among_the_others', 'percent_owners_all', 'if_only_the_share_married_had_changed_since_1980', 'if_only_the_owners_in_each_group_had_changed_since_1980', 'records']] + rows
    I, C = income(), price(); t['5_price_and_income_1967_2025.tsv'] = [['year', 'median_price_of_a_new_house', 'median_income_householder_25_to_34', 'years_of_income']] + [[y, C[y], I[y], f'{C[y] / I[y]:.2f}'] for y in sorted(I) if y in C]
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in t.items()}

def said():
    """what README.md and ALT.txt say, from the counts: tables cell by cell, sentences word for word"""
    P, M, R = people(), married(), rates(); I, C = income(), price(); c, l = (1980, 'census'), (2026, 'asec'); y25 = (25, 34); old = (65, 80)
    y = lambda n: (n, 'census' if n < 1994 else 'basic' if n < 1998 else 'asec'); s = lambda n, a=y25, t=OWN, p=HEAD: share(P[y(n)], *a, t, p); two = lambda f: (f'{f(1980):.1f}%', f'{f(2026):.1f}%')
    q = lambda n, g=('Less than 35',): 100 * sum(R[n][x][1] for x in g) / sum(R[n][x][0] for x in g); g = ('25 to 29', '30 to 34'); mil = lambda k: abs(total(P[l], 25, 34, k, HEAD if k else None) - total(P[c], 25, 34, k, HEAD if k else None)) / 1e6
    ms = lambda n: M[n, 'married'][0] / (M[n, 'married'][0] + M[n, 'not married'][0]); mo = lambda n, k='married': M[n, k][1] / M[n, k][0]; mix = lambda a, b: 100 * (ms(a) * mo(b) + (1 - ms(a)) * mo(b, 'not married')); both = HEAD + ('partner',)
    f0, f1, only_m, only_o = mix(1980, 1980), mix(2026, 2026), mix(2026, 1980), mix(1980, 2026); part = sorted((100 * (f0 - only_m) / (f0 - f1), 100 * (only_o - f1) / (f0 - f1)))
    cps = {k[0]: share(P[k], *y25, OWN, HEAD) for k in P if k[1] != 'acs'}; low = min(cps, key=cps.get); acs = share(P[2024, 'acs'], *y25, OWN, HEAD); gap = lambda n: s(n, old) - s(n)
    cells = {name(a).replace('_', ' '): two(lambda n: s(n, a)) for a in ((18, 24), y25, (35, 44), (45, 54), (55, 64), old)}
    cells |= {'Own': two(s), 'Rent': two(lambda n: s(n, y25, RENT)), "In their parents' home": two(lambda n: s(n, y25, None, ('child',))), 'Married': two(lambda n: 100 * ms(n)), 'Owners among the married': two(lambda n: 100 * mo(n)), 'Owners among the others': two(lambda n: 100 * mo(n, 'not married'))}
    readme = [f"In 1980, {s(1980):.0f}% of Americans 25 to 34 owned their home. In 2026 it was {s(2026):.0f}%. That age group had {mil(None):.0f} million more people by then, and {mil(OWN):.0f} million fewer owners.",
        f'Americans 65 and older went from {s(1980, old):.0f}% to {s(2026, old):.0f}%.',
        f'1980 to 2026: ages 25 to 34 fall from {s(1980):.0f} to {s(2026):.0f} percent, 65 and older rise from {s(1980, old):.0f} to {s(2026, old):.0f} percent',
        f'On this chart the low for ages 25 to 34 was {cps[low]:.1f}% in {low}.',
        f'With unmarried partners of the householder {s(2026, y25, OWN, both):.1f}% own and {s(2026, y25, RENT, both):.1f}% rent in 2026.',
        f'Among households headed by someone under 35 it was {q(1982):.1f}% in 1982, {q(1994):.1f}% in 1994, {q(2004):.1f}% in 2004 and {q(2025):.1f}% in 2025.',
        f'Of all adults under 35, {s(1994, (18, 34)):.1f}% owned in 1994 and {s(2025, (18, 34)):.1f}% in 2025.',
        f'With the married share of 2026 and the ownership rates of 1980, {only_m:.1f}% would own. With the married share of 1980 and the rates of 2026 it would be {only_o:.1f}%.',
        f'on paper the smaller married share accounts for {part[0]:.0f}% to {part[1]:.0f}% of the fall',
        f'cost {C[1980] / I[1980]:.1f} times the median income of a household headed by somebody 25 to 34 in 1980, and {C[2025] / I[2025]:.1f} times in 2025. In 2004 it was {C[2004] / I[2004]:.1f} times, and {s(2004):.1f}% owned.',
        f'Nearly half of the fall came before 1990: {s(1980):.1f}% in 1980, {s(1990):.1f}% in 1990.',
        f'The share rose from {s(2016):.1f}% in 2016 to {s(2023):.1f}% in 2023 and fell to {s(2026):.1f}% in 2026. 2016 and 2026 are {s(2026) - s(2016):.1f} points apart',
        f'The official rate for householders 25 to 34 went from {q(1982, g):.1f}% in 1982 to {q(2025, g):.1f}% in 2025.', f'With them 2026 is {s(2026, y25, OWN, both):.1f}%.',
        f'has {acs:.1f}% for 2024', f"The card's survey has {s(2024):.1f}% for that year."]
    alt = [f'The line for ages 25 to 34 falls from {s(1980):.0f}% in 1980 to {s(1990):.0f}% in 1990, is at {s(2005):.0f}% in 2005, drops to its low of {cps[low]:.0f}% in {low}, is at {s(2023):.0f}% in 2023 and ends at {s(2026):.0f}% in 2026.',
        f'The line for people 65 and older rises from {s(1980, old):.0f}% in 1980 to {s(2026, old):.0f}% in 2026.', f'the gap was {gap(1980):.0f} points in 1980, in 2026 it is {gap(2026):.0f}.', f'Half of Americans 25 to 34 owned homes in 1980. 2026: {s(2026):.0f}%']
    return cells, readme, alt
README_REST = '25 34 1980 2026 30 65 1980 1990 25 34 25 44 1980 2000 1980 1900 1995 54 1980 35 36 2025 1980 2014 2026 2016 2026 0.6 1980 1990 1994 0.2'.split()   # title, headings, the two papers, the standard errors
ALT_REST = '1980 2026 1980 1990 1981 1989 1991 1993 1980 1990'.split()
def check():
    bad = 0
    def ok(what, a, b=True):
        nonlocal bad; good = a == b; bad += not good; print('OK  ' if good else 'BAD ', what if len(what) < 150 else what[:147] + '...', '' if a is True else a, '' if good else f'wanted {b}')
    for n, x in tables().items(): ok('table made again, same text: ' + n, os.path.exists(f'{T}/{n}') and read(f'{T}/{n}') == x)
    P, r1 = people(), lambda y, *a: round(share(P[y], *a), 1); c, l = (1980, 'census'), (2026, 'asec')
    ok('owners 25 to 34, 1980 and 2026', [r1(c, 25, 34, OWN, HEAD), r1(l, 25, 34, OWN, HEAD)], [51.2, 29.6]); ok('owners 65 and older', [r1(c, 65, 80, OWN, HEAD), r1(l, 65, 80, OWN, HEAD)], [66.0, 74.7]); ok('owners 35 to 44', [r1(c, 35, 44, OWN, HEAD), r1(l, 35, 44, OWN, HEAD)], [72.4, 55.7])
    ok('every group under 65 fell, only 65 and older rose', [share(P[l], *a, OWN, HEAD) > share(P[c], *a, OWN, HEAD) for a in AGES], [False] * 7 + [True])
    cps = {y[0]: share(P[y], 25, 34, OWN, HEAD) for y in P if y[1] != 'acs'}; ok('highest and lowest year, 25 to 34', [max(cps, key=cps.get), min(cps, key=cps.get)], [1980, 2016]); ok('2016 and 2026 are 0.8 points apart', round(cps[2026] - cps[2016], 1), 0.8); ok('2026 is below every year before 2016', all(cps[2026] < v for y, v in cps.items() if y < 2016))
    ok('more people, fewer owners, millions', [round((total(P[l], 25, 34) - total(P[c], 25, 34)) / 1e6), round((total(P[c], 25, 34, OWN, HEAD) - total(P[l], 25, 34, OWN, HEAD)) / 1e6)], [9, 5])
    ok('in their parents home', [r1(c, 25, 34, None, ('child',)), r1(l, 25, 34, None, ('child',))], [8.2, 17.9])
    ok('second survey, 2024, within 3 points of the first', abs(share(P[2024, 'acs'], 25, 34, OWN, HEAD) - cps[2024]) < 3); ok('people in 1980 and 2024, millions, all ages, in households', [round(total(P[c], 0, 80) / 1e6), round(total(P[2024, 'acs'], 0, 80) / 1e6)], [221, 332])
    us = re.search(r'^US +(.*)$', read(f'{S}/census_ownerchar_1980.txt'), re.M)[1].split(); hh = lambda lo, hi: 100 * total(P[c], lo, hi, OWN, HEAD[:1]) / total(P[c], lo, hi, None, HEAD[:1])
    ok('1980 households against the printed census table (all, under 35, 65 and older), within 1.2 points', all(abs(a - float(b[:-1])) < 1.2 for a, b in ((hh(0, 80), us[0]), (hh(0, 34), us[6]), (hh(65, 80), us[7]))))
    R = rates(); q = lambda y: round(100 * R[y]['Less than 35'][1] / R[y]['Less than 35'][0], 1); ok('official rate under 35: 1982, 1994, 2004, 2025', [q(1982), q(1994), q(2004), q(2025)], [41.2, 37.3, 43.1, 37.0]); ok('its two age groups add up', all(abs(sum(R[y][g][1] for g in ('Less than 25', '25 to 29', '30 to 34')) - R[y]['Less than 35'][1]) < 3 for y in R))
    M = married(); ok('married file and people file agree, 25 to 34', [round(100 * sum(M[y, k][1] for k in ('married', 'not married')) / sum(M[y, k][0] for k in ('married', 'not married')), 1) for y in (1980, 2026)], [r1(c, 25, 34, OWN, HEAD), r1(l, 25, 34, OWN, HEAD)])
    ok('adults under 35 who own, 1994 and 2025', [r1((1994, 'basic'), 18, 34, OWN, HEAD), r1((2025, 'asec'), 18, 34, OWN, HEAD)], [26.8, 19.9])
    I, C = income(), price(); ok('price in years of income, 1980 and 2025', [round(C[y] / I[y], 1) for y in (1980, 2025)], [3.3, 4.4])
    num = lambda s: [x.rstrip('.,') for x in re.findall(r'(?<![\w.])\d[\d.,]*', s)]; cells, sr, sa = said(); page, alt = read(f'{ROOT}/README.md'), read(f'{ROOT}/ALT.txt')
    body = re.sub(r'`[^`]*`|\(CARD\.png\)', '', page.split('## Sources')[0]); grid = [[x.strip() for x in q.strip('|').split('|')] for q in body.split('\n') if q.startswith('|')]; got = [(r[0], tuple(r[1:])) for r in grid if any('%' in x for x in r)]
    ok('README tables, every line there once', sorted(k for k, _ in got), sorted(cells))
    for k, v in got: ok(f'README table, {k}: 1980 and 2026', v, cells.get(k))
    ok('README tables, heads', [r[1:] for r in grid if '1980' in ' '.join(r)], [['Owners 1980', 'Owners 2026'], ['1980', '2026'], ['1980', '2026']])
    def rest(what, text, sentences, left):
        for q in sentences: ok(f'{what}: {q}', text.count(q), 1); text = text.replace(q, ' ', 1)
        ok(f'{what}: the other numbers', num(text), left)
    ok('the first lines of README.md, number by number', num(page.split('![')[0]), ['25', '34', '1980', '2026', '30', '1980', '51', '25', '34', '2026', '30', '9', '5', '65', '66', '75', '65'])
    rest('README', '\n'.join(q for q in body.split('\n') if not q.startswith('|')), sr, README_REST); rest('ALT.txt', alt, sa, ALT_REST)
    print('CHECK OK' if not bad else f'{bad} BAD'); return bad
def papers(folder):
    import tempfile, subprocess, numpy as np; sys.path.insert(0, os.path.join(ROOT, 'build')); bad = 0
    from count_people import num, lines
    P = people(); a80 = [0, 0]; z = zipfile.ZipFile(f'{folder}/80PUMS_B.ZIP')                      # 1980, record by record
    for n in z.namelist():
        if 'XPR' in n.upper(): continue
        own = False
        for s in z.read(n).split(b'\n'):
            if s[:1] == b'H': own = s[28:29] == b'1'
            elif s[:1] == b'P' and b'25' <= s[7:9] <= b'34' and s[1:3] < b'10': a80[0] += 100; a80[1] += 100 * (own and s[1:3] in (b'00', b'01'))
    z = zipfile.ZipFile(f'{folder}/asecpub26csv.zip'); rows = lambda k: csv.DictReader(l.decode() for l in z.open(next(n for n in z.namelist() if k in n)))
    h = {r['H_SEQ']: r['H_TENURE'] for r in rows('hhpub')}; b = [0.0, 0.0]
    for r in rows('pppub'):
        if 25 <= int(r['A_AGE']) <= 34: w = float(r['MARSUPWT']); b[0] += w; b[1] += w * (h[r['PH_SEQ']] == '1' and r['PERRP'] in ('40', '41', '42', '45'))   # spouse by the newer code
    k = 100 if b[0] > 1e9 else 1
    for y, got in (((1980, 'census'), a80), ((2026, 'asec'), [x / k for x in b])):
        want = [total(P[y], 25, 34), total(P[y], 25, 34, OWN, HEAD)]; good = all(abs(p - q) < 2000 for p, q in zip(got, want)); bad += not good
        print('OK  ' if good else 'BAD ', y[0], 'people and owners 25 to 34:', [round(x) for x in got], 'saved:', [round(x) for x in want], f'{100 * got[1] / got[0]:.1f} percent')
    return bad
if __name__ == '__main__':
    if '--papers' in sys.argv: sys.exit(1 if papers(sys.argv[sys.argv.index('--papers') + 1]) else 0)
    if '--check' in sys.argv: sys.exit(1 if check() else 0)
    os.makedirs(T, exist_ok=True)
    for n, x in tables().items(): open(f'{T}/{n}', 'w', encoding='utf-8').write(x)
    print('tables written:', len(tables()))
