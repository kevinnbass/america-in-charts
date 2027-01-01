#!/usr/bin/env python3
"""12th-grade boys below the lowest reading level: makes the tables from the saved federal files and tests every number that is used.
  python3 build/count.py            writes tables/*.tsv, then tests
  python3 build/count.py --check    writes nothing; fails (exit 1) when a number or a table has changed
Python 3, standard library only. Reads only sources/."""
import html, json, os, re, sys, zipfile
import xml.etree.ElementTree as ET
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S, T = os.path.join(ROOT, 'sources'), os.path.join(ROOT, 'tables')
SEX = (('Male', 'boys'), ('Female', 'girls'))
def load(n):
    """{(year, form, label): (value, standard error)}; form R2 = no extra help allowed (1992 to 1998), R3 = help allowed (since 1998)"""
    d = json.load(open(f'{S}/reading_grade12_{n}.json', encoding='utf-8')); assert d['status'] == 200, n
    return {(r['year'], r['sample'], r['varValueLabel']): (r['value'], r.get('stdError') or 0) for r in d['result'] if r['isStatDisplayable']}
def sheet(path, name):
    """rows of one sheet of an .xlsx as lists of text, cells at their place"""
    z = zipfile.ZipFile(path); N = '{http://schemas.openxmlformats.org/spreadsheetml/2006/main}'; R = '{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id'
    ss = [''.join(t.text or '' for t in si.iter(N + 't')) for si in ET.fromstring(z.read('xl/sharedStrings.xml'))]
    rel = {r.get('Id'): r.get('Target') for r in ET.fromstring(z.read('xl/_rels/workbook.xml.rels'))}
    rid = [s.get(R) for s in ET.fromstring(z.read('xl/workbook.xml')).iter(N + 'sheet') if s.get('name') == name][0]; out = []
    for row in ET.fromstring(z.read('xl/' + rel[rid].lstrip('/').removeprefix('xl/'))).iter(N + 'row'):
        x = []
        for c in row.iter(N + 'c'):
            i = 0
            for ch in re.match('[A-Z]+', c.get('r'))[0]: i = i * 26 + ord(ch) - 64
            x += [''] * (i - 1 - len(x)); v = c.find(N + 'v')
            x.append(''.join(t.text or '' for t in c.iter(N + 't')) if c.get('t') == 'inlineStr' else '' if v is None else ss[int(v.text)] if c.get('t') == 's' else v.text)
        out.append([a.replace('\xa0', ' ').strip() for a in x])
    return out
BB = load('bb_sex'); KEYS = sorted({(y, f) for y, f, _ in BB})
LINE = [k for k in KEYS if k != (1998, 'R2')]                  # one point a test: 1998 with the form used since
def grades():
    t = open(f'{S}/transcript_study_grade_average_by_sex.txt', encoding='utf-8').read(); g = {}
    for a, b, c, d, n in re.findall(r'\{1990:([\d.]+),2e3:([\d.]+),2009:([\d.]+),2019:([\d.]+),name:"(Male|Female)"', t): g[n] = {1990: float(a), 2000: float(b), 2009: float(c), 2019: float(d)}
    return g
def digest():
    H = open(f'{S}/nces_digest_table_219_10.html', encoding='utf-8', errors='replace').read(); o = {}
    for tr in re.findall(r'<tr.*?</tr>', H, re.S):
        x = [re.sub(r'\s+', ' ', html.unescape(re.sub('<[^>]+>', ' ', re.sub(r'<sup.*?</sup>', '', z, flags=re.S)))).strip() for z in re.findall(r'<t[dh].*?</t[dh]>', tr, re.S)]
        if x and re.match(r'\d{4}-\d\d', x[0]): o[x[0].split()[0]] = [z for z in x[1:] if z]
    return o
def dropouts():
    """Census table A-5b, men 18 and 19: year -> (all, dropped out), thousands; the first row of a year is the revised one"""
    o, on = {}, False
    for r in sheet(f'{S}/census_hst_enroll05b.xlsx', 'hst_enroll05b'):
        if r and r[0].startswith('All Races'): on = r[0] == 'All Races, Male'
        elif r and not re.match(r'\d{4}', r[0]) and r[0] and len([c for c in r if c]) == 1: on = False
        elif on and r and re.match(r'\d{4}', r[0]): o.setdefault(int(r[0][:4]), (float(r[1].replace(',', '')), float(r[4].replace(',', ''))))
    return o
