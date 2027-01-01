#!/usr/bin/env python3
"""Math GPA of US high school graduates: makes the tables from sources/.
  python3 build/count.py                   writes tables/*.tsv
  python3 build/count.py --check           counts again, compares with the tables and the numbers on the cards; exit 1 on one changed digit
  python3 build/count.py --official FILE   checks that every piece in sources/report_2022_pieces.txt stands word for word in the official file"""
import csv, os, re, sys
from decimal import Decimal as D
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def read(n):
    with open(f'{ROOT}/{n}', encoding='utf-8') as f: return f.read()
def pieces():
    l = read('sources/report_2022_pieces.txt').splitlines(); return {l[i][4:]: l[i + 1] for i in range(0, len(l), 2)}
def tsv(n): return list(csv.DictReader(read('sources/' + n).splitlines(), delimiter='\t'))
P = pieces()
def rows(piece):
    """{name: {year: (value, standard error, differs from 2019)}} of one table of the report; its file writes the year 2000 as 2e3"""
    out = {}
    for r in re.findall(r'\{((?:\d{4}|2e3):[^{}]*)\}', P[piece]):
        v = {int(float(y)): x for y, x in re.findall(r'(?:^|,)(\d{4}|2e3):"?([\d.#]+)"?', r)}
        star = dict(re.findall(r'"(\d{4})__1":"([^"]*)"', r)); se = dict(re.findall(r'"(\d{4})__2":"?([\d.]+)', r))
        out[re.search(r'name:"([^"]+)"', r)[1]] = {y: (v[y], se[str(y)], star[str(y)] == '*') for y in sorted(v)}
    return out
def gpa(): return {y: D(v[0]) for y, v in rows('T6 average GPA by subject')['Mathematics'].items()}
def older(): return {int(q['year']): q['math_gpa'] for q in tsv('report_2011_figure_9_math.tsv')}
def scores(): return {int(y): (D(v), s == '*') for y, v, s in re.findall(r'\{year:(\d{4}),name:"All graduates",value:"?(\d+)(\*?)"?\}', P['T35 test scores, all graduates'])}
def quarters(): return rows('T37 test scores by math GPA quarter')
def credits(): return {y: D(v[0]) for y, v in rows('T2 average math credits')['Mathematics'].items()}
yes = lambda b: 'yes' if b else 'no'
def tables():
    m = rows('T6 average GPA by subject'); M = m['Mathematics']; o = older(); s = scores(); q = quarters(); c = rows('T2 average math credits')['Mathematics']; t = rows('T16 math courses')
    T = {'1_math_gpa_every_year.tsv': [['class_of', 'math_gpa_report_of_2022', 'standard_error', 'differs_significantly_from_2019', 'math_gpa_report_of_2011']] + [
            [y, *((M[y][0], M[y][1], yes(M[y][2]) if y != 2019 else '') if y in M else ('', '', '')), o.get(y, '')] for y in sorted({*M, *o})],
         '2_math_test_scores_of_the_graduates.tsv': [['class_of', 'all_graduates', *(k.lower().replace(' ', '_') + '_quarter_by_math_gpa' for k in q)]] + [[y, s[y][0] if y in s else '', *(q[k][y][0] for k in q)] for y in (2005, 2009, 2019)],
         '3_math_courses.tsv': [['class_of', 'average_math_credits', 'percent_with_credit_in_algebra_2', 'percent_with_credit_in_calculus']] + [[y, c[y][0], t['Algebra II'][y][0], t['Calculus'][y][0]] for y in c],
         '4_gpa_in_six_subjects.tsv': [['subject', *M, 'change_1990_to_2019']] + [[k, *(f'{D(x[0]):.2f}' for x in v.values()), f'{D(v[2019][0]) - D(v[1990][0]):+.2f}'] for k, v in m.items()],
         '5_math_scores_2009_and_2019_by_grades.tsv': [['graduates', 'class_of', 'average_math_score', 'differs_significantly_from_2019']] + [['All graduates', y, s[y][0], yes(s[y][1]) if y != 2019 else ''] for y in (2009, 2019)] + [
            [f'{n} quarter by math grades', y, q[k][y][0], yes(q[k][y][2]) if y != 2019 else ''] for k, n in (('Top', 'Top'), ('Middle top', 'Second'), ('Middle bottom', 'Third'), ('Bottom', 'Bottom')) for y in (2009, 2019)]}
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in T.items()}
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items(): ok('table ' + n, read('tables/' + n) == x)
    S = lambda d: {k: str(v) for k, v in d.items()}; g, s, q = gpa(), scores(), quarters(); M = rows('T6 average GPA by subject')['Mathematics']
    ok('math GPA', S(g), {1990: '2.33', 2000: '2.59', 2009: '2.65', 2019: '2.77'}); ok('change from 1990, 2000, 2009 to 2019', [str(g[2019] - g[y]) for y in (1990, 2000, 2009)], ['0.44', '0.18', '0.12'])
    ok('all three earlier classes differ significantly from 2019', all(M[y][2] for y in (1990, 2000, 2009)))
    ok('older series', list(older().items()), [(1990, '2.34'), (1994, '2.44'), (1998, '2.56'), (2000, '2.60'), (2005, '2.63'), (2009, '2.65')])
    ok('test scores, all graduates', {y: (str(v), b) for y, (v, b) in s.items()}, {2009: ('156', True), 2019: ('151', False)})
    ok('quarters by math GPA, 2005, 2009, 2019', {k: [x[0] for x in v.values()] for k, v in q.items()}, {'Top': ['178', '182', '180'], 'Middle top': ['156', '161', '157'], 'Middle bottom': ['141', '146', '141'], 'Bottom': ['128', '133', '127']})
    ok('quarters that differ from 2019: in 2009', [k for k in q if q[k][2009][2]], ['Middle top', 'Middle bottom', 'Bottom']); ok('quarters that differ from 2019: in 2005', [k for k in q if q[k][2005][2]], [])
    ok('math credits', S(credits()), {1990: '3.2', 2000: '3.6', 2009: '3.9', 2019: '4.2'}); t = rows('T16 math courses')
    ok('Algebra II, percent', [x[0] for x in t['Algebra II'].values()], ['56', '71', '80', '85']); ok('calculus, percent', [x[0] for x in t['Calculus'].values()], ['7', '13', '18', '16'])
    ok('GPA rose from 1990 to 2019 in all six subjects', [D(v[2019][0]) > D(v[1990][0]) and v[1990][2] for v in rows('T6 average GPA by subject').values()], [True] * 6)
    ok('grade points', ''.join(f"{x['grade']}{float(x['points']):g}" for x in tsv('grade_points.tsv')), 'A4B3C2D1F0')
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
def official(f):
    with open(f, encoding='utf-8') as h: s = h.read()
    no = [k for k, v in P.items() if v not in s]; print(f'{len(P) - len(no)} of {len(P)} pieces stand in the official file', no or ''); return bool(no)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    if '--official' in sys.argv: sys.exit(official(sys.argv[sys.argv.index('--official') + 1]))
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
