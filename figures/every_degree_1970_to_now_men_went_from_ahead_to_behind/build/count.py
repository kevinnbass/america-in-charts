#!/usr/bin/env python3
"""Recounts this page and fails when a number changed.
  python3 build/count.py                    the tables, README.md, LIMITS.md and ALT.txt, and the pages next to this one where they are there
  python3 build/count.py --papers FOLDER    also makes the degrees again from the official files and looks up the measures in the saved papers (names in sources.tsv)"""
import csv, html, json, os, re, sys, zipfile
sys.dont_write_bytecode = True
H = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(H); T = ROOT + '/tables'; FIG = os.path.dirname(ROOT)
sys.path.insert(0, H); import degrees
read = lambda p: open(p, encoding='utf-8', errors='replace').read()
def tsv(p):
    L = read(p).rstrip('\n').split('\n'); h = L[0].split('\t'); return [dict(zip(h, l.split('\t'))) for l in L[1:]]
bad = done = 0
def ok(what, a, b=True):
    global bad, done; g = a == b; done += 1; bad += not g
    if not g: print('BAD ', what, a, f'wanted {b}')

def stand(m, w, unit, better):
    if abs(m - w) < .5 and unit == 'percent': return 'LEVEL'
    return 'AHEAD' if (m > w) == (better == 'higher') else 'BEHIND'

def check():
    D = tsv(T + '/1_degrees_by_level_1970_2024.tsv'); S = {(int(r['school_year_ending']), r['level']): (int(r['men']), int(r['women'])) for r in D}
    ok('four levels, 55 years', len(S), 220)
    for r in D: ok('share ' + r['school_year_ending'] + r['level'], f"{100 * int(r['men']) / (int(r['men']) + int(r['women'])):.2f}", r['men_percent'])
    R, L, A = read(ROOT + '/README.md'), read(ROOT + '/LIMITS.md'), read(ROOT + '/ALT.txt'); share = {}
    for l in degrees.LEVELS:
        p = {y: 100 * S[y, l][0] / sum(S[y, l]) for y in range(1970, 2025)}; share[l] = p
        ok(l + ' men ahead in 1970, behind in 2024', p[1970] > 50 > p[2024])
        last = max(y for y in p if p[y] >= 50) + 1
        ok(f'README row {l}', f'| {l} | {p[1970]:.0f}% | {p[2024]:.0f}% | {S[1970, l][0]:,} | {S[2024, l][0]:,} | {S[1970, l][1]:,} | {S[2024, l][1]:,} | {last} |' in R)
        ok('ALT ' + l, f'{p[1970]:.0f}' in A and f'{p[2024]:.0f}' in A)
        ok(l + ': men earn more than in 1970, women grew faster', S[1970, l][0] < S[2024, l][0] and S[2024, l][1] / S[1970, l][1] > S[2024, l][0] / S[1970, l][0])
    ok('the rounded shares', [f'{share[l][y]:.0f}' for l in degrees.LEVELS for y in (1970, 2024)], ['57', '38', '57', '42', '61', '39', '90', '41'])
    M = tsv(T + '/2_the_33_measures.tsv'); now = []
    for r in M:
        n = stand(float(r['men_newest']), float(r['women_newest']), r['unit'], r['better']); now.append(n); ok('now: ' + r['measure'], n, r['men_now'])
        if r['men_first']:
            a, b = float(r['men_first']), float(r['women_first']); ok('then: ' + r['measure'], 'LEVEL' if r['unit'] == 'percent' and abs(a - b) <= .5 + 1e-9 else stand(a, b, r['unit'], r['better']), r['men_then'])
        ok('README has measure ' + r['number'], f"| {r['number']} | {r['measure']} | {r['men_newest']} | {r['women_newest']} | {r['newest_year']} | {r['men_now'].lower()} |" in R)
    ok('33 measures: behind, ahead, level', (len(M), now.count('BEHIND'), now.count('AHEAD'), now.count('LEVEL')), (33, 20, 12, 1))
    C = tsv(T + '/5_measures_a_critic_would_add.tsv')
    for r in C: ok('critic: ' + r['measure'], stand(float(r['men']), float(r['women']), r['unit'], r['better']), r['men_now'])
    k = now + [r['men_now'] for r in C]; k = (k.count('BEHIND'), k.count('AHEAD'), k.count('LEVEL')); ok('with the five of a critic', k, (20, 17, 1))
    ok('README and LIMITS say so', '%d behind, %d ahead and %d level' % k in R and 'behind on %d, ahead on %d, level on %d' % k in L)
    ok('from ahead to behind', sum(r['men_then'] == 'AHEAD' and r['men_now'] == 'BEHIND' for r in M), 5)
    six = tsv(T + '/3_the_six_steps.tsv')
    for r in six:
        ok('step turned: ' + r['step'], (stand(float(r['men_1970']), float(r['women_1970']), '', r['better']), stand(float(r['men_newest']), float(r['women_newest']), '', r['better'])), ('AHEAD', 'BEHIND'))
        for l in degrees.LEVELS:
            if r['step'].startswith(l): ok('step ' + l, (r['men_1970'], r['men_newest']), (f'{share[l][1970]:.1f}', f'{share[l][2024]:.1f}'))
    ok('six steps', len(six), 6)
    O = tsv(T + '/4_offices_and_programs_in_the_law.tsv'); h = [r for r in O if r['kind'].startswith('health office')]
    ok('health offices ordered for women, for men; allowed for men', [sum(r['for'] == w and k in r['kind'] for r in h) for w, k in (('women', 'ordered'), ('men', 'ordered'), ('men', 'allowed'))], [8, 0, 1])
    for w in ('7.6 years', '17 bills', '67.5% in 2016', '6.8 years'): ok('README or LIMITS says ' + w, w in R + L)
    near(M)

