#!/usr/bin/env python3
"""Homes raising a child: makes the tables from the saved Census files and tests every number that is used.
  python3 build/count.py            writes tables/*.tsv, then tests
  python3 build/count.py --check    writes nothing; fails (exit 1) when a number or a table has changed
Python 3, standard library only. Reads only sources/ (the .csv files are the .xls files beside them, saved as text)."""
import csv, os, re, sys, zipfile
import xml.etree.ElementTree as E
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S, T = os.path.join(ROOT, 'sources'), os.path.join(ROOT, 'tables')
def num(x): return float(x.replace(',', ''))
def rows(name):
    with open(f'{S}/{name}', encoding='utf-8', errors='replace', newline='') as f: return list(csv.reader(f, delimiter='\t' if name.endswith('.tsv') else ','))
def yearly(name, cols):
    """{year: numbers}; where a year stands twice, the first line is the Bureau's revised one"""
    a = {}
    for r in rows(name):
        m = re.fullmatch(r'((?:19|20)\d\d)(?:[a-z]| Census)?', r[0].strip()) if r else None
        if m:
            try: a.setdefault(int(m[1]), [num(r[c]) for c in cols])
            except ValueError: pass
    return a
def ages_old(name):
    a = {}
    for r in rows(name):
        k = r[0].strip().rstrip('+') if r else ''
        if k.isdigit() and len(r) > 1: a.setdefault(int(k), int(num(r[1])))
        elif k == 'All ages': a.setdefault('all', int(num(r[1])))
    return a
def ages_2025(): h, *b = rows('census_ages_2025.csv'); c = h.index('POPESTIMATE2025'); return {('all' if r[1] == '999' else int(r[1])): int(r[c]) for r in b if r[0] == '0'}
def groups(a): g = lambda lo, hi: sum(v for k, v in a.items() if k != 'all' and lo <= k < hi); return g(0, 18), g(18, 65), g(65, 999)
def acs(name): h, r = rows(name)[:2]; return {k: num(v) for k, v in zip(h[1:], r[1:])}
def people_2026():
    """everybody, and everybody 18 and older, July 1, 2026"""
    M = '{http://schemas.openxmlformats.org/spreadsheetml/2006/main}'; z = zipfile.ZipFile(f'{S}/census_people_2026.xlsx')
    ss = [''.join(t.text or '' for t in s.iter(M + 't')) for s in E.fromstring(z.read('xl/sharedStrings.xml'))]
    for r in E.fromstring(z.read('xl/worksheets/sheet1.xml')).iter(M + 'row'):
        v = [(ss[int(c.find(M + 'v').text)] if c.get('t') == 's' else c.find(M + 'v').text) for c in r if c.find(M + 'v') is not None]
        if v and v[0] == 'United States': return int(v[1]), int(v[2])
