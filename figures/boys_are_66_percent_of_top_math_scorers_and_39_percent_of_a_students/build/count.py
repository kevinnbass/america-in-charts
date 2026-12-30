#!/usr/bin/env python3
"""Boys' share of the top math scorers and of the A students: makes the tables from the saved sources.
  python3 build/count.py                  writes tables/*.tsv
  python3 build/count.py --check          makes them again, compares, and looks for each number in README.md and ALT.txt
  python3 build/count.py --papers FOLDER  counts again from the raw federal files: ADM2019.zip, ADM2023.zip and, if there, HSLS_2016_v1_0_CSV_Datasets.zip (needs numpy)
Reads only this folder (and FOLDER)."""
import csv, io, json, math, os, sys, zipfile
from collections import Counter
sys.dont_write_bytecode = True
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); S, T = os.path.join(ROOT, 'sources'), os.path.join(ROOT, 'tables')
A = '3.75-4.00'; BANDS = ('0.00-2.49', '2.50-2.99', '3.00-3.74', A)
TEST, GRADE = (1990, 1992, 1996, 2000, 2005, 2009, 2013, 2015, 2019, 2024), (1990, 2000, 2005, 2009, 2019)
def nr(name):
    """one answer of the NAEP data service: label -> (value, standard error)"""
    d = json.load(open(f'{S}/{name}.json', encoding='utf-8'))['result']
    return {r['varValueLabel'].replace('+', ' ') if len({x['year'] for x in d}) == 1 else (r['year'], r['varValueLabel']): (r['value'], r.get('stdError', 0)) for r in d}
def share(a, b, wa, wb):
    """boys' share of a group, from the percent of each sex in the group and each sex's share of all; with its standard error"""
    p = a[0] * wa[0] / (a[0] * wa[0] + b[0] * wb[0]); return 100 * p, 100 * p * (1 - p) * math.sqrt((a[1] / a[0]) ** 2 + (b[1] / b[0]) ** 2 + (wa[1] / wa[0] + wb[1] / wb[0]) ** 2)
def top(y, level='AD'): a, w = nr(f'test_{level}_{y}'), nr(f'test_RP_{y}'); return share(a['Male'], a['Female'], w['Male'], w['Female'])
def boys_a(y): return nr(f'grades_sex_in_band_{y}')['Male ' + A]
def students(): return [tuple(map(float, r)) for r in list(csv.reader(open(f'{S}/students_2009_cohort.tsv'), delimiter='\t'))[1:]]
def fifths(rows, k=5):
    rows = sorted(rows, key=lambda r: r[1]); total = sum(r[4] for r in rows); c = 0; out = [[[0, 0, 0], [0, 0, 0]] for _ in range(k)]
    for sex, sc, g, _, w in rows:
        q = min(int((c + w / 2) / total * k), k - 1); c += w; z = out[q][int(sex) - 1]; z[0] += w; z[1] += w * g; z[2] += 1
    return [[(z[1] / z[0], z[2]) for z in q] for q in out]
def cut(rows, col, percent):
    """the best rows until they hold this percent of all students; boys' share of them"""
    rows = sorted(rows, key=lambda r: -r[col]); total = sum(r[4] for r in rows); c = b = 0
    for r in rows:
        if 100 * c / total >= percent: break
        c += r[4]; b += r[4] * (r[0] == 1)
    return 100 * b / c
def graded(rows, line): t = sum(r[4] for r in rows); q = [r for r in rows if r[2] >= line]; w = sum(r[4] for r in q); return 100 * w / t, 100 * sum(r[4] for r in q if r[0] == 1) / w
def colleges():
    d = {}
    for r in csv.DictReader(open(f'{S}/colleges_admission_rules.tsv'), delimiter='\t'): c = d.setdefault(int(r['year']), Counter()); c['all'] += 1; c['test'] += r['test_rule'] == '1'; c['grades'] += r['grades_rule'] == '1'
    return d
