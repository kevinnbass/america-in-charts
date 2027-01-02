#!/usr/bin/env python3
"""Campuses short of men, campuses short of women: makes the tables from sources/ and checks the numbers of the page and the cards.
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables and with the numbers in words; exit 1 on any difference"""
import csv, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/sources/{n}', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
ALL24, ALL80, ALL23 = tsv('scorecard_fall_2024.tsv'), tsv('ipeds_fall_1980.tsv'), tsv('ipeds_fall_2023_same_campuses.tsv')
KIND = {'1': 'public', '2': 'private, not for profit', '3': 'for profit'}
# Southern University Law Center has no undergraduates: the file gives it a part of those of its mother university, and the directory of colleges for 2024 says 'No undergraduate offering'
NO_UNDERGRADUATES = {'440916'}
# fall 2024: the file already holds only operating campuses that mostly award bachelor's degrees, with 200 or more undergraduates
NOW = {r['UNITID']: dict(name=r['INSTNM'], state=r['STABBR'], kind=KIND[r['CONTROL']], n=int(r['UGDS']), men=float(r['UGDS_MEN']), women=float(r['UGDS_WOMEN']), owner=r['OPEID6'], code=r['C21BASIC'])
       for r in ALL24 if r['MENONLY'] != '1' and r['WOMENONLY'] != '1' and 0 < float(r['UGDS_MEN']) < 1 and r['UNITID'] not in NO_UNDERGRADUATES}
def then(rows):
    d = {}
    for r in rows:
        m, w = int(r['men_undergraduates']), int(r['women_undergraduates'])
        if r['sex'] in ('3', '4') and m + w >= 200 and m and w:
            d[r['unitid']] = dict(name=r['instnm'], state=r['stabbr'], kind='for profit' if r['affil'] == '25' else KIND.get(r['control'], ''), n=m + w, men=m / (m + w), women=w / (m + w))
    return d
THEN = then(ALL80)
Y23 = {}
for r in ALL23:
    m, w = int(r['men_degree_seeking_undergraduates']), int(r['women_degree_seeking_undergraduates'])
    if r['UNITID'] in NOW and m and w: Y23[r['UNITID']] = dict(n=m + w, men=m / (m + w), women=w / (m + w))
# the file rounds shares to four digits, so heads are counted back from it: 291 of 873 is one in three, not fewer, though 0.3333 is below a third
few = lambda d, s: [u for u in d if 3 * round(d[u][s] * d[u]['n']) < d[u]['n']]
pair = lambda d: (len(few(d, 'men')), len(few(d, 'women')))
part = lambda d, f: {u: v for u, v in d.items() if f(v)}
BOTH = [u for u in NOW if u in THEN]
LOW, HIGH = few(NOW, 'men'), few(NOW, 'women')
def health(u): return NOW[u]['code'] in ('25', '26') or bool(re.search(r'nursing|chamberlain|health|medical|midwi', NOW[u]['name'], re.I))
def art(u): return NOW[u]['code'] == '30'
WOMEN80 = {r['unitid'] for r in ALL80 if r['sex'] == '2'}
def sort_low(u): return 'nursing or health' if health(u) else 'art and design' if art(u) else 'women only in 1980' if u in WOMEN80 else 'for-profit chain or online school' if NOW[u]['kind'] == 'for profit' else 'other'
# marked by hand: engineering, technology, flying, seafaring or military schools among those short of women
TECH = ['New Jersey Institute of Technology', 'Colorado School of Mines', 'Michigan Technological University', 'Missouri University of Science and Technology', 'United States Naval Academy', 'United States Military Academy', 'United States Air Force Academy', 'Citadel Military College of South Carolina', 'South Dakota School of Mines and Technology', 'SUNY Polytechnic Institute', 'Florida Polytechnic University', 'Virginia Military Institute', 'Massachusetts Maritime Academy', 'SUNY Maritime College', 'New Mexico Institute of Mining and Technology', 'United States Merchant Marine Academy', 'Maine Maritime Academy', 'Cal Poly Maritime Academy', 'Embry-Riddle Aeronautical University-Worldwide', 'Embry-Riddle Aeronautical University-Daytona Beach', 'Embry-Riddle Aeronautical University-Prescott', 'Rensselaer Polytechnic Institute', 'Worcester Polytechnic Institute', 'Wentworth Institute of Technology', 'Universidad Politecnica de Puerto Rico', 'Florida Institute of Technology', 'Milwaukee School of Engineering', 'Norwich University', 'Rose-Hulman Institute of Technology', 'Clarkson University', 'Kettering University', 'Harrisburg University of Science and Technology', 'Capitol Technology University', 'DigiPen Institute of Technology', 'University of Silicon Valley', 'Neumont College of Computer Science', 'California Aeronautical University']
pc = lambda x: f'{100 * x:.1f}'
def counts():
    a = lambda d: (len(d),) + pair(d); big = lambda v: v['n'] >= 1000; nop = lambda v: v['kind'] != 'for profit'; pub = lambda v: v['kind'] == 'public'
    return [['all campuses', *a(THEN), *a(NOW)], ['without for-profit colleges', *a(part(THEN, nop)), *a(part(NOW, nop))], ['public only', *a(part(THEN, pub)), *a(part(NOW, pub))],
            ['1,000 undergraduates or more', *a(part(THEN, big)), *a(part(NOW, big))], ['the same campuses in both years', *a({u: THEN[u] for u in BOTH}), *a({u: NOW[u] for u in BOTH})]]
