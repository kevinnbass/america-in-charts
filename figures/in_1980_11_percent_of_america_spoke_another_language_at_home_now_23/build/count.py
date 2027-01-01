#!/usr/bin/env python3
"""The language at home: makes the tables from the saved Census rows and tests every number that is used.
  python3 build/count.py            writes tables/*.tsv, then tests
  python3 build/count.py --check    writes nothing; fails (exit 1) when a number or a table has changed
Python 3, standard library only. Reads only sources/."""
import csv, os, re, sys
sys.dont_write_bytecode = True
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); S, T = os.path.join(ROOT, 'sources'), os.path.join(ROOT, 'tables')
read = lambda n: list(csv.DictReader(open(f'{S}/{n}', encoding='utf-8'), delimiter='\t'))
VW = (5, 10, 15, 20, 27, 32, 37, 42); I = lambda r, k: int(float(r[k]))
def survey(r):
    """one row of table B16005: people aged 5 and over, another language at home, of them English very well, of them citizens at birth, margin in points"""
    E = {i: I(r, f'E{i:03}') for i in range(1, 46)}; M = {i: I(r, f'M{i:03}') for i in range(1, 46)}; p = E[1]
    assert E[2] + E[24] == p and sum(E[i] for i in (3, 4, 9, 14, 19)) == E[2] and sum(E[i] for i in (25, 26, 31, 36, 41)) == E[24], r['geo_id']
    o = p - E[3] - E[25]; return {'p': p, 'o': o, 'vw': sum(E[i] for i in VW), 'born': E[2] - E[3], 'm': 100 * (max(M[3], 0) ** 2 + max(M[25], 0) ** 2) ** .5 / p}