def near(M):
    """rows that come from other pages of this repository, looked up in their tables"""
    N = {6: ('boys_are_66_percent_of_top_math_scorers_and_39_percent_of_a_students', '8_average_scores_grade_12.tsv', lambda r: r['subject'] == 'reading', 'boys', 'girls'),
         7: ('boys_are_66_percent_of_top_math_scorers_and_39_percent_of_a_students', '8_average_scores_grade_12.tsv', lambda r: r['subject'] == 'math', 'boys', 'girls'),
         8: ('boys_are_66_percent_of_top_math_scorers_and_39_percent_of_a_students', '2_math_grades_by_sex.tsv', None, 'boys_percent_with_a_average', 'girls_percent_with_a_average'),
         11: ('men_are_now_rarer_in_college_than_women_were_in_1972', '2_in_college_the_fall_after_high_school_1960_2024.tsv', None, 'boys_in_college_by_october_percent', 'girls_in_college_by_october_percent'),
         18: ('a_mans_pay_rose_42_percent_in_13_years_then_7_percent_in_52', '1_pay_1960_2025.tsv', None, 'man_2025_dollars', 'woman_2025_dollars'),
         21: ('work_kills_eleven_men_for_every_woman_in_america', '1_killed_at_work_1992_2024.tsv', None, 'men', 'women'),
         22: ('more_men_aged_25_to_29_live_with_their_parents_than_with_a_wife', '2_men_and_women_25_to_34_1960_2026.tsv', None, 'men_percent', 'women_percent'),
         24: ('when_parents_live_apart_4_of_5_children_live_with_their_mother', '1_children_by_parent_1960_2026.tsv', None, 'father_percent_of_one_parent', 'mother_percent_of_one_parent'),
         33: ('federal_law_orders_eight_health_offices_for_women_and_none_for_men', '1_life_expectancy_1900_2025.tsv', None, 'men', 'women')}
    for n, (d, f, k, m, w) in N.items():
        p = f'{FIG}/{d}/tables/{f}'
        if not os.path.exists(p): print('     not here, not compared:', d); continue
        t = {next(v for q, v in r.items() if 'year' in q)[:4]: (float(r[m]), float(r[w])) for r in tsv(p) if not k or k(r)}; r = M[n - 1]
        for a, b, c in (('first_year', 'men_first', 'women_first'), ('newest_year', 'men_newest', 'women_newest')): ok(f'{r["measure"]} {r[a]}', (float(r[b]), float(r[c])), t.get(r[a]))
    p = FIG + '/federal_law_orders_eight_health_offices_for_women_and_none_for_men/tables/'
    if os.path.exists(p):
        ok('bills', len(tsv(p + '3_bills_for_an_office_of_mens_health.tsv')), 17); ok('offices', sorted(r['section'] for r in tsv(p + '2_offices_in_the_us_code.tsv')), sorted(r['law'] for r in tsv(T + '/4_offices_and_programs_in_the_law.tsv') if r['kind'].startswith('health office')))