def tables():
    row = lambda u, s: [NOW[u]['name'], NOW[u]['state'], NOW[u]['kind'], NOW[u]['n'], pc(NOW[u]['men']), pc(NOW[u]['women']), pc(THEN[u]['men']) if u in THEN else '', s(u)]
    h = ['campus', 'state', 'kind', 'undergraduates_fall_2024', 'men_percent_2024', 'women_percent_2024', 'men_percent_1980_if_open_to_both_then', 'sort']
    o = lambda L: sorted(L, key=lambda u: (list(KIND.values()).index(NOW[u]['kind']), -NOW[u]['n'], int(u)))
    c = ['campuses', 'fewer_than_a_third_men', 'fewer_than_a_third_women']
    t = {'1_counts_1980_and_2024.tsv': [['which'] + [x + '_1980' for x in c] + [x + '_2024' for x in c]] + counts(),
         '2_300_campuses_short_of_men.tsv': [h] + [row(u, sort_low) for u in o(LOW)],
         '3_54_campuses_short_of_women.tsv': [h] + [row(u, lambda u: 'engineering, technology, flying, sea or military' if NOW[u]['name'] in TECH else 'other') for u in o(HIGH)],
         '4_campuses_short_in_1980.tsv': [['campus_as_written_then', 'state', 'undergraduates_fall_1980', 'men_percent', 'women_percent', 'short_of']] + [[THEN[u]['name'], THEN[u]['state'], THEN[u]['n'], pc(THEN[u]['men']), pc(THEN[u]['women']), s] for s, k in (('men', 'men'), ('women', 'women')) for u in sorted(few(THEN, k), key=lambda u: (-THEN[u]['n'], int(u)))]}
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in t.items()}
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    ok('campuses in the file, one-sex flag women, men', (len(ALL24), sum(r['WOMENONLY'] == '1' for r in ALL24), sum(r['MENONLY'] == '1' for r in ALL24)), (1697, 28, 19))
    u = next(u for u in NOW if NOW[u]['name'] == 'Lees-McRae College'); ok('exactly one in three, so not counted', (round(NOW[u]['men'] * NOW[u]['n']), NOW[u]['n'], u in LOW), (291, 873, False))
    ok('all men without the flag', sum(r['MENONLY'] != '1' and float(r['UGDS_MEN']) == 1 for r in ALL24), 6)
    for got, want in zip(counts(), [['all campuses', 1451, 132, 102, 1643, 300, 54], ['without for-profit colleges', 1437, 130, 94, 1538, 220, 47], ['public only', 534, 38, 27, 590, 65, 19], ['1,000 undergraduates or more', 1002, 51, 69, 1196, 161, 28], ['the same campuses in both years', 1217, 82, 76, 1217, 115, 34]]): ok(got[0], got, want)
    ok('owners behind the 300 and the 54', (len({NOW[u]['owner'] for u in LOW}), len({NOW[u]['owner'] for u in HIGH})), (244, 52))
    s = [sort_low(u) for u in LOW]; ok('sorts of the 300', {k: s.count(k) for k in sorted(set(s))}, EXPECT)
    ok('health, art, women only in 1980, each alone', (sum(map(health, LOW)), sum(map(art, LOW)), sum(u in WOMEN80 for u in LOW)), (90, 18, 24))
    ok('engineering, technology, flying, sea or military among the 54', sum(NOW[u]['name'] in TECH for u in HIGH), 37); ok('and every marked name is among them', set(TECH) <= {NOW[u]['name'] for u in HIGH})
    ok('students on the 300 and the 54', (sum(NOW[u]['n'] for u in LOW), sum(NOW[u]['n'] for u in HIGH)), (688192, 145308))
    ok('a year before, from the other file', pair(Y23), (293, 51))
    by = {v['name']: u for u, v in NOW.items()}
    for name, m80, m24 in (('Loyola University Chicago', '45.0', '30.8'), ('College of Charleston', '40.6', '32.2'), ('Winona State University', '40.7', '31.3'), ('University of Northern Colorado', '41.6', '33.1'), ('Rhode Island College', '31.1', '32.2'), ('Howard University', '45.0', '26.7'), ('Pratt Institute-Main', '63.2', '27.9'), ('Norfolk State University', '41.8', '32.5')):
        ok('men at ' + name, (pc(THEN[by[name]]['men']), pc(NOW[by[name]]['men'])), (m80, m24))
    for name, w80, w24 in (('Massachusetts Institute of Technology', '19.3', '48.2'), ('Georgia Institute of Technology-Main Campus', '20.0', '40.4')): ok('women at ' + name, (pc(THEN[by[name]]['women']), pc(NOW[by[name]]['women'])), (w80, w24))
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
EXPECT = {'art and design': 18, 'for-profit chain or online school': 35, 'nursing or health': 90, 'other': 133, 'women only in 1980': 24}
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
