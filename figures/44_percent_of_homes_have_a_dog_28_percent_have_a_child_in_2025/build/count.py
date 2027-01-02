#!/usr/bin/env python3
"""American homes with a dog and with somebody under 18, 2018 and 2025.
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again and compares with the tables and with the numbers of the page; exit 1 on any difference"""
import csv
from kit import ROOT, rows, main
with open(f'{ROOT}/sources/homes_by_age_of_members_2018.csv', encoding='utf-8') as f: T = list(csv.reader(f))
census = lambda words: int(next(r[1] for r in T if r[0].strip().strip('.') == words))      # thousands of homes: the first such line, all regions and all households
a = rows('acs_2025_b11005.tsv')[0]; HOMES = {2018: (census('TOTAL'), census('With members under 18 years')), 2025: (int(a['B11005_E001']), int(a['B11005_E002']))}
P = {2018: [], 2025: []}
for r in rows('people_asked_about_pets_2018_and_2025.tsv'):
    y = 2018 if r['year'] == '2018' else 2025
    if not r['adults'] or (int(r['numpets']) and not r['dog']): continue                     # one person was asked per home: the weight divided by the adults gives the weight of the home
    P[y].append((float(r['wtssall'] if y == 2018 else r['wtssnrps_next']) / max(1, int(r['adults'])), int(r['numpets']) > 0 and int(r['dog']) == 1))
def dog(y): w = sum(a for a, _ in P[y]); p = sum(a for a, d in P[y] if d) / w; return 100 * p, 196 * (p * (1 - p) * sum(a * a for a, _ in P[y]) / w ** 2) ** .5
child = lambda y: 100 * HOMES[y][1] / HOMES[y][0]
F = [(float(r['wtssnrps_next']), int(r['petfam'])) for r in rows('people_asked_about_pets_2018_and_2025.tsv') if r['year'] == '2024' and r['petfam']]
def tables(): return {'1_homes_with_a_dog_and_with_a_child.tsv': [['year', 'homes_asked_about_a_dog', 'with_a_dog_percent', 'margin_points', 'homes', 'with_somebody_under_18', 'percent']] + [[y, len(P[y]), f'{dog(y)[0]:.1f}', f'{dog(y)[1]:.1f}', *HOMES[y], f'{child(y):.1f}'] for y in (2018, 2025)]}
def check(ok):
    ok('with a dog, percent', [f'{dog(y)[0]:.1f}' for y in P], ['43.2', '43.6']); ok('homes asked', [len(P[y]) for y in P], [1147, 1043]); ok('margins', [f'{dog(y)[1]:.1f}' for y in P], ['3.1', '4.4']); ok('with somebody under 18, percent', [f'{child(y):.1f}' for y in P], ['30.2', '28.0']); ok('homes', HOMES, {2018: (127586, 38529), 2025: (134063422, 37491003)})
    ok('people with a pet who almost always consider it family, percent', (len(F), round(100 * sum(w for w, v in F if v == 1) / sum(w for w, _ in F))), (634, 81)); ok('more homes with a dog than with a child, beyond chance', dog(2025)[0] - dog(2025)[1] > child(2025), True)
if __name__ == '__main__': main(tables, check)
