#!/usr/bin/env python3
"""High school seniors below the lowest reading level: makes the tables from the official files in sources/ and checks every number of the page and the cards.
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables and with the printed numbers; exit 1 on any difference
Needs Python 3 and nothing else."""
import csv, os, re, sys, zipfile
from xml.etree import ElementTree as ET
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
N = '{http://schemas.openxmlformats.org/spreadsheetml/2006/main}'; RID = '{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id'
def sheet(path, name):
    """{cell: (text, starred)} of one sheet; the workbook keeps its significance star in the number format of the cell"""
    with zipfile.ZipFile(f'{ROOT}/sources/{path}') as z:
        ss = [''.join(t.text or '' for t in si.iter(N + 't')) for si in ET.fromstring(z.read('xl/sharedStrings.xml'))]
        st = ET.fromstring(z.read('xl/styles.xml')); fm = {e.get('numFmtId'): e.get('formatCode') for e in st.iter(N + 'numFmt')}
        star = ['"*"' in fm.get(e.get('numFmtId'), '') for e in st.find(N + 'cellXfs')]
        rel = {r.get('Id'): r.get('Target') for r in ET.fromstring(z.read('xl/_rels/workbook.xml.rels'))}
        rid = next(s.get(RID) for s in ET.fromstring(z.read('xl/workbook.xml')).iter(N + 'sheet') if not name or s.get('name') == name)   # no name: the first sheet
        out = {}
        for c in ET.fromstring(z.read('xl/' + rel[rid].lstrip('/').removeprefix('xl/'))).iter(N + 'c'):
            v = c.find(N + 'v')
            if c.get('t') == 'inlineStr': x = ''.join(t.text or '' for t in c.iter(N + 't'))
            elif v is None: continue
            else: x = ss[int(v.text)] if c.get('t') == 's' else v.text
            out[c.get('r')] = (x.replace('\xa0', ' ').strip(), star[int(c.get('s', '0'))])
        return out