FIPS = dict(zip('01 02 04 05 06 08 09 10 11 12 13 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31 32 33 34 35 36 37 38 39 40 41 42 44 45 46 47 48 49 50 51 53 54 55 56'.split(), 'Alabama,Alaska,Arizona,Arkansas,California,Colorado,Connecticut,Delaware,District of Columbia,Florida,Georgia,Hawaii,Idaho,Illinois,Indiana,Iowa,Kansas,Kentucky,Louisiana,Maine,Maryland,Massachusetts,Michigan,Minnesota,Mississippi,Missouri,Montana,Nebraska,Nevada,New Hampshire,New Jersey,New Mexico,New York,North Carolina,North Dakota,Ohio,Oklahoma,Oregon,Pennsylvania,Rhode Island,South Carolina,South Dakota,Tennessee,Texas,Utah,Vermont,Virginia,Washington,West Virginia,Wisconsin,Wyoming'.split(',')))
NAME = {f'0400000US{k}': v for k, v in FIPS.items()} | {'1600000US0644000': 'Los Angeles', '1600000US0668000': 'San Jose', '0100000US': 'United States'}
C80 = {(r['division'], r['state']): {'p': I(r, 'people_5_and_over'), 'e': I(r, 'speak_only_english'), 'o': I(r, 'other_language_at_home'), 'vw': I(r, 'of_them_english_very_well')} for r in read('census_1980_table_236_states.tsv')}
DIV = {d: v for (d, s), v in C80.items() if s == 'TOTAL'}; THEN = {s: v for (d, s), v in C80.items() if s != 'TOTAL'}
US80 = {k: sum(v[k] for v in DIV.values()) for k in ('p', 'e', 'o', 'vw')}
CITY = {r['city']: r for r in read('census_1980_table_116_two_cities.tsv')}
THEN |= {c: {'p': I(r, 'people_5_and_over'), 'e': I(r, 'speak_only_english'), 'o': I(r, 'other_language_at_home'), 'vw': I(r, 'of_them_english_very_well')} for c, r in CITY.items()}
REP = {int(r['year']): {'p': I(r, 'people_5_and_over'), 'e': I(r, 'speak_only_english'), 'o': I(r, 'other_language_at_home')} for r in read('census_report_acs_22_table_2.tsv')}
US = {y: REP[y] for y in (1980, 1990, 2000)} | {int(r['year']): survey(r) for r in read('acs_b16005_united_states.tsv')}
NOW = {NAME[r['geo_id']]: survey(r) for r in read('acs_b16005_states_and_two_cities_2025.tsv') if r['geo_id'] in NAME}
pct = lambda v: 100 * v['o'] / v['p']; not_vw = lambda v: 100 * (v['o'] - v['vw']) / v['p']
STATES = sorted(set(FIPS.values()) - {'District of Columbia'})
def tables():
    t = {}
    t['1_united_states_1980_to_2025.tsv'] = [['year', 'people_5_and_over', 'other_language_at_home', 'percent', 'margin_in_points', 'of_them_english_very_well_percent', 'of_them_citizens_at_birth_percent', 'census_or_survey']] + [[y, v['p'], v['o'], f'{pct(v):.2f}', f"{v['m']:.2f}" if 'm' in v else '', f"{100 * v['vw'] / v['o']:.1f}" if 'vw' in v else f"{100 * US80['vw'] / US80['o']:.1f}" if y == 1980 else '', f"{100 * v['born'] / v['o']:.1f}" if 'born' in v else '', 'census' if y <= 2000 else 'survey'] for y, v in sorted(US.items())]
    t['2_states_and_two_cities_1980_and_2025.tsv'] = [['place', 'percent_1980', 'percent_2025', 'points', 'margin_2025_in_points', 'people_5_and_over_2025', 'other_language_2025', 'of_them_english_very_well_percent_2025']] + [[n, f'{pct(THEN[n]):.1f}', f'{pct(NOW[n]):.1f}', f'{pct(NOW[n]) - pct(THEN[n]):+.1f}', f"{NOW[n]['m']:.1f}", NOW[n]['p'], NOW[n]['o'], f"{100 * NOW[n]['vw'] / NOW[n]['o']:.0f}"] for n in sorted(NOW, key=lambda n: -pct(NOW[n]))]
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in t.items()}
def test():
    bad = 0
    def ok(what, got, want):
        nonlocal bad; good = got == want; bad += not good; print('OK ' if good else 'BAD', what, got, '' if good else f'expected {want}')
    N, r1 = US[2025], lambda x: round(x, 1)
    ok('percent 1980, 1990, 2000, 2010, 2025', [round(pct(US[y])) for y in (1980, 1990, 2000, 2010, 2025)], [11, 14, 18, 21, 23]); ok('the same, one decimal', [r1(pct(US[y])) for y in (1980, 1990, 2000, 2010, 2024, 2025)], [11.0, 13.8, 17.9, 20.6, 23.0, 22.9])
    ok('people, 1980 and 2025', (US[1980]['o'], N['o']), (23060040, 74190755)); ok('2025: English very well, citizens at birth, percent of them', (round(100 * N['vw'] / N['o']), round(100 * N['born'] / N['o'])), (63, 44)); ok('2025: the same, people', (N['vw'], N['born']), (46818483, 32781741))
    ok('not English very well, percent of all people 5 and over, 1980 and 2025', (round(not_vw(US80), 2), round(not_vw(N), 2)), (4.84, 8.46)); ok('one in how many', (round(100 / not_vw(US80)), round(100 / not_vw(N))), (21, 12)); ok('people', (US80['o'] - US80['vw'], N['o'] - N['vw']), (10181036, 27372272))
    ok('lowest and highest since 2006, not very well', (r1(min(not_vw(v) for y, v in US.items() if y > 2005)), r1(max(not_vw(v) for y, v in US.items() if y > 2005))), (8.2, 9.0))
    for n, a, b in (('California', 23, 45), ('Nevada', 10, 30), ('Texas', 22, 35), ('New Mexico', 38, 31), ('Los Angeles', 35, 57), ('San Jose', 25, 59)): ok(f'{n}, 1980 and 2025', (round(pct(THEN[n])), round(pct(NOW[n]))), (a, b))
    ok('the three states that rose most, in points', [n for n in sorted(STATES, key=lambda n: pct(THEN[n]) - pct(NOW[n]))[:3]], ['California', 'Nevada', 'Florida'])
    ok('states with a larger share in 2025; the others', (sum(pct(NOW[n]) > pct(THEN[n]) for n in STATES), [n for n in STATES if pct(NOW[n]) <= pct(THEN[n])]), LOWER)
    ok('margin in points: United States, California, Los Angeles, San Jose', [r1(x['m']) for x in (N, NOW['California'], NOW['Los Angeles'], NOW['San Jose'])], MARGINS)
    # second ways
    ok('1980: nine divisions add up to the report of 2013', (US80['p'], US80['e'], US80['o']), (REP[1980]['p'], REP[1980]['e'], REP[1980]['o']))
    ok('1980: states add up to their divisions, English and other to all', all(DIV[d][k] == sum(v[k] for (e, s), v in C80.items() if e == d and s != 'TOTAL') for d in DIV for k in ('p', 'e', 'o', 'vw')) and all(v['p'] == v['e'] + v['o'] for v in THEN.values()), True)
    ok('1980: city counts give the percent printed in another table', all(r1(pct(THEN[c])) == float(r['percent_printed_in_table_246']) for c, r in CITY.items()), True)
    txt = open(f'{S}/census_report_c2kbr_29_table_2.txt', encoding='utf-8').read(); m = re.search(r'United States[ .]+([\d,]+)\s+([\d,]+)\s+13\.8\s+([\d,]+)\s+([\d,]+)\s+17\.9', txt)
    ok('1990 and 2000: the report of 2003 has the same counts', [int(x.replace(',', '')) for x in m.groups()], [US[1990]['p'], US[1990]['o'], US[2000]['p'], US[2000]['o']])
    ok('2010: survey and report agree', (US[2010]['p'], US[2010]['o']), (REP[2010]['p'], REP[2010]['o']))
    c = [(int(r['year']), NAME.get(r['geo_id']), I(r, 'people_5_and_over'), I(r, 'people_5_and_over') - I(r, 'speak_only_english')) for r in read('acs_c16001_second_count.tsv')]; c = [x for x in c if x[1]]
    ok('table C16001 gives the same counts (country 2018 to 2025, 50 states and D.C. without the one not printed there, two cities)', (len(c), all((v['p'], v['o']) == (p, o) for y, n, p, o in c for v in [US[y] if n == 'United States' else NOW[n]])), (59, True))
    return bad
LOWER = (40, ['Hawaii', 'Louisiana', 'Maine', 'Montana', 'New Hampshire', 'New Mexico', 'North Dakota', 'South Dakota', 'Vermont', 'Wyoming']); MARGINS = [.1, .2, .8, 1.4]
if __name__ == '__main__':
    t = tables(); bad = 0
    if '--check' in sys.argv:
        for n, x in t.items(): same = open(f'{T}/{n}', encoding='utf-8').read() == x; bad += not same; print('OK ' if same else 'BAD', 'table', n)
    else:
        os.makedirs(T, exist_ok=True)
        for n, x in t.items(): open(f'{T}/{n}', 'w', encoding='utf-8').write(x)
    bad += test(); print('ALL OK' if not bad else f'{bad} BAD'); sys.exit(1 if bad else 0)
