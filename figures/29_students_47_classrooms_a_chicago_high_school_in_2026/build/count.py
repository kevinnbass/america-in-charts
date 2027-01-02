#!/usr/bin/env python3
"""Douglass Academy, Chicago: makes the tables from sources/ and checks the numbers of the page and the cards.
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables and the numbers in words; exit 1 on any difference"""
import csv, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/sources/{n}', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t'))
SPACE = tsv('space_use_rows.tsv'); D = {q['school_year']: q for q in SPACE if q['school_id'] == '610245'}; NOW = [q for q in SPACE if q['school_year'] == '2026-27']
GRADES = {int(q['fall']): q for q in tsv('douglass_students_by_grade.tsv')}; BIRTHS = {int(q['year']): int(q['births_to_chicago_residents']) for q in tsv('chicago_births.tsv')}
JOBS = tsv('douglass_jobs.tsv'); DAYS = sorted({q['day'] for q in JOBS})
def students(y): return sum(int(GRADES[y][f'grade_{g}']) for g in range(7, 13))
def jobs(d): f = [q for q in JOBS if q['day'] == d and q['filled'] == 'yes']; return len(f), sum(q['day'] == d for q in JOBS) - len(f), round(sum(float(q['yearly_salary_usd']) + float(q['yearly_benefits_usd']) for q in f))
ROOMS, SEATS, PUPILS = (int(float(D['2026-27'][k])) for k in ('permanent_classrooms', 'ideal_capacity', 'students_20th_day'))
def tables():
    t = {'1_douglass_students_2005_2026.tsv': [['fall', 'grades_7_and_8', 'grades_9_to_12', 'all', 'freshmen']] + [[y, int(q['grade_7']) + int(q['grade_8']), students(y) - int(q['grade_7']) - int(q['grade_8']), students(y), q['grade_9']] for y, q in GRADES.items()],
         '2_douglass_building.tsv': [['school_year', 'students', 'classrooms', 'room_for_whole_building', 'room_after_special_small_and_other_rooms_are_taken_out']] + [[y, q['students_20th_day'], q['permanent_classrooms'], q['ideal_capacity'], q['adjusted_capacity']] for y, q in D.items()],
         '3_douglass_staff.tsv': [['day', 'people_on_the_list', 'open_jobs', 'yearly_pay_and_benefits_usd']] + [[d, *jobs(d)] for d in DAYS],
         '4_births_to_chicago_residents.tsv': [['year', 'births', 'change_since_2007_percent']] + [[y, b, f'{100 * (b / BIRTHS[2007] - 1):+.1f}'] for y, b in BIRTHS.items()]}
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in t.items()}
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    ok('students, classrooms, room for, 2026-27', (PUPILS, ROOMS, SEATS), (29, 47, 1128)); ok('47 rooms of 30, at 80 percent', 47 * 30 * 8 // 10, SEATS)
    ok('two files agree on the students of fall 2024, 2025 and 2026', [int(D[f'{y}-{y % 100 + 1}']['students_20th_day']) for y in (2024, 2025, 2026)], [students(y) for y in (2024, 2025, 2026)])
    ok('grades add up to the printed total, every fall', all(students(y) == int(q['total_printed']) for y, q in GRADES.items())); ok('every fall 2005 to 2026', list(GRADES), list(range(2005, 2027)))
    ok('students in fall 2007 and 2026', (students(2007), students(2026)), (561, 29)); ok('freshmen in fall 2026', int(GRADES[2026]['grade_9']), 7); ok('2007 is the first fall without grades 7 and 8', min(y for y, q in GRADES.items() if q['grade_7'] == q['grade_8'] == '0'), 2007)
    ok('staff, open jobs, pay on September 30, 2026', jobs('2026-09-30'), (24, 3, 2953590)); ok('pay and benefits a student', round(jobs('2026-09-30')[2] / PUPILS), 101848); ok('staff on the two earlier days', [jobs(d)[0] for d in DAYS[:2]], [26, 28])
    ok('schools in the list, and underutilized', (len(NOW), sum(q['status'] == 'Underutilized' for q in NOW)), (483, 285)); ok('schools with more classrooms than students', [q['school'] for q in NOW if float(q['permanent_classrooms']) > int(q['students_20th_day'])], ['DOUGLASS HS'])
    ok('births 2007 and 2023, change', (BIRTHS[2007], BIRTHS[2023], f'{100 * (BIRTHS[2023] / BIRTHS[2007] - 1):.1f}'), (46254, 26950, '-41.7')); ok('every year 2007 to 2023', list(BIRTHS), list(range(2007, 2024))); ok('births rose in', [y for y in range(2008, 2024) if BIRTHS[y] > BIRTHS[y - 1]], [2014])
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