def cells(p): return [[x for x in (re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', c))).strip() for c in re.findall(r'<t[hd].*?</t[hd]>', tr, re.S | re.I)) if x] for tr in re.findall(r'<tr.*?</tr>', read(p), re.S | re.I)]
def sheet(p):
    z = zipfile.ZipFile(p); s = [html.unescape(re.sub('<[^>]+>', '', x)) for x in re.findall(r'<si>(.*?)</si>', z.read('xl/sharedStrings.xml').decode(), re.S)]
    return [[s[int(v)] if 't="s"' in a else v for a, v in re.findall(r'<c ([^>]*[^/>])>(?:<f>.*?</f>)?<v>(.*?)</v>', r, re.S)] for r in re.findall(r'<row .*?</row>', z.read('xl/worksheets/sheet1.xml').decode(), re.S)]

def papers(F):
    n = lambda s: int(s.replace(',', '')); c = cells(F + '/nces_d23_315.20.html'); c = c[next(i for i, r in enumerate(c) if r == ['2022']):]; p = [n(r[1]) for r in c if r and r[0] == 'Professors'][:2]; c = [r for r in cells(F + '/nces_d23_318.30.html') if r and r[0] == 'Engineering' and len(r) > 9][0]
    q = next(r for r in sheet(F + '/census_hstpov4.xlsx') if r and r[0] == '2025' and r[1] == '36760'); x = read(F + '/bjs_hvus25.txt'); x = x[x.index('TABLE 3\nRate of homicide victimizations, by victim-offender'):]
    got = [f'{100 * p[1] / p[0]:.1f}', f'{100 * n(c[2]) / n(c[1]):.1f}', q[9], q[12], re.search(r'Male\* +([\d.]+)', x).group(1), re.search(r'Female +([\d.]+)', x).group(1)]
    C = tsv(T + '/5_measures_a_critic_would_add.tsv'); ok('the five of a critic', got, [C[0]['men'], C[1]['men'], C[3]['men'], C[3]['women'], C[4]['men'], C[4]['women']])
    ok('degrees made again from the official files', degrees.table(F) == read(T + '/1_degrees_by_level_1970_2024.tsv'))
    for l, (m, w) in {1: (816989, 1148354), 2: (361374, 571706), 3: (86233, 119006)}.items():          # the printed count of 2022-23 against our sum
        a = degrees.ipeds(F, 2023)[l]; t = cells(f'{F}/nces_d24_{322 + l - 1}.20.html'); y = [int(c[1].replace(',', '')) for c in t if c and c[0] == '2022-23' and len(c) > 9 and c[1].replace(',', '').isdigit()]
        ok('printed 2022-23 ' + degrees.LEVELS[l], y[1:3], [m, w]); ok('our sum of 2022-23 within 0.3 points', abs(100 * a[0] / sum(a) - 100 * m / (m + w)) < .3)
    M = tsv(T + '/2_the_33_measures.tsv'); v = lambda n: [M[n - 1][k] for k in ('men_first', 'women_first', 'men_newest', 'women_newest')]
    for n, t, i, a, b in ((2, '221.85', 0, '1971', '2022'), (4, '221.85', 1, '1971', '2023'), (3, '222.85', 0, '1973', '2022'), (5, '222.85', 1, '1973', '2023')):
        c = cells(f'{F}/nces_d23_{t}.html'); y = [x.split(' ')[0] for x in next(r for r in c if r[:1] == ['Selected student characteristic'])[1:]]
        g = lambda s, k: (lambda w: w[0] if k == y[0] else w[y.index(k) - len(y)])([r for r in c if r[:1] == [s] and len(r) > 20][i][1::2])      # 2004 is printed twice, so the late years are counted from the end
        ok(M[n - 1]['measure'], [g('Male', a), g('Female', a), g('Male', b), g('Female', b)], v(n))
    c = cells(F + '/nces_d23_233.28.html'); g = lambda s: next(r for r in c if r[:1] == [s] and len(r) > 9)[3]; ok('suspended', [g('Male'), g('Female')], v(9)[2:])
    c = cells(F + '/nces_d23_219.70.html'); g = lambda y: next(r for r in c if r and re.fullmatch(y + r' [\d,]+', r[0])); ok('no diploma', [g('1970')[i] for i in (9, 17)] + [g('2022')[i] for i in (9, 17)], v(10))
    c = cells(F + '/nces_d25_302.10.html'); g = lambda y: next(r for r in c if r and r[0].split(' ')[0] == y and len(r) > 20); ok('in college by October', [g('1970')[19], g('1970')[13], g('2024')[19], g('2024')[13]], v(11)); ok('the boys in 2016', g('2016')[19], '67.5')
    c = cells(F + '/nces_d23_325.35.html'); k = lambda s: int(s.replace(',', '')); g = lambda y: next(r for r in c if r and r[0] == y); q = [g('1970-71'), g('2021-22')]; ok('computer science', [f'{100 * k(r[i]) / k(r[1]):.2f}' for r in q for i in (3, 4)], v(15))
    s = [r for r in sheet(F + '/census_hstpov7.xlsx') if r and r[0] in ('1970', '2025')]; s = {r[0]: [float(x) for x in r] for r in s}
    ok('poor', [s[y][i] for y in ('1970', '2025') for i in (4, 16)], [float(x) for x in v(25)]); ok('poor at 65', [s[y][i] for y in ('1970', '2025') for i in (13, 25)], [float(x) for x in v(31)])
    age, P = '', {}
    for r in sheet(F + '/p08ar.xlsx'):
        if len(r) == 1 and 'Years' in r[0]: age = r[0]
        elif len(r) == 7 and r[0][:4] in ('1970', '2025'): P[age, r[0][:4]] = [r[3], r[6]]
    ok('income 25 to 34', P['25 to 34 Years', '1970'] + P['25 to 34 Years', '2025'], v(19)); ok('income 65 and older', P['65 Years and Older', '1970'] + P['65 Years and Older', '2025'], v(32))
    ok('prison 2023', re.search(r'(?m)^2023 +360 +43 +318 +(\d+) +(\d+)', read(F + '/bjs_p23st.txt')).groups(), tuple(v(27)[2:])); ok('prison 1970', re.search(r'1970 +196,429 +96 +190,794 +(\d+) +5,635\s+(\d)', read(F + '/bjs_p2581.txt')).groups(), tuple(v(27)[:2]))
    x = read(F + '/bjs_hvus25.txt'); x = x[x.index('TABLE 1'):]; ok('murdered', [re.search(s, x).group(1) for s in (r'Male\* .*?([\d.]+)\s*\n', r'Female .*?([\d.]+) †\s*\n')], v(28)[2:])
    if os.path.exists(F + '/erp2026.txt'):                       # made with pdftotext -layout erp2026.pdf
        x = read(F + '/erp2026.txt'); g = lambda n, y: [z for z in re.search(r'(?m)^ *' + y + r'[^\d\n]+(.*)', x[x.rindex(n):]).group(1).split() if re.fullmatch(r'[\d.]+', z)]
        a, b = g('Table B–25.', '1980'), g('Table B–25.', '2025'); ok('labor force 25 to 54', [a[3], a[7], b[3], b[7]], v(16)); a, b = g('Table B–27.', '1980'), g('Table B–27.', '2025'); print('     B-27 rows:', a[:6], b[:4]); ok('unemployment 20 and older', [a[1], a[2], b[1], b[2]], v(17))
    j = json.load(open(F + '/dqs_suicide_all.json')); g = lambda s: next(r['estimate'] for r in j if r['group'] == 'Sex' and r['subgroup'] == s and r['time_period'] == '2024' and r['estimate_type'].endswith('age adjusted')); ok('suicide 2024', [g('Male'), g('Female')], v(30)[2:])
    for s, i in (('male', 0), ('female', 1)):
        j = {r['date']: r['value'] for r in json.load(open(f'{F}/wb_imr_{s}.json'))[1]}; ok('infant death ' + s, [float(j['1970']), float(j['2024'])], [float(v(1)[i]), float(v(1)[i + 2])])

if __name__ == '__main__':
    check()
    if '--papers' in sys.argv: papers(sys.argv[sys.argv.index('--papers') + 1])
    print(f'{done} checks, {bad} bad'); sys.exit(1 if bad else 0)