RACES = ['White', 'Black', 'Hispanic', 'Asian/Pacific Islander', 'American Indian/Alaska Native', 'Two or more races']
PAR = ['Did not finish high school', 'Graduated high school', 'Some education after high school', 'Graduated college']
def tables():
    c = lambda v: '' if v is None else f'{v[0]:.1f}'; e = lambda v: '' if v is None else f'{v[1]:.1f}'; t = {}; form = {'R2': 'no extra help allowed', 'R3': 'extra help allowed'}
    a = load('bb_all'); t['1_below_the_lowest_level_grade_12.tsv'] = [['year', 'test_form', 'boys_percent', 'boys_standard_error', 'girls_percent', 'girls_standard_error', 'all_percent']] + [[y, form[f], c(BB[y, f, 'Male']), e(BB[y, f, 'Male']), c(BB[y, f, 'Female']), e(BB[y, f, 'Female']), c(a[y, f, 'All students'])] for y, f in KEYS]
    for n, f, L, h in (('2_by_parents_schooling.tsv', 'bb_pared_sex', PAR, 'most_schooling_of_a_parent'), ('3_by_race.tsv', 'bb_race_sex', RACES, 'group')):
        d = load(f); t[n] = [['sex', h, *[f'{y}_{"old" if k == "R2" else "new"}' for y, k in KEYS]]] + [[s2, l, *[c(d.get((y, k, f'{l}+{s}'))) for y, k in KEYS]] for s, s2 in SEX for l in L]
    g = grades(); t['4_average_grade_of_graduates.tsv'] = [['year', 'boys', 'girls']] + [[y, f"{g['Male'][y]:.2f}", f"{g['Female'][y]:.2f}"] for y in (1990, 2000, 2009, 2019)]
    d = digest(); t['5_diplomas_from_public_schools.tsv'] = [['school_year', 'estimated_percent_with_a_diploma_within_four_years', 'diplomas_to_boys']] + [['1991-92', afgr('1991-92'), ''], ['2022-23', afgr('2022-23'), boys_diplomas()]]
    q = dropouts(); t['6_men_18_and_19_who_dropped_out.tsv'] = [['year', 'thousands', 'dropped_out_thousands', 'percent']] + [[y, f'{q[y][0]:.0f}', f'{q[y][1]:.0f}', f'{100 * q[y][1] / q[y][0]:.1f}'] for y in sorted(q) if y >= 1990]
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in t.items()}
def afgr(y): return [x for x in digest()[y] if re.fullmatch(r'\d\d\.\d', x)][0]
def boys_diplomas(): return digest()['2022-23'][4]
def test():
    bad = 0
    def ok(what, got, want):
        nonlocal bad; good = got == want; bad += not good; print('OK ' if good else 'BAD', what, got, '' if good else f'expected {want}')
    r = lambda v: round(v[0]); F, N = (1992, 'R2'), (2024, 'R3')
    ok('boys below the lowest level, 1992 and 2024', (r(BB[(*F, 'Male')]), r(BB[(*N, 'Male')])), (25, 37)); ok('girls, 1992 and 2024', (r(BB[(*F, 'Female')]), r(BB[(*N, 'Female')])), (16, 27))
    ok('more boys than girls below it in every test', all(BB[y, f, 'Male'][0] > BB[y, f, 'Female'][0] for y, f in KEYS), True)
    ok('2024 is the highest of all tests, boys', max(KEYS, key=lambda k: BB[(*k, 'Male')][0]), N)
    p = load('bb_pared_sex'); ok('boys with a parent who finished college, 1992 and 2024', (r(p[(*F, 'Graduated college+Male')]), r(p[(*N, 'Graduated college+Male')])), (16, 28)); ok('girls with a parent who finished college, 1992 and 2024, rounded from the source', (r(p[(*F, 'Graduated college+Female')]), r(p[(*N, 'Graduated college+Female')])), (9, 19)); ok('the README has them', '| 9% | 19% |' in open(f'{os.path.dirname(os.path.dirname(os.path.abspath(__file__)))}/README.md', encoding='utf-8').read(), True)
    g = grades(); ok('average grade of boys, 1990 and 2019', (g['Male'][1990], g['Male'][2019]), (2.59, 3.0)); ok('boys\' grades went up in every count', g['Male'][1990] < g['Male'][2000] < g['Male'][2009] < g['Male'][2019], True)
    ok('public school pupils with a diploma within four years, 1992 and 2023', (afgr('1991-92'), afgr('2022-23')), ('74.2', '87.4')); ok('diplomas to boys, public schools, 2022-23', boys_diplomas(), '1,712,277')
    H = re.sub(r'\s+', ' ', html.unescape(re.sub('<[^>]+>', ' ', open(f'{S}/governing_board_five_takeaways_grade12.html', encoding='utf-8', errors='replace').read())))
    ok('the Governing Board\'s sentence', 'about a third of 12th graders likely cannot draw general conclusions based on concepts presented explicitly in a text' in H, True)
    L = open(f'{S}/naep_achievement_levels.json', encoding='utf-8-sig').read(); ok('the department\'s description of the lowest level', 'locate and identify relevant details in the text in order to support literal comprehension.' in L, True)
    # second way: the official workbook, all eleven columns
    w = {x[0]: [round(float(re.sub(r'[^\d.]', '', v))) for v in x[12:23]] for x in sheet(f'{S}/2024_results_appendix_g12reading.xlsx', 'Ach Level G12') if x and x[0] in ('Male', 'Female')}
    for s, n in SEX: ok(f'official workbook, {n}, all eleven columns', w[s], [r(BB[y, f, s]) for y, f in KEYS])
    # third way: boys and girls by their shares give the total
    q, a = load('rp_sex'), load('bb_all'); ok('boys and girls by their shares give the total within 0.1', max(abs(sum(q[y, f, s][0] * BB[y, f, s][0] for s in ('Male', 'Female')) / 100 - a[y, f, 'All students'][0]) for y, f in KEYS) < .1, True)
    se = (BB[(*F, 'Male')][1] ** 2 + BB[(*N, 'Male')][1] ** 2) ** .5; ok('the boys\' rise is more than nine standard errors', (BB[(*N, 'Male')][0] - BB[(*F, 'Male')][0]) / se > 9, True)
    # what the mix of pupils can explain: boys of 2024 with the mix by race of 1992
    b, m = load('bb_race_sex'), load('rp_race_sex'); u = [x for x in RACES if (*F, f'{x}+Male') in b and (*F, f'{x}+Male') in m]; k = sum(m[(*F, f'{x}+Male')][0] for x in u)
    std = lambda yr: sum(m[(*F, f'{x}+Male')][0] * b[(*yr, f'{x}+Male')][0] for x in u) / k; ok(f'boys with the mix by race of 1992 ({len(u)} groups): 1992, 2024', (round(std(F), 1), round(std(N), 1)), EXP_MIX)
    # what fewer dropouts can explain at the very most: every boy who stays now and would have left then is below the level
    o = dropouts(); then, now = (o[1991][1] / o[1991][0], o[2024][1] / o[2024][0]); top = (BB[(*F, 'Male')][0] * (1 - then) + 100 * (then - now)) / (1 - now); ok('men 18 and 19 who dropped out, 1991 and 2024; the most that staying can explain', (round(100 * then, 1), round(100 * now, 1), round(top, 1)), EXP_STAY)
    return bad
EXP_MIX, EXP_STAY = (24.8, 33.5), (13.7, 6.4, 30.7)
if __name__ == '__main__':
    t = tables(); bad = 0
    if '--check' in sys.argv:
        for n, x in t.items():
            same = open(f'{T}/{n}', encoding='utf-8').read() == x; bad += not same; print('OK ' if same else 'BAD', 'table', n)
    else:
        os.makedirs(T, exist_ok=True)
        for n, x in t.items(): open(f'{T}/{n}', 'w', encoding='utf-8').write(x)
    bad += test(); print('ALL OK' if not bad else f'{bad} BAD'); sys.exit(1 if bad else 0)