def tsv(n):
    with open(f'{ROOT}/sources/{n}', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
def num(c):
    i = 0
    for ch in c: i = i * 26 + ord(ch) - 64
    return i
def let(i): return (let((i - 1) // 26) if i > 26 else '') + chr(65 + (i - 1) % 26)
def row(d, first, r, years):
    """11 tests from one row: {(year, form): (value, differs significantly from 2024)}"""
    o = {}
    for k in range(11):
        c = let(num(first) + k); y = d[f'{c}{years}'][0]; v, s = d[f'{c}{r}']; o[int(y[:4]), 'without' if '¹' in y else 'with'] = (float(v), s)
    return o
BOOK = '2024_results_appendix_g12reading.xlsx'
A, P = sheet(BOOK, 'Ach Level G12'), sheet(BOOK, 'Percentile G12')
assert [A[c][0] for c in ('A8', 'A19', 'A20', 'A31', 'A51', 'M6', 'AT6')] == ['All students', 'Male', 'Female', 'Public', 'Not English learners', 'Below NAEP Basic', 'At NAEP Advanced'], 'labels'
assert [P[c][0] for c in ('A7', 'M5', 'X5', 'AI5', 'AT5', 'BE5')] == ['All students', '10th percentile', '25th percentile', '50th percentile', '75th percentile', '90th percentile'], 'labels'
ALL, BOYS, GIRLS, PUBLIC = (row(A, 'M', r, 7) for r in (8, 19, 20, 31)); TOP = row(A, 'AT', 8, 7); MEAN = row(A, 'B', 8, 7)
PCT = {p: row(P, c, 7, 6) for p, c in ((10, 'M'), (25, 'X'), (50, 'AI'), (75, 'AT'), (90, 'BE'))}
KEYS = list(ALL); A0, Z = (1992, 'without'), (2024, 'with'); LINE = [k for k in KEYS if k != (1998, 'without')]   # one point a test; 1998 with the form used since
CHANGE = {p: PCT[p][Z][0] - PCT[p][A0][0] for p in PCT}
def dropouts():
    """Census table A-5b, both sexes, 18 and 19 years old: year -> (all, dropped out) in thousands"""
    d = sheet('census_hst_enroll05b.xlsx', None); o, on = {}, False
    for r in range(1, 400):
        a = d.get(f'A{r}', ('',))[0]
        if a.startswith('All Races'): on = a == 'All Races, Both Sexes'
        elif on and re.match(r'\d{4}', a) and int(a[:4]) >= 1990: o.setdefault(int(a[:4]), (int(float(d[f'B{r}'][0])), int(float(d[f'E{r}'][0]))))
    return o
DROP = dropouts(); rate = lambda y: 100 * DROP[y][1] / DROP[y][0]
def ceiling(y):
    """percent below Basic in 2024 if every person who no longer drops out were tested and below, and nothing else had changed since 1992"""
    a, b = rate(y), rate(2024); return 100 * ((100 - a) * ALL[A0][0] / 100 + a - b) / (100 - b)
MONEY = {q['school_year']: int(q['current_spending_per_pupil_in_fall_enrollment_2024_25_dollars']) for q in tsv('digest_236_55_current_spending_per_pupil.tsv')}
WORDS = {q['from']: q for q in tsv('passages.tsv')}
def tables():
    f = lambda v: f'{v[0]:.2f}'; yes = lambda v, k: '' if k == Z else 'yes' if v[1] else 'no'
    T = {'1_below_the_lowest_level_every_test.tsv': [['year', 'extra_help_for_disabled_pupils_and_english_learners', 'all_percent', 'boys_percent', 'girls_percent', 'public_schools_percent', 'all_differs_significantly_from_2024']] + [[k[0], 'allowed' if k[1] == 'with' else 'not allowed', *[f(d[k]) for d in (ALL, BOYS, GIRLS, PUBLIC)], yes(ALL[k], k)] for k in KEYS],
         '2_scores_from_the_weakest_to_the_best.tsv': [['year', 'extra_help_for_disabled_pupils_and_english_learners', *[f'percentile_{p}' for p in PCT], 'average']] + [[k[0], 'allowed' if k[1] == 'with' else 'not allowed', *[f(PCT[p][k]) for p in PCT], f(MEAN[k])] for k in KEYS],
         '3_change_1992_to_2024_by_percentile.tsv': [['percentile', 'score_1992', 'score_2024', 'change', 'significant']] + [[p, f(PCT[p][A0]), f(PCT[p][Z]), f'{CHANGE[p]:+.2f}', 'yes' if PCT[p][A0][1] else 'no'] for p in PCT],
         '4_dropped_out_at_18_and_19.tsv': [['year', 'people_thousands', 'dropped_out_thousands', 'percent']] + [[y, *DROP[y], f'{rate(y):.1f}'] for y in sorted(DROP)],
         '5_if_every_kept_pupil_were_below_the_level.tsv': [['dropout_rate_of', 'percent_dropped_out', 'percent_dropped_out_2024', 'percent_below_basic_1992', 'most_this_could_explain_percent', 'percent_below_basic_2024']] + [[y, f'{rate(y):.1f}', f'{rate(2024):.1f}', f(ALL[A0]), f'{ceiling(y):.1f}', f(ALL[Z])] for y in (1991, 1993)],
         '6_spending_per_public_school_pupil.tsv': [['school_year', 'current_spending_per_pupil_2024_25_dollars']] + [[k, v] for k, v in MONEY.items()]}
    T['7_each_test_since_1992.tsv'] = [['year', 'extra_help_for_disabled_pupils_and_english_learners', 'below_basic_percent', 'printed_on_the_chart']] + [[k[0], 'allowed' if k[1] == 'with' else 'not allowed', repr(ALL[k][0]), f'{ALL[k][0]:.0f}%'] for k in LINE]
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in T.items()}
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    r2 = lambda d: [f'{d[k][0]:.2f}' for k in KEYS]; z = lambda v: f'{v[0]:.0f}'
    ok('tests', [k[0] for k in KEYS], [1992, 1994, 1998, 1998, 2002, 2005, 2009, 2013, 2015, 2019, 2024])
    ok('below Basic, all', r2(ALL), '20.31 25.49 23.02 23.67 26.33 27.47 25.81 25.42 28.02 29.91 31.83'.split())
    ok('below Basic, boys', r2(BOYS), '24.79 31.49 29.80 30.46 33.28 33.47 31.41 29.88 32.36 35.44 36.55'.split())
    ok('below Basic, girls', r2(GIRLS), '16.07 19.57 16.67 17.18 19.56 21.86 20.25 20.82 23.72 24.29 26.96'.split())
    ok('1992 and 2024 as printed: all, boys, girls, public', [z(d[k]) for d in (ALL, BOYS, GIRLS, PUBLIC) for k in (A0, Z)], ['20', '32', '25', '37', '16', '27', '22', '33'])
    ok('1994 and 2013 as printed', [z(ALL[1994, 'without']), z(ALL[2013, 'with'])], ['25', '25']); ok('every earlier test differs significantly from 2024, all', all(ALL[k][1] for k in KEYS[:-1]))
    ok('boys and girls, 1992 differs significantly', [BOYS[A0][1], GIRLS[A0][1]], [True, True]); ok('boys, girls, 2019 differs significantly', [BOYS[2019, 'with'][1], GIRLS[2019, 'with'][1]], [False, True])
    ok('points up since 1992, and of them by 1994', [f'{ALL[k][0] - ALL[A0][0]:.1f}' for k in (Z, (1994, 'without'))], ['11.5', '5.2'])
    ok('tests in which the share went down', [b[0] for a, b in zip(LINE, LINE[1:]) if ALL[b][0] < ALL[a][0]], [1998, 2009, 2013])
    ok('percentiles, 1992', [f'{PCT[p][A0][0]:.0f}' for p in PCT], ['249', '271', '294', '315', '333']); ok('percentiles, 2024', [f'{PCT[p][Z][0]:.0f}' for p in PCT], ['224', '255', '286', '313', '335'])
    ok('their change', [f'{CHANGE[p]:+.2f}' for p in PCT], ['-24.41', '-15.41', '-7.69', '-2.43', '+1.98']); ok('which changes are significant', [PCT[p][A0][1] for p in PCT], [True, True, True, True, False])
    ok('average', [z(MEAN[A0]), z(MEAN[Z])], ['292', '283']); ok('Advanced', [f'{TOP[k][0]:.1f}' for k in (A0, Z)], ['3.9', '5.5'])
    ok('dropped out at 18 and 19', [f'{rate(y):.1f}' for y in (1991, 1993, 2013, 2019, 2024)], ['13.3', '11.8', '6.2', '5.8', '5.6']); ok('no row for 1992', 1992 not in DROP)
    ok('between 2013 and 2024, lowest and highest', [f'{f(rate(y) for y in range(2013, 2025)):.1f}' for f in (min, max)], ['5.3', '7.5'])
    ok('most that fewer dropouts could explain', [f'{ceiling(y):.1f}' for y in (1991, 1993)], ['26.8', '25.5'])
    ok('that as a share of the rise, percent', [f'{100 * (ceiling(y) - ALL[A0][0]) / (ALL[Z][0] - ALL[A0][0]):.0f}' for y in (1991, 1993)], ['57', '45']); ok('points up since 1994', f"{ALL[Z][0] - ALL[1994, 'without'][0]:.1f}", '6.3')
    md = open(f'{ROOT}/README.md', encoding='utf-8').read()
    ok('table of the page', all(f"| {' | '.join(f'{d[k][0]:.1f}%' for d in (ALL, BOYS, GIRLS, PUBLIC))} |" in md for k in KEYS))
    ok('spending', [MONEY['1991-92'], MONEY['2022-23'], f"{100 * MONEY['2022-23'] / MONEY['1991-92'] - 100:.0f}"], [11548, 17553, '52'])
    w = lambda k: WORDS[k]['words']; B = 'achievement levels, reading, grade 12, '
    ok('cut score in both descriptions', [WORDS[B + y]['cut_score'] for y in ('1992 to 2007, Basic', '2009 to 2024, Basic')], ['265 of 500'] * 2)
    ok('words of Basic', 'identify elements of meaning and form and relate them to the overall meaning of the text' in w(B + '2009 to 2024, Basic'))
    ok('words of the Governing Board', 'about a third of 12th graders likely cannot draw general conclusions based on concepts presented explicitly in a text' in w('Governing Board, third takeaway'))
    ok('the department says the same of the percentiles', all(x in w('national trends, percentiles') for x in ('lower by 24 and 15 points', '8 points lower', '2 points lower')))
    ok('sample', '24,300 twelfth-graders from 1,500 schools' in w('samples, size') and '68 percent at grade 12' in w('samples, participation'))
    with open(f'{ROOT}/ALT__v2.txt', encoding='utf-8') as f: v2 = f.read()
    ok('the ten bars in ALT__v2.txt', ', '.join(f'{z(ALL[k])}% in {k[0]}' for k in LINE) in v2); ok('and above the first chart', v2.split(': ', 1)[1].strip() in md)
    ok('the timeline has the same ten tests since 1992', [int(k[-4:]) for k in WORDS if k.startswith('timeline, ') and int(k[-4:]) >= 1992], [k[0] for k in LINE])
    ok('each with reading and grade 12', all('reading' in w(k).lower() and '12)' in w(k) for k in WORDS if k.startswith('timeline, '))); ok('and one in 1990', 'timeline, 1990' in WORDS)
    ok('the new test of 1992', 'a completely new, innovative assessment' in w('Reading In and Out of School, PDF page 8')); ok('1992 is the lowest of the ten', min(LINE, key=lambda k: ALL[k][0]), A0)
    ok('charter and other public schools, 2024', [A['A34'][0], A['W7'][0][:4], f"{float(A['W34'][0]):.0f}", A['A35'][0], f"{float(A['W35'][0]):.0f}"], ['Charter', '2024', '38', 'Public, noncharter', '33'])
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