def tables():
    t = {}; R = students(); f1, f2 = lambda v: f'{v:.1f}', lambda v: f'{v:.2f}'
    t['1_boys_share_of_top_scorers_and_of_a_students.tsv'] = [['year', 'boys_percent_of_top_scorers_level_advanced', 'standard_error', 'boys_percent_of_level_proficient_and_up', 'standard_error', 'boys_percent_of_a_students_in_math', 'standard_error']] + [
        [y] + ([f1(v) for v in (*top(y), *top(y, 'AP'))] if y in TEST else [''] * 4) + ([f1(v) for v in boys_a(y)] if y in GRADE else [''] * 2) for y in sorted({*TEST, *GRADE})]
    t['2_math_grades_by_sex.tsv'] = [['year', 'boys_average', 'girls_average', 'girls_lead', 'boys_percent_with_a_average', 'standard_error', 'girls_percent_with_a_average', 'standard_error']] + [
        [y, f2(m['Male'][0]), f2(m['Female'][0]), f2(m['Female'][0] - m['Male'][0]), *(f1(v) for v in (*b['Male ' + A], *b['Female ' + A]))] for y in GRADE for m, b in [(nr(f'grades_mean_{y}'), nr(f'grades_band_in_sex_{y}'))]]
    t['3_test_score_at_the_same_grade.tsv'] = [['year', 'math_average', 'boys_score', 'girls_score', 'boys_lead']] + [[y, k, f1(s[k + ' Male'][0]), f1(s[k + ' Female'][0]), f1(s[k + ' Male'][0] - s[k + ' Female'][0])] for y in (2005, 2009, 2019) for s in [nr(f'score_by_grade_{y}')] for k in BANDS]
    s, g = nr('score_by_course_2019'), nr('grades_mean_by_course_2019')
    t['4_same_highest_course_2019.tsv'] = [['highest_math_course', 'boys_score', 'girls_score', 'boys_average_grade', 'girls_average_grade']] + [[k[:-5], f1(s[k][0]), f1(s[k[:-5] + ' Female'][0]), f2(g[k][0]), f2(g[k[:-5] + ' Female'][0])] for k in s if k.endswith(' Male')]
    t['5_math_grade_at_the_same_test_score_2009_cohort.tsv'] = [['fifth_of_test_scores_1_is_lowest', 'boys_average_grade', 'girls_average_grade', 'girls_lead', 'boys_in_sample', 'girls_in_sample']] + [[k + 1, f2(b[0]), f2(w[0]), f2(w[0] - b[0]), b[1], w[1]] for k, (b, w) in enumerate(fifths(R))]
    t['6_equally_hard_to_reach_2009_cohort.tsv'] = [['math_average_at_least', 'percent_of_students_who_reach_it', 'boys_percent_of_them', 'boys_percent_of_as_many_top_test_scorers']] + [[l, f1(p), f1(b), f1(cut(R, 1, p))] for l in (4.0, 3.5, 3.0) for p, b in [graded(R, l)]]
    t['7_colleges_that_require_a_test.tsv'] = [['year', 'colleges', 'require_a_test', 'require_high_school_grades']] + [[y, c['all'], c['test'], c['grades']] for y, c in sorted(colleges().items())]
    m, r = nr('test_mean_2005_2024'), nr('reading_mean_2019_2024')
    t['8_average_scores_grade_12.tsv'] = [['subject', 'year', 'boys', 'girls']] + [['math', y, f1(m[y, 'Male'][0]), f1(m[y, 'Female'][0])] for y in (2005, 2009, 2013, 2015, 2019, 2024)] + [['reading', y, f1(r[y, 'Male'][0]), f1(r[y, 'Female'][0])] for y in (2019, 2024)]
    return {k: '\n'.join('\t'.join(map(str, q)) for q in v) + '\n' for k, v in t.items()}
