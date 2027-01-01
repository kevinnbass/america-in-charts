#!/usr/bin/env python3
"""Sons who had at least as much income at 30 as their fathers: makes the tables from sources/ and checks every number of the post.
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables and with the numbers in the post; exit 1 on any difference"""
import csv, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/sources/{n}', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t'))
T3 = {int(r['born']): r for r in tsv('table3_by_year_of_birth.tsv')}; PC = {int(r['born']): r for r in tsv('table3_sons_by_fathers_income.tsv')}
KIDS = {int(r['born']): float(r['children_family_income_vs_parents']) for r in tsv('table1_children_vs_parents.tsv')}
YEARS = sorted(T3); SONS = {y: float(T3[y]['sons_own_income_vs_father']) for y in YEARS}; DAU = {y: float(T3[y]['daughters_own_income_vs_father']) for y in YEARS}; ZERO = {y: float(T3[y]['fathers_with_zero_income']) for y in YEARS}
FIFTHS = ('lowest fifth', 'second fifth', 'middle fifth', 'fourth fifth', 'highest fifth')
FOURTH = range(1940, 1985, 4)      # the bars of CARD__v2.png
def r0(v): return int(v + 0.5)
def fifth(y, k): return sum(float(PC[y][f'p{i}']) for i in range(20 * k + 1, 20 * k + 21)) / 20
def without_zero(s, y): return 100 * (s[y] - ZERO[y]) / (100 - ZERO[y])   # a child of a father with zero income counts as 100 percent in the study
def again(y): return sum(float(PC[y][f'p{i}']) for i in range(1, 101)) / 100 * (1 - ZERO[y] / 100) + ZERO[y]
def other(): return {int(r['born']): {k: float(v) for k, v in r.items() if k != 'born' and v} for r in tsv('table4_other_ways_children_vs_parents.tsv')}
def tables():
    O = other(); K = list(O[1940])
    T = {'1_every_year_of_birth_1940_1984.tsv': [['born', 'sons_vs_father_percent', 'daughters_vs_father_percent', 'children_vs_parents_family_income_percent', 'fathers_with_zero_income_percent', 'sons_without_those_fathers_percent', 'daughters_without_those_fathers_percent']] + [[y] + [f'{v:.1f}' for v in (SONS[y], DAU[y], KIDS[y], ZERO[y], without_zero(SONS, y), without_zero(DAU, y))] for y in YEARS]}
    T['2_sons_by_fathers_income.tsv'] = [['born'] + [f'father_in_the_{k.replace(" ", "_")}_percent' for k in FIFTHS]] + [[y] + [f'{fifth(y, k):.1f}' for k in range(5)] for y in YEARS]
    T['3_other_ways_to_count_children_vs_parents.tsv'] = [['born', 'as_published'] + K] + [[y, f'{KIDS[y]:.1f}'] + [f'{O[y][k]:.1f}' if k in O[y] else '' for k in K] for y in YEARS]
    T['4_sons_every_fourth_year_of_birth.tsv'] = [['born', 'sons_vs_father_percent', 'on_the_card']] + [[y, f'{SONS[y]:.1f}', f'{r0(SONS[y])}%'] for y in FOURTH]
    return {k: '\n'.join('\t'.join(map(str, x)) for x in v) + '\n' for k, v in T.items()}
def check():
    bad = []
    def ok(what, got, want): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x, True)
    ok('45 years of birth', (YEARS[0], YEARS[-1], len(YEARS)), (1940, 1984, 45))
    ok('sons born 1940, 1950, 1984', [r0(SONS[y]) for y in (1940, 1950, 1984)], [95, 80, 41])
    ok('the same from the 100 income steps, largest gap under 0.1', max(abs(again(y) - SONS[y]) for y in YEARS) < 0.1, True)
    ok('born 1961 to 1984: years at or above half', [y for y in YEARS if y >= 1961 and SONS[y] >= 50], [1970]); ok('born 1940 to 1960: years below half', [y for y in YEARS if y < 1961 and SONS[y] < 50], [])
    ok('fathers in the middle fifth, sons born 1940 and 1984', (r0(fifth(1940, 2)), r0(fifth(1984, 2))), (96, 39))
    ok('by fifth, 1940', [r0(fifth(1940, k)) for k in range(5)], [97, 97, 96, 95, 83]); ok('by fifth, 1984', [r0(fifth(1984, k)) for k in range(5)], [63, 46, 39, 30, 16])
    ok('without fathers at zero, sons 1940 and 1984', (r0(without_zero(SONS, 1940)), r0(without_zero(SONS, 1984))), (93, 39)); ok('without fathers at zero, daughters 1940 and 1984', (r0(without_zero(DAU, 1940)), r0(without_zero(DAU, 1984))), (24, 23))
    ok('fathers above zero, the average of the 100 income steps, sons 1940 and 1984', [f'{sum(float(PC[y][f"p{i}"]) for i in range(1, 101)) / 100:.1f}' for y in (1940, 1984)], ['93.4', '38.8'])
    ok('daughters 1984', r0(DAU[1984]), 26); ok('children against parents, 1940, 1980, 1984', [round(KIDS[y]) for y in (1940, 1980, 1984)], [92, 50, 50])
    O = other(); ok('by family size, children 1940 and 1984', (r0(O[1940]['divided_by_root_of_family_size']), r0(O[1984]['divided_by_root_of_family_size'])), (93, 60)); ok('inflation 2 points lower, 1940 and 1984', (r0(O[1940]['inflation_2_points_lower_every_year']), r0(O[1984]['inflation_2_points_lower_every_year'])), (95, 69))
    W = {r['name_in_the_table']: float(r['percent']) for r in tsv('table5_what_if.tsv')}; ok('born 1980: as it was, faster growth, growth shared as before', [r0(W[k]) for k in ('abs_mob_1980obs', 'abs_mob_1980hh', 'abs_mob_1980ll')], [50, 62, 80])
    S = [int(r['percent_of_sons_with_higher_earnings']) for r in tsv('winship_figure_16.tsv')]; ok('Winship, sons born 1952 to 1959 and 1976 to 1983', (S[0], S[-1]), (47, 50))
    # the card with every fourth year, and the sentences about it
    text = {k: ' '.join(open(f'{ROOT}/{k}', encoding='utf-8').read().split()) for k in ('README.md', 'LIMITS.md', 'ALT__v2.txt')}
    ok('bars of the card', [r0(SONS[y]) for y in FOURTH], [95, 93, 86, 69, 59, 53, 44, 49, 48, 40, 40, 41])
    for y in FOURTH: ok(f'ALT__v2 has the bar of {y}', f'{y}: {r0(SONS[y])}%' in text['ALT__v2.txt'], True)
    ok('years on the card and years counted', (len(FOURTH), len(YEARS)), (12, 45)); ok('1970 lies between two bars', (1970 in FOURTH, r0(SONS[1970])), (False, 52))
    ok('points lost by the sons born in 1964, and in 1984', (round(SONS[1940] - SONS[1964]), round(SONS[1940] - SONS[1984])), (51, 54)); late = [SONS[y] for y in YEARS if y >= 1964]; ok('lowest and highest since 1964', (r0(min(late)), r0(max(late))), (40, 52))
    ok('README and LIMITS say so', all(s in text['README.md'] for s in ('95.1%', '40.8%', '51 of the 54 points', '47%', '50%')) and all(s in text['LIMITS.md'] for s in ('12 of the 45 years', '51.6%', '92.5% and 85.5%')), True)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
