#!/usr/bin/env python3
"""Top grades (A or A*) of boys and girls at A level in England: makes the tables from sources/ and checks the numbers of the page and the cards.
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables and with the numbers in words; exit 1 on any difference"""
import csv, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/sources/{n}', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t'))
D = {}
for q in tsv('a_level_rows_by_sex.tsv'):
    try: D[int(q['time_period'][:4]) + 1, q['subject_name'], q['characteristic_value']] = (float(q['perc_astar_a_grade_achieved']), int(q['entry_count']), q['perc_astar_grade_achieved'], q['data_version'])
    except ValueError: pass
T = 'Total subjects'; YEARS = sorted({y for y, s, _ in D if s == T}); NEW = range(2018, YEARS[-1] + 1)
B = lambda y, s=T: D[y, s, 'Male'][0]
G = lambda y, s=T: D[y, s, 'Female'][0]
lead = lambda y, s=T: round(G(y, s) - B(y, s), 1)  # points by which girls were ahead; below zero boys were
WHO = {2020: 'teachers', 2021: 'teachers'}
LEAF = sorted({s for _, s, _ in D if (not s.startswith('Total') and s != 'STEM subjects') or s == 'Total Music'})
SAME = [s for s in LEAF if all((y, s, w) in D for y in NEW for w in ('Male', 'Female'))]
WT = {s: D[2019, s, 'Male'][1] + D[2019, s, 'Female'][1] for s in SAME}
def fixed(y): return sum(WT[s] * (G(y, s) - B(y, s)) for s in SAME) / sum(WT.values())  # every subject weighs in every year what it weighed in 2019
def rebuilt(y):
    def m(w):
        q = [D[y, s, w] for s in LEAF if (y, s, w) in D]; return sum(a[0] * a[1] for a in q) / sum(a[1] for a in q)
    return m('Female') - m('Male')
OFQ = {}
for q in tsv('ofqual_2022_same_earlier_grades.tsv'): OFQ.setdefault(q['exam'], {})[int(q['year'])] = float(q['boys_minus_girls_points'])
def swing(a, b): return sum(lead(b, s) > lead(a, s) for s in SAME)
def words(v): return 'even' if v == 0 else ('girls by ' if v > 0 else 'boys by ') + f'{abs(v):.1f}'
def tables():
    a = [['summer', 'who_set_the_grades', 'boys_A_or_A*_percent', 'girls_A_or_A*_percent', 'ahead', 'boys_A*_only', 'girls_A*_only', 'grades_boys', 'grades_girls', 'version']]
    a += [[y, WHO.get(y, 'exams'), *(f'{x:.1f}' if y >= 2018 else f'{x:.0f}' for x in (B(y), G(y))), words(lead(y)) if y >= 2018 else words(lead(y)).replace('.0', ''), D[y, T, 'Male'][2], D[y, T, 'Female'][2], D[y, T, 'Male'][1], D[y, T, 'Female'][1], D[y, T, 'Male'][3].lower()] for y in YEARS]
    b = [['exam', *map(str, range(2018, 2023))]] + [[k, *(words(-v[y]) for y in range(2018, 2023))] for k, v in OFQ.items()]
    c = [['subject', *(f'{w}_{y}' for y in (2019, 2021, 2026) for w in ('boys', 'girls')), 'ahead_2019', 'ahead_2021', 'ahead_2026']] + [[s, *(f'{f(y, s):.1f}' for y in (2019, 2021, 2026) for f in (B, G)), *(words(lead(y, s)) for y in (2019, 2021, 2026))] for s in SAME]
    d = [['summer', 'all_grades_together', 'added_up_from_single_subjects', 'every_subject_weighs_as_in_2019']] + [[y, words(lead(y)), words(round(rebuilt(y), 1)), words(round(fixed(y), 1))] for y in NEW]
    t = {'1_top_grades_every_year.tsv': a, '2_same_earlier_grades_2018_2022.tsv': b, '3_single_subjects.tsv': c, '4_other_ways_to_count.tsv': d}
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in t.items()}
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    ok('boys and girls, 2019', (B(2019), G(2019)), (25.8, 25.7)); ok('2020', (B(2020), G(2020)), (36.2, 39.3)); ok('2021', (B(2021), G(2021)), (41.4, 46.2))
    ok('2022', (B(2022), G(2022)), (35.2, 37.4)); ok('2025', (B(2025), G(2025)), (29.2, 28.9)); ok('2026', (B(2026), G(2026)), (29.3, 28.4))
    ok('the bars', [lead(y) for y in NEW], [-0.4, -0.1, 3.1, 4.8, 2.2, 0.4, 0.4, -0.3, -0.9]); ok('2010 to 2017, whole points', [int(lead(y)) for y in range(2010, 2018)], [2, 1, 2, 1, 0, 0, 0, -1])
    ok('more than half of the lead was gone in 2022', lead(2022) < lead(2021) / 2)
    for y in YEARS[-17:]: ok(f'{y}: boys and girls together give the total', abs((B(y) * D[y, T, 'Male'][1] + G(y) * D[y, T, 'Female'][1]) / (D[y, T, 'Male'][1] + D[y, T, 'Female'][1]) - D[y, T, 'All students'][0]) <= (0.1 if y >= 2018 else 1))
    ok('added up from single subjects, never off by more than 0.2', all(abs(rebuilt(y) - lead(y)) <= 0.2 for y in NEW))
    ok('math, 2019, 2021, 2026', [(B(y, 'Maths'), G(y, 'Maths')) for y in (2019, 2021, 2026)], [(42.6, 39.4), (52.9, 56.6), (44.1, 40.4)])
    ok('subjects, and how many moved to the girls 2019-2021 and to the boys 2021-2026', (len(SAME), swing(2019, 2021), sum(lead(2026, s) < lead(2021, s) for s in SAME)), (36, 29, 30))
    ok('fixed mix', [round(fixed(y), 1) for y in (2019, 2021, 2026)], [3.0, 8.1, 2.7])
    ok('Ofqual, A or above', [OFQ['A level, grade A or above'][y] for y in range(2018, 2023)], [3.4, 2.5, 0.0, -1.9, 0.5]); ok('Ofqual, GCSE 7 or above', [OFQ['GCSE, grade 7 or above'][y] for y in range(2018, 2023)], [-5.0, -5.4, -7.3, -7.3, -5.7])
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
