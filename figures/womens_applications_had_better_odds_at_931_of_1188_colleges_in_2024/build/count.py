#!/usr/bin/env python3
"""Odds of a man's and a woman's college application: makes the tables from sources/ and checks every number of the page and the cards.
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables and the printed numbers; exit 1 on any difference
Needs Python 3 and nothing else. Who is ahead is settled in whole numbers (cross products), never on rounded percentages."""
import csv, os, sys
from statistics import median
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/sources/{n}', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t'))
K = ('men_applied', 'women_applied', 'men_admitted', 'women_admitted')
def q(r): return tuple(int(r[k]) for k in K)
def side(a):  # 1 = the woman's application had better odds, -1 = the man's, 0 = level
    x = a[3] * a[0] - a[2] * a[1]; return (x > 0) - (x < 0)
def gap(a): return 100 * (a[3] / a[1] - a[2] / a[0])
def pct(a): return 100 * a[2] / a[0], 100 * a[3] / a[1]
NEW = tsv('applications_by_sex_fall_2024.tsv'); OLD = tsv('applications_by_sex_500_or_more_earlier_years.tsv')
BIG = [r for r in NEW if min(q(r)[:2]) >= 500]
YEAR = {2024: {r['unitid']: q(r) for r in BIG}}
for r in OLD: YEAR.setdefault(int(r['fall']), {})[r['unitid']] = q(r)
YEARS = sorted(YEAR); UMASS, WM = '166629', '231624'
SCHOOL = {r['school_or_college']: (int(r['applications']), int(r['accepted'])) for r in tsv('umass_first_year_by_school_fall_2024.tsv')}
def tally(A): s = [side(a) for a in A]; return len(s), s.count(1), s.count(-1), s.count(0)
def without(*names):
    """men's and women's share at UMass in 2024 if every applicant to these schools had been a man and all are left out"""
    a = YEAR[2024][UMASS]; n = sum(SCHOOL[x][0] for x in names); y = sum(SCHOOL[x][1] for x in names); return 100 * (a[2] - y) / (a[0] - n), 100 * a[3] / a[1]
