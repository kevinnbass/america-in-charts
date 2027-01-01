#!/usr/bin/env python3
"""California community colleges, staff and students 2013-14 to 2023-24: makes the tables from sources/ and checks the numbers of the page and the cards.
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables and with the numbers in words; exit 1 on any difference"""
import csv, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/sources/{n}', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t'))
CHANGE = {q['group']: int(q['change_percent_2013_14_to_2023_24']) for q in tsv('audit_figure_9_full_time_equivalents.tsv')}
RATIO = {q['fiscal_year']: {k: float(v) for k, v in q.items() if k != 'fiscal_year'} for q in tsv('audit_table_a_ratios.tsv')}
DIST = {q['district']: {k: float(v) for k, v in q.items() if k != 'district'} for q in tsv('audit_table_c1_administrators.tsv')}
PRINTED = DIST.pop('Statewide')
STAFF = {q['staff']: {k: float(v) for k, v in q.items() if k != 'staff'} for q in tsv('audit_tables_c1_c2_c3_statewide.tsv')}
TEN = tsv('audit_table_5_ten_districts.tsv')
STUD = {q['fiscal_year']: float(q['full_time_equivalent_students']) for q in tsv('chancellor_2026_students.tsv')}
YEARS = list(PRINTED); A, B = '2013-14', '2022-23'
HOLES = sorted(d for d, v in DIST.items() if any(v[y] < 1 for y in YEARS if y >= A))
def grow(a, b): return 100 * (b / a - 1)
def total(y, leave=()): return sum(v[y] for d, v in DIST.items() if d not in leave)
def whole(x): return int(x + 0.5)
NAMES = {'administrator': 'administrators', 'support': 'support staff', 'faculty': 'faculty', 'student': 'students'}
def tables():
    d = [[k, f'{v[A]:.2f}', f'{v[B]:.2f}', f'{grow(v[A], v[B]):+.1f}' if v[A] else '', 'zero or under one in some year' if k in HOLES else ''] for k, v in DIST.items()]
    out = [['all 73 districts, as printed', f'{PRINTED[A]:.2f}', f'{PRINTED[B]:.2f}', f'{grow(PRINTED[A], PRINTED[B]):+.1f}'],
           [f'{73 - len(HOLES)} districts without a zero or under one', f'{total(A, HOLES):.2f}', f'{total(B, HOLES):.2f}', f'{grow(total(A, HOLES), total(B, HOLES)):+.1f}']]
    t = {'1_change_2013_14_to_2023_24.tsv': [['group', 'change_percent']] + [[NAMES[k], f'{CHANGE[k]:+d}'] for k in NAMES],
         '2_students_per_administrator_every_year.tsv': [['fiscal_year', 'students_per_administrator', 'students_per_faculty', 'students_per_support']] + [[y, f"{v['students_per_administrator']:.2f}", f"{v['students_per_faculty']:.2f}", f"{v['students_per_support']:.2f}"] for y, v in RATIO.items()],
         '3_staff_statewide_every_year.tsv': [['fiscal_year'] + list(STAFF)] + [[y] + [f'{v[y]:.2f}' for v in STAFF.values()] for y in YEARS],
         '4_administrators_by_district_2013_14_and_2022_23.tsv': [['district', A, B, 'change_percent', 'note']] + d,
         '5_without_the_districts_with_holes.tsv': [['districts', A, B, 'change_percent']] + out,
         '6_ten_reviewed_districts.tsv': [list(TEN[0])] + [[q['district']] + [f'{float(v):+.2f}' for k, v in q.items() if k != 'district'] for q in TEN],
         '7_students_2021_22_to_2025_26.tsv': [['fiscal_year', 'full_time_equivalent_students', 'change_percent_since_2021_22']] + [[y, f'{v:.2f}', f"{grow(STUD['2021-22'], v):+.1f}"] for y, v in STUD.items()]}
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in t.items()}
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    s = {y: v['students_per_administrator'] for y, v in RATIO.items()}
    ok('changes in percent', CHANGE, {'student': -9, 'support': 7, 'faculty': 3, 'administrator': 45})
    ok('students per administrator', [whole(s[y]) for y in (A, B, '2023-24')], [357, 205, 224]); ok('change in percent', f"{grow(s[A], s['2023-24']):.0f}", '-37')
    ok('the lowest year', min(s, key=s.get), B); ok('students per faculty job', [f"{RATIO[y]['students_per_faculty']:.0f}" for y in (A, '2023-24')], ['33', '29'])
    ok('the two findings agree: students implied by +45 percent and the ratio', f"{100 * (1.45 * s['2023-24'] / s[A] - 1):.0f}", '-9')
    ok('73 districts', len(DIST), 73); ok('districts add up to the printed total within 0.1 in every year', all(abs(total(y) - PRINTED[y]) < 0.1 for y in YEARS)); ok('the same printed total in both files', STAFF['administrators'] == PRINTED)
    ok('administrators, 2013-14 and 2022-23', [f'{PRINTED[y]:,.0f}' for y in (A, B)], ['3,272', '4,748']); ok('growth to 2022-23, all', f'{grow(PRINTED[A], PRINTED[B]):.1f}', '45.1')
    ok('districts with a zero or under one', HOLES, ['Barstow', 'Calbright', 'Citrus', 'Feather River', 'Mt. San Jacinto', 'Victor Valley']); ok('growth without them', f'{grow(total(A, HOLES), total(B, HOLES)):.1f}', '47.2')
    ok('districts with more and with fewer administrators in 2022-23', [sum(v[B] > v[A] for v in DIST.values()), sum(v[B] < v[A] for v in DIST.values())], [62, 11])
    ok('of ten: administrators up and students down', sum(float(q['administrators']) > 0 > float(q['students']) for q in TEN), 7); ok('of ten: administrators up', sum(float(q['administrators']) > 0 for q in TEN), 8)
    ok('students 2021-22 to 2025-26', f"{grow(STUD['2021-22'], STUD['2025-26']):.0f}", '26')
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