fm, hh, h6 = yearly('census_fm1.csv', [1, 2, 3]), yearly('census_hh1.csv', [1]), yearly('census_hh6.csv', [1, 3, 4])
share = {y: 100 * fm[y][1] / hh[y][0] for y in fm}
POP = {1950: ages_old('census_ages_1950.csv'), 1960: ages_old('census_ages_1960.csv'), 2025: ages_2025()}
def tables():
    t = {}
    t['1_homes_raising_a_child.tsv'] = [['year', 'homes_thousands', 'homes_raising_own_child_under_18_thousands', 'percent', 'married_couple_with_own_child_thousands', 'percent_married_couple_with_own_child']] + [[y, f'{hh[y][0]:.0f}', f'{fm[y][1]:.0f}', f'{share[y]:.1f}', f'{fm[y][2]:.0f}', f'{100 * fm[y][2] / hh[y][0]:.1f}'] for y in sorted(fm)]
    t['2_kids_for_every_100_adults_under_65.tsv'] = [['year', 'under_18', 'age_18_to_64', 'age_65_and_older', 'under_18_for_every_100_aged_18_to_64', 'under_18_percent_of_everybody']] + [[y, *groups(a), f'{100 * groups(a)[0] / groups(a)[1]:.1f}', f'{100 * groups(a)[0] / sum(groups(a)):.1f}'] for y, a in sorted(POP.items())]
    t['3_kids_per_100_homes.tsv'] = [['year', 'under_18_for_every_100_homes', 'adults_for_every_100_homes']] + [[y, f'{100 * v[1]:.0f}', f'{100 * v[2]:.0f}'] for y, v in sorted(h6.items())]
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in t.items()}
def test():
    bad = 0
    def ok(what, got, want):
        nonlocal bad; good = got == want; bad += not good; print('OK ' if good else 'BAD', what, got, '' if good else f'expected {want}')
    r1 = lambda x: round(x, 1); ys = sorted(share)
    ok('years in the series', (ys[0], ys[-1], len(ys)), (1950, 2026, 77))
    ok('1960: homes raising a child, all homes, share', (fm[1960][1], hh[1960][0], r1(share[1960])), (25690, 52799, 48.7))
    ok('2026: homes raising a child, all homes, share', (fm[2026][1], hh[2026][0], r1(share[2026])), (33500, 137100, 24.4))
    ok('the highest and the lowest year', (max(ys, key=share.get), min(ys, key=share.get)), (1957, 2026))
    ok('1950, 1970, 1980, 2000', tuple(r1(share[y]) for y in (1950, 1970, 1980, 2000)), (46.7, 45.4, 38.4, 33.0))
    ok('more homes, and more of them raising a child, since 1960, millions', (round((hh[2026][0] - hh[1960][0]) / 1000), round((fm[2026][1] - fm[1960][1]) / 1000)), (84, 8))
    ok('married couples with children, share of homes', (r1(100 * fm[1960][2] / hh[1960][0]), r1(100 * fm[2026][2] / hh[2026][0])), (44.2, 17.2))
    ok('years since 1995, and those in which the share rose', (len([y for y in ys if y >= 1995]), [y for y in ys if y >= 1995 and share[y] >= share[y - 1]]), (32, [2021]))
    for y, a in POP.items(): ok(f'the ages of {y} add up to everybody', sum(groups(a)), a['all'])
    k = {y: groups(a) for y, a in POP.items()}
    ok('kids for every 100 adults under 65: 1950, 1960, 2025', tuple(round(100 * k[y][0] / k[y][1]) for y in (1950, 1960, 2025)), (51, 65, 35))
    p26, a26 = people_2026(); ok('2026: everybody, under 18', (p26, p26 - a26), (342294771, 71213798))
    ok('more people, more kids since 1960, millions', (round((p26 - sum(k[1960])) / 1e6), r1((p26 - a26 - k[1960][0]) / 1e6)), (162, 6.7))
    e = acs('acs_2025_b11005.tsv'); ok('any child under the roof, 2025', round(100 * e['B11005_E002'] / e['B11005_E001'], 1), 28.0)
    # second ways
    f = acs('acs_2025_b11003.tsv'); own = f['B11003_E003'] + f['B11003_E010'] + f['B11003_E016']
    ok('second way, 2025: another, bigger survey against this one', (r1(100 * own / e['B11005_E001']), r1(share[2025])), (24.8, 24.9))
    for y, fam, none in [(int(a), float(b), float(c)) for a, b, c in rows('historical_statistics_series_a353_a354.tsv')[1:]]:
        ok(f'second way, {y}: the book printed in 1975, within 0.1 points', abs(100 * fam * (100 - none) / 100 / hh[y][0] - share[y]) < .1, True)
    ok('second way, 2026: share of families, as in the press release of November 17, 2026', round(100 * fm[2026][1] / fm[2026][0]), 38)
    ok('kids for every 100 homes: 1940, 1960, 2026', tuple(round(100 * h6[y][1]) for y in (1940, 1960, 2026)), (114, 121, 53))
    return bad
if __name__ == '__main__':
    t = tables(); bad = 0
    if '--check' in sys.argv:
        for n, x in t.items():
            with open(f'{T}/{n}', encoding='utf-8') as f: same = f.read() == x
            bad += not same; print('OK ' if same else 'BAD', 'table', n)
    else:
        os.makedirs(T, exist_ok=True)
        for n, x in t.items():
            with open(f'{T}/{n}', 'w', encoding='utf-8') as f: f.write(x)
    bad += test(); print('ALL OK' if not bad else f'{bad} BAD'); sys.exit(1 if bad else 0)