BANDS = [(0, .1, 'under 10 percent'), (.1, .2, '10 to 20'), (.2, .3, '20 to 30'), (.3, .5, '30 to 50'), (.5, .7, '50 to 70'), (.7, .9, '70 to 90'), (.9, 1.01, '90 and more')]
def rows(A): n, w, m, e = tally(A); d = [gap(a) for a in A]; return [n, w, m, e, f'{100 * w / n:.1f}', sum(x >= 10 for x in d), sum(x <= -10 for x in d), f'{median(d):.1f}']
H = ['colleges', 'women_had_better_odds', 'men_had_better_odds', 'level', 'percent_women_better', 'women_ahead_by_10_points_or_more', 'men_ahead_by_10_points_or_more', 'middle_gap_in_points_women_minus_men']
def tables():
    T = {'1_colleges_by_year.tsv': [['fall'] + H] + [[y] + rows(list(YEAR[y].values())) for y in YEARS],
         '2_umass_and_william_and_mary_by_year.tsv': [['college', 'fall', *K, 'percent_of_men', 'percent_of_women']] + [[n, y, *YEAR[y][i], *(f'{p:.1f}' for p in pct(YEAR[y][i]))] for n, i in (('University of Massachusetts Amherst', UMASS), ('William & Mary', WM)) for y in YEARS],
         '3_umass_schools_fall_2024.tsv': [['school_or_college', 'first_year_applications', 'accepted', 'percent']] + [[k, *v, f'{100 * v[1] / v[0]:.1f}'] for k, v in SCHOOL.items()],
         '4_umass_if_all_applicants_to_a_school_were_men_and_left_out.tsv': [['left_out', 'percent_of_the_other_men', 'percent_of_women']] + [[' and '.join(n), *(f'{p:.1f}' for p in without(*n))] for n in (['Information and Computer Sciences'], ['Information and Computer Sciences', 'Engineering'], ['Information and Computer Sciences', 'Management'])],
         '5_fall_2024_by_smallest_number_of_applications.tsv': [['at_least_this_many_from_each_sex'] + H] + [[t] + rows([q(r) for r in NEW if min(q(r)[:2]) >= t]) for t in (1, 100, 500, 1000, 2000)],
         '6_fall_2024_by_share_admitted_and_kind.tsv': [['colleges_that_admit'] + H] + [[l] + rows([a for a in YEAR[2024].values() if lo <= (a[2] + a[3]) / (a[0] + a[1]) < hi]) for lo, hi, l in BANDS] + [[c] + rows([q(r) for r in BIG if r['control'] == c]) for c in ('public', 'private nonprofit', 'private for profit')],
         '7_every_college_fall_2024.tsv': [['college', 'state', 'control', *K, 'percent_of_men', 'percent_of_women', 'women_minus_men_in_points']] + [[r['college'], r['state'], r['control'], *q(r), *(f'{p:.1f}' for p in pct(q(r))), f'{gap(q(r)):.1f}'] for r in sorted(BIG, key=lambda r: -gap(q(r)))]}
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in T.items()}
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    ok('years', YEARS, [2001] + list(range(2013, 2025))); ok('colleges that report both sexes, fall 2024', len(NEW), 1766); ok('no college twice', len({r['unitid'] for r in NEW}), 1766)
    ok('one row, in 2001, admits more women than applied; none in any other year', [(y, i) for y, Y in YEAR.items() for i, a in Y.items() if a[2] > a[0] or a[3] > a[1]], [(2001, '157058')])
    A = list(YEAR[2024].values()); ok('fall 2024: colleges, women, men, level', tally(A), (1188, 931, 255, 2)); ok('percent', f'{100 * 931 / 1188:.1f}', '78.4')
    ok('a second way, on fractions', sum(a[3] / a[1] > a[2] / a[0] for a in A), 931)
    ok('by 10 points or more', [sum(gap(a) >= 10 for a in A), sum(gap(a) <= -10 for a in A)], [105, 14])
    ok('fall 2001', tally(YEAR[2001].values()), (837, 591, 234, 12)); ok('women better at more than half in every year', all(tally(YEAR[y].values())[1] * 2 > len(YEAR[y]) for y in YEARS)); ok('percent, every year', [rows(list(YEAR[y].values()))[4] for y in YEARS], ['70.6', '63.9', '70.2', '70.1', '69.5', '71.7', '69.2', '66.6', '72.4', '80.1', '80.0', '79.3', '78.4'])
    ok('UMass 2015, 2023, 2024', [[f'{p:.1f}' for p in pct(YEAR[y][UMASS])] for y in (2015, 2023, 2024)], [['57.9', '58.7'], ['48.4', '66.4'], ['52.1', '66.5']]); ok('UMass 2024, whole percent', [round(p) for p in pct(YEAR[2024][UMASS])], [52, 67]); ok('UMass 2015, whole percent', [round(p) for p in pct(YEAR[2015][UMASS])], [58, 59])
    ok('William & Mary 2013, 2024', [[f'{p:.1f}' for p in pct(YEAR[y][WM])] for y in (2013, 2024)], [['40.8', '28.8'], ['37.4', '32.1']]); ok('William & Mary: men better in every year', all(side(YEAR[y][WM]) == -1 for y in YEARS))
    S = {k: round(100 * v[1] / v[0]) for k, v in SCHOOL.items()}; ok('UMass schools', [S[k] for k in ('Engineering', 'Information and Computer Sciences', 'Nursing', 'Management', 'Whole campus')], [63, 40, 15, 42, 60]); ok('nursing is the lowest', min(S, key=S.get), 'Nursing')
    ok('the schools add up to the campus', [sum(v[i] for k, v in SCHOOL.items() if k != 'Whole campus') for i in (0, 1)], [50207, 29969])
    ok('computing left out', [f'{p:.1f}' for p in without('Information and Computer Sciences')], ['56.3', '66.5']); ok('computing and engineering left out', f"{without('Information and Computer Sciences', 'Engineering')[0]:.1f}", '52.8'); ok('computing and business left out', f"{without('Information and Computer Sciences', 'Management')[0]:.1f}", '72.9')
    g = tsv('high_school_grades.tsv'); ok('grades, lead of the girls', [f"{float(r['girls']) - float(r['boys']):.2f}" for r in g], ['0.20', '0.23'])
    low = [a for a in A if (a[2] + a[3]) / (a[0] + a[1]) < .1]; ok('colleges that admit under 10 percent', tally(low), (31, 17, 14, 0))
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
