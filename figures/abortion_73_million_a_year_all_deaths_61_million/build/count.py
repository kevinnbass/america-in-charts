#!/usr/bin/env python3
"""Abortions a year beside the causes of death: makes the tables from the saved WHO rows and tests every number that is used.
  python3 build/count.py            writes tables/*.tsv, then tests
  python3 build/count.py --check    writes nothing; fails (exit 1) when a number or a table has changed
Python 3, standard library only. Reads only sources/."""
import csv, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S, T = os.path.join(ROOT, 'sources'), os.path.join(ROOT, 'tables')
def rows(name):
    with open(f'{S}/{name}', encoding='utf-8', newline='') as f: return list(csv.DictReader(f, delimiter='\t'))
WORDS = {r['key']: r['words'].replace('·', '.') for r in rows('sentences.tsv')}
WHO_SAYS = float(re.search(r'Around (\d+) million', WORDS['abortions'])[1])
ABORTIONS, LOW, HIGH = map(float, re.search(r'totalling ([\d.]+) million abortions annually \[([\d.]+)-([\d.]+)\]', WORDS['abortions_study']).groups())
CAUSE = {int(r['DIM_GHECAUSE_CODE']): (r['DIM_GHECAUSE_TITLE'], float(r['VAL_DTHS_COUNT_NUMERIC']), r['FLAG_RANKABLE'] == '1') for r in rows('who_world_deaths_by_cause_2023.tsv')}
ALL = CAUSE[0][1]
TOP = sorted([(v[1], v[0]) for v in CAUSE.values() if v[2]], reverse=True)[:10]
WHO = {int(r['year']): float(r['deaths']) for r in rows('who_world_all_deaths_2000_2023.tsv')}
UN = {int(r['year']): float(r['deaths']) for r in rows('un_world_all_deaths_2015_2023.tsv')}
M = lambda x: round(x / 1e6, 1)
def tables():
    t = {'1_abortions_and_the_ten_largest_causes_of_death.tsv': [['what', 'millions_a_year', 'years', 'who_says_it'], ['Abortion', WHO_SAYS, 'yearly average 2015 to 2019', 'WHO fact sheet, 2025']] + [[n, M(d), '2023', 'WHO Global Health Estimates, 2026'] for d, n in TOP] + [['All deaths, every cause', M(ALL), '2023', 'WHO Global Health Estimates, 2026']],
         '2_all_deaths_2000_2023.tsv': [['year', 'deaths_millions']] + [[y, M(d)] for y, d in sorted(WHO.items())]}
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in t.items()}
def test():
    bad = 0
    def ok(what, got, want):
        nonlocal bad; good = got == want; bad += not good; print('OK ' if good else 'BAD', what, got, '' if good else f'expected {want}')
    ok('abortions a year: WHO, the study, its range', (WHO_SAYS, ABORTIONS, LOW, HIGH), (73, 73.3, 66.7, 82.0))
    ok('all deaths in 2023, millions', M(ALL), 61.1)
    ok('the ten largest', [M(d) for d, _ in TOP], [9.5, 6.8, 3.6, 2.7, 2.1, 2.0, 1.8, 1.6, 1.4, 1.2])
    ok('their names', [n for _, n in TOP], ['Ischaemic heart disease', 'Stroke', 'Chronic obstructive pulmonary disease', 'Lower respiratory infections', 'Alzheimer disease and other dementias', 'Diabetes mellitus', 'Trachea, bronchus, lung cancers', 'Hypertensive heart disease', 'Kidney diseases', 'Diarrhoeal diseases'])
    top = sum(d for d, _ in TOP); ok('the ten together, millions', round(top / 1e6), 33)
    ok('abortions are more than twice the ten together, at the low end too', (WHO_SAYS * 1e6 > 2 * top, LOW * 1e6 > 2 * top), (True, True))
    ok('the low end is above all deaths of 2023', LOW * 1e6 > ALL, True)
    ok('every kind of cancer, millions', M(CAUSE[610][1]), 9.6)
    ok('war and legal intervention, under 200,000', round(CAUSE[1630][1], -3), 171000)
    ok('deaths a year, 2015 to 2019, millions', round(sum(WHO[y] for y in range(2015, 2020)) / 5e6), 55)
    ok('the year with the most deaths, millions', (max(WHO, key=WHO.get), round(max(WHO.values()) / 1e6)), (2021, 67))
    ok('abortions a day, rounded', round(ABORTIONS * 1e6 / 365, -4), 200000)
    ok('years to a billion, rounded', round(1000 / ABORTIONS), 14)
    # second ways
    ok('the fact sheet prints the same', re.findall(r'(\d+) million', WORDS['top10']) + re.findall(r'([\d.]+) million deaths in 2023', WORDS['heart']), ['33', '61', '9.5'])
    c = rows('who_all_deaths_by_country_2023.tsv'); ok('183 countries added up, within 1 percent', (len(c), abs(sum(float(r['deaths']) for r in c) / ALL - 1) < .01), (183, True))
    ok('UN count of 2023, millions, within 1 percent', (M(UN[2023]), abs(UN[2023] / ALL - 1) < .01), (61.7, True))
    ok('UN count: no year with as many deaths as abortions', max(UN.values()) < ABORTIONS * 1e6, True)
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