def check():
    bad = 0
    def ok(what, a, b=True):
        nonlocal bad; bad += a != b; print('OK  ' if a == b else 'BAD ', what, '' if a is True else a, '' if a == b else f'wanted {b}')
    rd = lambda p: open(p, encoding='utf-8').read(); r0 = lambda v: int(v + .5)
    for n, x in tables().items(): ok('table made again: ' + n, os.path.exists(f'{T}/{n}') and rd(f'{T}/{n}') == x)
    ok('boys, top scorers 2019 and 2024', [r0(top(y)[0]) for y in (2019, 2024)], [66, 70]); ok('boys, top scorers, every test more than 60', min(top(y)[0] for y in TEST) > 60)
    ok('boys, A students 1990 and 2019', [r0(boys_a(y)[0]) for y in (1990, 2019)], [47, 39]); ok('boys, Proficient 2019 and 2024', [r0(top(y, 'AP')[0]) for y in (2019, 2024)], [54, 58])
    for y in GRADE:                                                     # a second way to the same share
        b, w = nr(f'grades_band_in_sex_{y}'), nr(f'grades_sex_{y}'); ok(f'A students {y}, second way within 0.1', abs(share(b['Male ' + A], b['Female ' + A], w['Male'], w['Female'])[0] - boys_a(y)[0]) < .1)
    b = [nr(f'grades_band_in_sex_{y}') for y in (1990, 2019)]; ok('A averages, boys and girls 1990 and 2019', [r0(x[s + ' ' + A][0]) for x in b for s in ('Male', 'Female')], [6, 6, 11, 17])
    s, g = nr('score_by_course_2019'), nr('grades_mean_by_course_2019'); ok('calculus, scores and grades', [r0(s['Calculus Male'][0]), r0(s['Calculus Female'][0]), round(g['Calculus Male'][0], 1), round(g['Calculus Female'][0], 1)], [196, 187, 3.4, 3.5])
    ok('A students score, boys and girls 2019', [r0(nr('score_by_grade_2019')[A + k][0]) for k in (' Male', ' Female')], [195, 181])
    r = nr('reading_mean_2019_2024'); ok('reading 2024, boys and girls', [r0(r[2024, k][0]) for k in ('Male', 'Female')], [277, 288])
    f = fifths(students()); ok('girls graded higher in every fifth', all(w[0] > b[0] for b, w in f)); ok('students in the sample', sum(x[1] for q in f for x in q), 15120)
    c = colleges(); ok('colleges that require a test 2019 and 2023, grades 2023', [c[2019]['test'], c[2023]['test'], c[2023]['grades']], [1084, 100, 1555])
    R_, L = rd(f'{ROOT}/README.md'), rd(f'{ROOT}/ALT.txt')
    for k in ('66%', '39%', '70%', '54%', '58%', '1,084', '1,555', '195', '181', '15,120', '196', '187', '288', '277', '3.39', '3.52'): ok('README has ' + k, k in R_)
    for k in ('66%', '39%', '70%', '47%'): ok('ALT has ' + k, k in L)
    for n in ('1_boys_share_of_top_scorers_and_of_a_students.tsv', '2_math_grades_by_sex.tsv'): ok('README names ' + n, n in R_)
    print('CHECK OK' if not bad else f'{bad} BAD'); return bad
def papers(F):
    bad = 0
    for y, want in ((2019, (1084, 1515)), (2023, (100, 1555))):
        z = zipfile.ZipFile(f'{F}/ADM{y}.zip'); n = sorted((x for x in z.namelist() if x.endswith('.csv')), key=lambda q: '_rv' in q)[-1]
        a = [{k.strip(): v.strip() for k, v in r.items() if k and v is not None} for r in csv.DictReader(io.StringIO(z.read(n).decode('utf-8-sig', 'replace')))]
        v = sum(r['ADMCON7'] == '1' for r in a), sum(r['ADMCON1'] == '1' for r in a); bad += v != want; print(y, n, 'test, grades', v, 'SAME' if v == want else 'DIFFERENT')
    p = f'{F}/HSLS_2016_v1_0_CSV_Datasets.zip'
    if not os.path.exists(p): print('student file not in the folder, not counted again'); return bad
    import numpy as np
    r = csv.reader(io.TextIOWrapper(zipfile.ZipFile(p).open('hsls_16_student_v1_0.csv'), encoding='latin-1')); h = next(r)
    i = [h.index(c) for c in ['X2SEX', 'X2TXMTSCOR', 'X3TGPAMAT', 'W3W1W2STUTR'] + [f'W3W1W2STUTR{k:03d}' for k in range(1, 201)]]; m = []
    for x in r:
        try: v = [float(x[k]) for k in i[:4]]
        except ValueError: continue
        if v[0] in (1, 2) and v[1] > 0 and 0 <= v[2] <= 4 and v[3] > 0: m.append(v[:3] + [float(x[k]) for k in i[3:]])
    m = np.array(m); girl, s, g, W = m[:, 0] == 2, m[:, 1], m[:, 2], m[:, 3:]; X = np.column_stack([np.ones(len(s)), girl, s, s ** 2])
    lead = [np.linalg.lstsq(X * np.sqrt(w)[:, None], g * np.sqrt(w), rcond=None)[0][1] for w in W.T]; e = math.sqrt(np.mean((np.array(lead[1:]) - lead[0]) ** 2))
    print(len(m), f'students; girls\' math average at the same test score: {lead[0]:+.3f}, standard error {e:.3f} (200 replicate weights)'); return bad + (len(m) != 15120 or round(lead[0], 2) != .27)
if __name__ == '__main__':
    if '--papers' in sys.argv: sys.exit(1 if papers(sys.argv[sys.argv.index('--papers') + 1]) else 0)
    if '--check' in sys.argv: sys.exit(1 if check() else 0)
    os.makedirs(T, exist_ok=True)
    for n, x in tables().items(): open(f'{T}/{n}', 'w', encoding='utf-8').write(x)
