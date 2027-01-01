#!/usr/bin/env python3
"""Public schools using security cameras: makes the tables from sources/ and checks the numbers of the page and the cards.
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables and with the numbers in words; exit 1 on any difference"""
import csv, gzip, math, os, sys
from decimal import Decimal as D, ROUND_HALF_UP
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    o = gzip.open if n.endswith('.gz') else open
    with o(f'{ROOT}/sources/{n}', 'rt', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t'))
def r0(x): return int(D(str(x)).quantize(D(1), ROUND_HALF_UP))
CAM = 'used_security_cameras_percent'
ALL = tsv('digest_2023_table_233_50.tsv'); YEARS = [q['school_year'] for q in ALL]; SHARE = {q['school_year']: D(q[CAM]) for q in ALL}
OLD = {q['group']: D(q[CAM]) for q in tsv('survey_2000_table_28.tsv')}; NEW = {q['group']: D(q[CAM]) for q in tsv('digest_2023_table_233_60.tsv')}
SIZES = ['Less than 300', '300 to 499', '500 to 999', '1,000 or more']; LEVELS = ['Elementary', 'Middle', 'Secondary/high', 'Combined/other']
SCHOOLS = [(int(q['C0146']), int(q['IC0146']), float(q['FINALWGT']), int(q['FR_SIZE']), int(q['FR_LVELX'])) for q in tsv('survey_2022_camera_answers.tsv.gz')]
def weighted(rows): rows = list(rows); return 100 * math.fsum(r[2] for r in rows if r[0] == 1) / math.fsum(r[2] for r in rows)
PULSE = tsv('school_pulse_panel_cameras.tsv')
NOTE = {'2013-14': 'another, smaller survey, on paper or online', '2019-20': 'collection affected by the pandemic'}
def tables():
    t = {'1_schools_using_cameras_every_survey_year.tsv': [['school_year', 'used_security_cameras_percent', 'standard_error', 'points_since_the_survey_before', 'note']] + [[q['school_year'], q[CAM], q['standard_error'], f'{D(q[CAM]) - D(ALL[i - 1][CAM]):+}' if i else '', NOTE.get(q['school_year'], '')] for i, q in enumerate(ALL)],
         '2_by_number_of_students.tsv': [['students', 'percent_1999_2000', 'percent_2021_22']] + [[s, OLD[s], NEW[s]] for s in SIZES],
         '3_counted_from_the_answers_2021_22.tsv': [['group', 'schools_that_answered', 'percent_weighted']] + [[n, len(g), f'{weighted(g):.1f}'] for n, g in [('All public schools', SCHOOLS)] + [(s, [r for r in SCHOOLS if r[3] == i]) for i, s in enumerate(SIZES, 1)] + [(s, [r for r in SCHOOLS if r[4] == i]) for i, s in enumerate(LEVELS, 1)]],
         '4_random_metal_detector_checks.tsv': [['school_year', 'percent', 'standard_error']] + [[q['school_year'], q['random_metal_detector_checks_percent'], q['standard_error_metal_detectors']] for q in ALL],
         '5_another_survey_since_2022.tsv': [['month', 'percent', 'standard_error']] + [[q['month'], q[CAM], q['standard_error']] for q in PULSE]}
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in t.items()}
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    ok('ten survey years', YEARS, '1999-2000 2003-04 2005-06 2007-08 2009-10 2013-14 2015-16 2017-18 2019-20 2021-22'.split())
    ok('share in every survey year', [str(SHARE[y]) for y in YEARS], '19.4 36.0 42.8 55.0 61.1 75.1 80.6 83.5 91.1 92.6'.split())
    ok('rounded for the cards', [r0(SHARE[y]) for y in YEARS], [19, 36, 43, 55, 61, 75, 81, 84, 91, 93])
    ok('each survey is above the one before', all(SHARE[a] < SHARE[b] for a, b in zip(YEARS, YEARS[1:])))
    ok('points from first to last and in the last step', [str(SHARE['2021-22'] - SHARE[y]) for y in ('1999-2000', '2019-20')], ['73.2', '1.5'])
    ok('standard errors, 2019-20 and 2021-22', [q['standard_error'] for q in ALL[-2:]], ['0.79', '0.62'])
    ok('the older table has the same first number', OLD['All public schools'], r0(SHARE['1999-2000'])); ok('the newer table has the same last number', NEW['Total'], SHARE['2021-22'])
    ok('by size, 1999-2000', [str(OLD[s]) for s in SIZES], ['10', '17', '21', '39']); ok('by size, 2021-22', [str(NEW[s]) for s in SIZES], ['91.9', '92.1', '92.7', '95.4'])
    yes = [r for r in SCHOOLS if r[0] == 1]; ok('answers and yes answers, 2021-22', (len(SCHOOLS), len(yes)), (2687, 2536)); ok('without weights', f'{100 * len(yes) / len(SCHOOLS):.2f}', '94.38')
    ok('answers filled in by the office', sum(r[1] == 7 for r in SCHOOLS), 6); ok('with weights', f'{weighted(SCHOOLS):.4f}', '92.6291')
    ok('schools those stand for', (round(math.fsum(r[2] for r in yes), -3), round(math.fsum(r[2] for r in SCHOOLS))), (79000, 85257))
    ok('our count by size and level equals the printed table', [f'{weighted(r for r in SCHOOLS if r[c] == i):.1f}' for c, g in ((3, SIZES), (4, LEVELS)) for i, _ in enumerate(g, 1)], [str(NEW[s]) for s in SIZES + LEVELS])
    ok('metal detector checks, first and last', [ALL[i]['random_metal_detector_checks_percent'] for i in (0, -1)], ['7.2', '6.2'])
    ok('the other survey, 2022, 2024 and 2025', [q[CAM] for q in PULSE], ['93', '95', '97'])
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
