#!/usr/bin/env python3
"""Who led in math, graded blind and graded by the teacher: makes the tables from sources/ and checks the numbers of the page and the cards.
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables and with the numbers in words; exit 1 on any difference"""
import csv, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/sources/{n}', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t'))
S = tsv('scores_by_study.tsv'); A = tsv('american_grades_at_the_same_score.tsv')
F = lambda q, k: float(q[k])
def one(study, measure, place=None):
    r = [q for q in S if q['study'] == study and q['measure'] == measure and (place is None or q['place'] == place)]; assert len(r) == 1, (study, measure); return r[0]
BLIND, TEACHER = one('france', 'math, graded blind'), one('france', "math, teachers' grades")
def gaps(q): return F(q, 'girls_minus_boys'), F(q, 'girls_minus_boys') + F(q, 'interaction')  # the girls' lead on the test, and in the teachers' grades
WHITE = 'kindergarten, white children'
COUNTRIES = [('France', 'grade 6', F(BLIND, 'girls') - F(BLIND, 'boys'), F(TEACHER, 'girls') - F(TEACHER, 'boys')),
             ('Germany', 'grade 9', *gaps(one('germany', 'Math'))),
             ('United States', 'kindergarten, white children', F(one('usa', 'math test', WHITE), 'girls_minus_boys'), F(one('usa', "math, teachers' grades", WHITE), 'girls_minus_boys'))]
SW = {k: one('sweden', k) for k in ('graded by own teacher', 'same essays graded blind')}
def own_minus_blind(who): return F(SW['graded by own teacher'], who) - F(SW['same essays graded blind'], who)
def tables():
    lead = lambda g: ('girls by ' if g > 0 else 'boys by ') + f'{abs(g):.3f}'
    fr = [['subject', 'graded', 'boys', 'girls', 'who_led']] + [[q['measure'].split(',')[0], q['measure'].split(', ')[1], q['boys'], q['girls'], lead(F(q, 'girls') - F(q, 'boys'))] for q in S if q['study'] == 'france']
    co = [['country', 'who', 'math_test', 'teachers_grades']] + [[c, w, lead(a), lead(b)] for c, w, a, b in COUNTRIES]
    de = [['subject', 'test_graded_without_names', 'teachers_grades']] + [[q['measure'], *map(lead, gaps(q))] for q in S if q['study'] == 'germany']
    sw = [['who', 'own_teacher', 'same_essay_graded_blind', 'difference']] + [[w, f"{F(SW['graded by own teacher'], w):.2f}", f"{F(SW['same essays graded blind'], w):.2f}", f'{own_minus_blind(w):.2f}'] for w in ('boys', 'girls')]
    us = [['children', 'grade', 'boys_grade_gap_at_the_same_test_score', 'and_at_the_same_rated_behavior', 'children_counted']] + [[q['children'], q['grade'], f"{F(q, 'test_only'):+.3f}", f"{F(q, 'test_and_behavior'):+.3f}", q['n']] for q in A]
    t = {'1_france_scores.tsv': fr, '2_math_lead_in_three_countries.tsv': co, '3_germany_six_subjects.tsv': de, '4_sweden_same_essays_twice.tsv': sw, '5_american_math_grades_at_the_same_score.tsv': us}
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in t.items()}
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    for q in S:
        if q['study'] == 'france':
            b, g, nb, ng = (F(q, k) for k in ('boys', 'girls', 'n_boys', 'n_girls'))
            ok('France, printed difference, ' + q['measure'], f'{g - b:.3f}', f"{F(q, 'girls_minus_boys'):.3f}"); ok('France, all pupils together are within 0.003 of zero, ' + q['measure'], abs((b * nb + g * ng) / (nb + ng)) < 0.003)
    ok('France, pupils', 2332 + 2158, 4490); ok('France, the four bars', [q[k] for q in (BLIND, TEACHER) for k in ('boys', 'girls')], ['0.072', '-0.075', '-0.083', '0.087'])
    m = gaps(one('france_first_term_model', 'math, both')); ok("France, the paper's own model for the first term", [f'{x:.3f}' for x in m], ['-0.152', '0.166'])
    m = gaps(one('france_third_term_model', 'math, both')); ok("France, the paper's own model for the third term", [f'{x:.3f}' for x in m], ['-0.045', '0.214'])
    g = one('germany_grade_points', "Math, teachers' grades, 6 is best"); ok('Germany, math, test and grades', [f'{x:.3f}' for x in COUNTRIES[1][2:]], ['-0.162', '0.076'])
    ok('Germany, the same from the plain grade averages', f"{(F(g, 'girls') - F(g, 'boys')) / 1.047:.3f}", '0.076')
    ok('Germany, subjects in which the girls gain with the teacher', sum(F(q, 'interaction') > 0 for q in S if q['study'] == 'germany'), 6)
    ok('the math lead changes hands in all three', all(a < 0 < b for *_, a, b in COUNTRIES)); ok('the six bars', [f'{abs(x):.2f}' for c in COUNTRIES for x in c[2:]], ['0.15', '0.17', '0.16', '0.08', '0.06', '0.12'])
    ok('Sweden, what the own teacher gave on top', [f'{own_minus_blind(w):.3f}' for w in ('boys', 'girls')], ['1.527', '1.526']); ok('Sweden, essays', 858 + 855, 1713)
    ok('United States, white children, same score', [q['test_only'] for q in A[:3]], ['-0.0621', '-0.0823', '-0.149']); ok('the same with behavior', [q['test_and_behavior'] for q in A[:3]], ['0.0452', '0.0226', '-0.0290'])
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
