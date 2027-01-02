#!/usr/bin/env python3
"""People and bedrooms in America's lived-in homes, 1980 to 2025: makes the tables from the rows in sources/ (Python 3 alone).
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables, the page and the numbers of the cards; exit 1 on any difference"""
import csv, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def read(n):
    with open(f'{ROOT}/sources/{n}', encoding='utf-8') as f: return list(csv.reader(f, delimiter='\t'))[1:]
num = lambda r: [int(x) for x in r]
H80 = [num(r) for r in read('census_1980_sample_homes.tsv')]; P80 = [num(r) for r in read('census_1980_sample_people.tsv')]
H90 = [num(r) for r in read('census_1990_sample_weighted.tsv')]; C00 = [num(r[1:]) for r in read('census_2000_sf3_national.tsv')]
H24 = [num(r) for r in read('survey_2020_2024_homes_weighted.tsv')]
ACS = {}
for r in read('survey_2010_2025_national.tsv'): ACS.setdefault(int(r[0]), {})[r[1]] = num(r[2:])
def rooms(v):
    """bedrooms out of the 15 cells 'tenure by bedrooms'; '5 or more' counts as five"""
    assert v[0] == v[1] + v[8] and v[1] == sum(v[2:8]) and v[8] == sum(v[9:15]); return sum(k * (v[2 + k] + v[9 + k]) for k in range(6))
def series():
    """year: (people in lived-in homes, bedrooms in them)"""
    s = {1980: (100 * sum(n for _, n in P80), 100 * sum(r[0] * r[5] for r in H80)), 1990: (sum(r[2] for r in H90), sum(r[0] * r[1] for r in H90)), 2000: (C00[0][0], rooms(C00[1]))}
    for y, t in sorted(ACS.items()): assert t['B25008'][0] == sum(t['B25008'][1:]); s[y] = (t['B25008'][0], rooms(t['B25042']))
    return s
# rows of H80 and H24: bedrooms, people (6 = 6+), children (5 = 5+), alone and 65+, owner
WHO = [('homes_with_4_or_more_bedrooms', lambda r: r[0] >= 4), ('one_person_lives_there', lambda r: r[0] >= 4 and r[1] == 1), ('one_person_aged_65_or_older', lambda r: r[0] >= 4 and r[3]),
       ('one_person_who_owns_it', lambda r: r[0] >= 4 and r[1] == 1 and r[4]), ('two_people', lambda r: r[0] >= 4 and r[1] == 2), ('a_family_with_children', lambda r: r[0] >= 4 and r[2] >= 1), ('a_family_with_4_or_more_children', lambda r: r[0] >= 4 and r[2] >= 4),
       ('all_homes', lambda r: True), ('all_homes_with_one_person', lambda r: r[1] == 1), ('all_families_with_4_or_more_children', lambda r: r[2] >= 4), ('families_with_4_or_more_children_and_2_bedrooms_or_fewer', lambda r: r[2] >= 4 and r[0] <= 2)]
def who():
    """name: (1980, 2020-2024, standard error 2020-2024, homes in the sample 2020-2024)"""
    o = {}
    for k, f in WHO:
        R = [r for r in H24 if f(r)]; w = [sum(r[i] for r in R) for i in range(6, 87)]
        o[k] = (100 * sum(r[5] for r in H80 if f(r)), w[0], round((4 / 80 * sum((x - w[0]) ** 2 for x in w[1:])) ** .5), sum(r[5] for r in R))
    return o
def tables():
    S, O = series(), who()
    T = {'1_people_and_bedrooms_1980_2025.tsv': [['year', 'people_in_lived_in_homes', 'bedrooms_in_them_5_or_more_counted_as_5', 'bedrooms_minus_people']] + [[y, p, b, b - p] for y, (p, b) in S.items()],
         '2_who_lives_in_the_big_homes_1980_and_2020_2024.tsv': [['homes', '1980', '2020_2024', 'standard_error_2020_2024', 'homes_in_the_sample_2020_2024']] + [[k, *v] for k, v in O.items()]}
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in T.items()}
LABEL = {'homes_with_4_or_more_bedrooms': 'All homes with four or more bedrooms', 'one_person_lives_there': 'One person lives there', 'one_person_aged_65_or_older': 'One person, aged 65 or older', 'one_person_who_owns_it': 'One person, who owns it', 'two_people': 'Two people',
         'a_family_with_children': 'A parent with own children under 18', 'a_family_with_4_or_more_children': 'A parent with four or more', 'all_families_with_4_or_more_children': 'All families with four or more children, in homes of any size', 'families_with_4_or_more_children_and_2_bedrooms_or_fewer': 'Of these, with two bedrooms or fewer'}
def page_rows():
    m = lambda x: f'{x / 1e6:.1f}'; o = [f'| {y} | {m(p)} million | {m(b)} million | {"+" if b > p else "-"}{m(abs(b - p))} million |' for y, (p, b) in series().items()]
    O = who(); return o + [f'| {LABEL[k]} | {O[k][0]:,} | {O[k][1]:,} |' for k in O if k in LABEL]
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    with open(f'{ROOT}/README.md', encoding='utf-8') as f: page = f.read().splitlines()
    ok('rows of the two tables on the page', [l for l in page if l in page_rows()] == page_rows())
    S, O = series(), who(); gap = {y: b - p for y, (p, b) in S.items()}
    ok('1980: people, bedrooms', S[1980], (220991900, 201702200)); ok('1990', S[1990], (241485622, 235422819)); ok('2000', S[2000], (273637396, 273586791)); ok('2025', S[2025], (333345602, 369747847))
    ok('bedrooms minus people, 1980, 1990, 2000, 2025', [gap[y] for y in (1980, 1990, 2000, 2025)], [-19289700, -6062803, -50605, 36402245])
    ok('homes in 1980, 2000, 2025', [100 * sum(r[5] for r in H80), C00[1][0], ACS[2025]['B25042'][0]], [80461500, 105480101, 134063422])
    ok('years with more bedrooms than people', [y for y in gap if gap[y] > 0], [y for y in range(2010, 2026) if y != 2020])
    ok('big homes', O['homes_with_4_or_more_bedrooms'][:2], (11385900, 30499317)); ok('alone in them', O['one_person_lives_there'][:2], (671000, 3333133)); ok('families with 4 or more children in them', O['a_family_with_4_or_more_children'][:2], (984900, 1035124))
    ok('alone against big families, 2020-2024', round(O['one_person_lives_there'][1] / O['a_family_with_4_or_more_children'][1], 2), 3.22)
    ok('of the people alone, percent 65 or older', [round(100 * O['one_person_aged_65_or_older'][i] / O['one_person_lives_there'][i]) for i in (0, 1)], [49, 49])
    ok('of the people alone, percent owners', [round(100 * O['one_person_who_owns_it'][i] / O['one_person_lives_there'][i]) for i in (0, 1)], [87, 88])
    ok('families with 4 or more children and 2 bedrooms or fewer', O['families_with_4_or_more_children_and_2_bedrooms_or_fewer'][:2], (385100, 225273))
    ok('more big homes, more big families in them', [O[k][1] - O[k][0] for k in ('homes_with_4_or_more_bedrooms', 'a_family_with_4_or_more_children')], [19113417, 50224])
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
