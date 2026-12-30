#!/usr/bin/env python3
"""Men are now rarer in college than women were in 1972: the numbers.
  python3 build/count.py --check            tests the tables of this folder a second way and looks for the numbers in README.md and ALT.txt
  python3 build/count.py --papers FOLDER    makes every table again from the saved official files (addresses: sources.tsv) and compares
  python3 build/count.py --papers FOLDER --write    writes the tables"""
import csv, html, io, os, re, sys, zipfile
from collections import Counter
sys.dont_write_bytecode = True
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); T = os.path.join(ROOT, 'tables')
read = lambda p: open(p, encoding='utf-8', errors='replace').read()
pc = lambda a, b: 100 * a / (a + b)
OUT = {'PR', 'GU', 'VI', 'AS', 'MP', 'FM', 'MH', 'PW'}          # the printed tables count 50 states and D.C.

def rows(p):
    for tr in re.findall(r'<tr.*?</tr>', read(p), re.S):
        c = [' '.join(html.unescape(re.sub('<[^>]+>', ' ', x)).split()) for x in re.findall(r'<t[dh].*?</t[dh]>', tr, re.S)]
        c = [x for x in c if x]
        if c: yield c
num = lambda s: float(s.replace(',', ''))
def raw(F, n):
    z = zipfile.ZipFile(f'{F}/{n}.zip'); m = sorted(z.namelist(), key=lambda q: 'rv' in q.lower())[-1]
    for r in csv.DictReader(io.StringIO(z.read(m).decode('utf-8-sig', 'replace'))): yield {k.strip(): (v or '').strip() for k, v in r.items()}

def make(F):
    t = {}
    s = [['fall', 'students', 'men', 'women', 'percent_men', 'percent_women', 'source']]
    for c in rows(f'{F}/nces_d24_303.10.html'):
        if re.match(r'(19|20)\d\d( 1)?$', c[0]) and len(c) > 9:
            k = next(i for i in range(2, len(c)) if num_ok(c[i]) and num_ok(c[i + 1]) and num(c[i]) + num(c[i + 1]) == num(c[1]) and i >= 5 - (len(c) == 11))
            m, w = int(num(c[k])), int(num(c[k + 1])); s.append([c[0][:4], m + w, m, w, f'{pc(m, w):.2f}', f'{pc(w, m):.2f}', 'table 303.10'])
    d = {}
    for c in rows(f'{F}/nces_d25_306.10.html'):
        if c[0] in ('Female', 'Male', 'All students, total') and c[0] not in d: d[c[0]] = round(1000 * num(c[11]))
    m, w = d['Male'], d['Female']; assert m + w == d['All students, total']
    s.append(['2024', m + w, m, w, f'{pc(m, w):.2f}', f'{pc(w, m):.2f}', 'table 306.10, printed in thousands']); t['1_students_by_sex_1947_2024.tsv'] = s

    s = [['year_finished_high_school', 'girls_in_college_by_october_percent', 'girls_standard_error', 'boys_in_college_by_october_percent', 'boys_standard_error']]
    for c in rows(f'{F}/nces_d25_302.10.html'):
        if re.fullmatch(r'(19|20)\d\d', c[0]) and len(c) == 25: s.append([c[0], c[13], c[14].strip('()'), c[19], c[20].strip('()')])
    t['2_in_college_the_fall_after_high_school_1960_2024.tsv'] = s

    hd = {r['UNITID']: r for r in raw(F, 'HD2023')}; g = Counter(); n = Counter(); C = ('APPLCNM', 'APPLCNW', 'ADMSSNM', 'ADMSSNW', 'ENRLM', 'ENRLW'); more = Counter()
    for r in raw(F, 'ADM2023'):
        h = hd[r['UNITID']]
        if h['STABBR'] in OUT or h['DEGGRANT'] != '1': continue
        v = [int(r[c] or 0) for c in C]; k = {'1': 'public, 4 years', '2': 'private nonprofit, 4 years', '3': 'for-profit, 4 years'}.get(h['SECTOR'], 'all other')
        for q in ('all',) + (k,):
            n[q] += 1
            for c, x in zip(C, v): g[q, c] += x
        if min(v[0], v[1]) > 50: more['men' if v[2] * v[1] > v[3] * v[0] else 'women' if v[2] * v[1] < v[3] * v[0] else 'same'] += 1
    s = [['colleges_with_entry_requirements', 'how_many', 'applications_men', 'applications_women', 'accepted_men', 'accepted_women', 'new_students_men', 'new_students_women', 'men_percent_of_applications', 'men_percent_of_new_students', 'accepted_of_men_percent', 'accepted_of_women_percent']]
    for q in ('all', 'public, 4 years', 'private nonprofit, 4 years', 'for-profit, 4 years', 'all other'):
        a = [g[q, c] for c in C]; s.append([q, n[q], *a, f'{pc(a[0], a[1]):.1f}', f'{pc(a[4], a[5]):.1f}', f'{100 * a[2] / a[0]:.1f}', f'{100 * a[3] / a[1]:.1f}'])
    t['3_applications_by_sex_fall_2023.tsv'] = s
    t['3b_colleges_that_accept_more_of_the_men_or_the_women_fall_2023.tsv'] = [['accepts_a_larger_share_of', 'colleges']] + [[k, more[k]] for k in ('men', 'women', 'same')]

    s = [['school_year', 'public_graduates_boys', 'public_graduates_girls', 'percent_boys']]
    for c in rows(f'{F}/nces_d24_219.10.html'):
        y = re.match(r'(19|20)\d\d-\d\d(00)?', c[0])
        if not y or len(c) < 9: continue
        x = [num(z) for z in c[4:9] if num_ok(z) and num(z) > 100]           # public total, boys, girls (footnote numbers fall out)
        if len(x) >= 3 and abs(x[1] + x[2] - x[0]) < 5000 and x[1] > 200000: s.append([y[0], int(x[1]), int(x[2]), f'{pc(x[1], x[2]):.1f}'])
    t['4_public_high_school_graduates.tsv'] = s

    e = Counter()
    for r in raw(F, 'EF2023A'):
        h = hd[r['UNITID']]
        if r['EFALEVEL'] != '1' or h['STABBR'] in OUT or h['DEGGRANT'] != '1': continue
        m, w, fm, fw = (int(r[c] or 0) for c in ('EFTOTLM', 'EFTOTLW', 'EFNRALM', 'EFNRALW'))
        K = ['every college that gives degrees']
        if h['PSEFLAG'] == '1' and h['OPEFLAG'] in ('1', '2'): K.append('only colleges with federal student aid, as the printed table')
        if h['CONTROL'] != '3': K.append('without for-profit colleges')
        K.append('4-year colleges' if h['ICLEVEL'] == '1' else '2-year colleges')
        for k in K: e[k, 'm'] += m; e[k, 'w'] += w
        e['without foreign students', 'm'] += m - fm; e['without foreign students', 'w'] += w - fw
    t['5_other_ways_to_count_fall_2023.tsv'] = [['which_students', 'men', 'women', 'percent_men']] + [[k, e[k, 'm'], e[k, 'w'], f'{pc(e[k, "m"], e[k, "w"]):.2f}'] for k in (
        'every college that gives degrees', 'only colleges with federal student aid, as the printed table', 'without for-profit colleges', 'without foreign students', '4-year colleges', '2-year colleges')]

    b = {}
    for f in ('nces_d12_310.html', 'nces_d23_318.10.html'):
        for c in rows(f'{F}/{f}'):
            if re.match(r'(19|20)\d\d-\d\d(00)?$', c[0]) and len(c) == 17: b[int(c[0][:4]) + 1] = (int(num(c[6])), int(num(c[7])), 'table 310 of 2012' if 'd12' in f else 'table 318.10')
    x = [0, 0]
    for r in raw(F, 'C2024_A'):
        if r['MAJORNUM'] == '1' and r['AWLEVEL'] in ('5', '05') and r['CIPCODE'] == '99' and r['UNITID'] in ST(F): x[0] += int(r['CTOTALM'] or 0); x[1] += int(r['CTOTALW'] or 0)
    b[2024] = (*x, 'IPEDS file C2024_A, our sum'); b.pop(2023, None)     # 2023 stands in the table as a forecast
    t['6_bachelors_degrees_by_sex_1970_2024.tsv'] = [['school_year_ending', 'men', 'women', 'percent_men', 'percent_women', 'source']] + [[y, m, w, f'{pc(m, w):.2f}', f'{pc(w, m):.2f}', q] for y, (m, w, q) in sorted(b.items()) if y <= 2024]
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in t.items()}
def num_ok(s): return bool(re.fullmatch(r'\d[\d,]*(\.\d+)?', s))
_st = {}
def ST(F):
    if not _st: _st.update({r['UNITID']: 1 for r in raw(F, 'HD2024') if r['STABBR'] not in OUT})
    return _st

def tab(n): return list(csv.DictReader(open(f'{T}/{n}', encoding='utf-8'), delimiter='\t'))
bad = 0
def ok(what, a, b=True):
    global bad; g = a == b; bad += not g; print('OK  ' if g else 'BAD ', what, '' if a is True else a, '' if g else f'wanted {b}')

def check():
    s = {int(r['fall']): (int(r['men']), int(r['women'])) for r in tab('1_students_by_sex_1947_2024.tsv')}
    P = lambda y: round(pc(*s[y]), 1)
    ok('years in the table: 1947 to 2024 without 1958, 1960, 1962', sorted(s), [y for y in range(1947, 2025) if y not in (1958, 1960, 1962)])
    ok('women 1972, men 2024', [round(100 - pc(*s[1972]), 1), P(2024)], [43.1, 42.3]); ok('men 1947, 1972, 2020', [P(1947), P(1972), P(2020)], [71.0, 56.9, 41.4])
    ok('first year with more women than men', min(y for y in s if s[y][1] > s[y][0]), 1979); ok('women the majority in every year since', all(s[y][1] > s[y][0] for y in s if y >= 1979)); ok('men lowest', min(s, key=lambda y: pc(*s[y])), 2020)
    ok('years in which men had a smaller share than women in 1972', [y for y in sorted(s) if pc(*s[y]) < 100 - pc(*s[1972])], [*range(2003, 2012), *range(2018, 2025)]); ok('men 2003', P(2003), 42.9)
    ok('million men and women, 1972 and 2024', [round(x / 1e6, 1) for x in s[1972] + s[2024]], [5.2, 4.0, 8.3, 11.3])
    ok('men for every 100 women, 1972 and 2024', [round(100 * s[y][0] / s[y][1]) for y in (1972, 2024)], [132, 73])
    h = {int(r['year_finished_high_school']): r for r in tab('2_in_college_the_fall_after_high_school_1960_2024.tsv')}; G, B = 'girls_in_college_by_october_percent', 'boys_in_college_by_october_percent'
    ok('in college the fall after high school, 1972 and 2024, girls and boys', [h[y][k] for y in (1972, 2024) for k in (G, B)], ['46.0', '52.7', '69.5', '55.4']); ok('boys highest', max(h, key=lambda y: float(h[y][B])), 2016)
    a = tab('3_applications_by_sex_fall_2023.tsv')[0]; v = [int(a[k]) for k in ('applications_men', 'applications_women', 'accepted_men', 'accepted_women', 'new_students_men', 'new_students_women')]
    ok('men in percent of applications and of new students', [round(pc(v[0], v[1])), round(pc(v[4], v[5]))], [43, 44]); ok('accepted, men and women', [round(100 * v[2] / v[0]), round(100 * v[3] / v[1])], [56, 61])
    g = tab('4_public_high_school_graduates.tsv')[-1]; ok('public high school graduates, last year, boys', [g['school_year'], g['percent_boys']], ['2022-23', '50.0'])
    o = {r['which_students']: float(r['percent_men']) for r in tab('5_other_ways_to_count_fall_2023.tsv')}; ok('men below 43.1 percent in every way of counting', max(o.values()) < 100 * s[1972][1] / sum(s[1972]), True); ok('school files and printed table for 2023 within 0.1', abs(o['only colleges with federal student aid, as the printed table'] - pc(*s[2023])) < .1)
    b = {int(r['school_year_ending']): r for r in tab('6_bachelors_degrees_by_sex_1970_2024.tsv')}; ok("bachelor's degrees: women 1972, men 2024", [round(float(b[1972]['percent_women']), 1), round(float(b[2024]['percent_men']), 1)], [43.6, 41.7])
    R, A = read(f'{ROOT}/README.md'), read(f'{ROOT}/ALT.txt')
    want = [f'{s[y][i]:,}' for y in (1947, 1972, 1979, 2020, 2024) for i in (0, 1)] + ['43.1%', '42.3%', '41.4%', '69.5%', '55.4%', '46.0%', '52.7%', '43.6%', '41.7%'] + [f'{x:,}' for x in v]
    ok('README has every number', [x for x in want if x not in R], []); ok('ALT has the numbers', [x for x in ('71%', '29%', '43%', '42%', '58%', '1979') if x not in A], [])

if __name__ == '__main__':
    if '--papers' in sys.argv:
        t = make(sys.argv[sys.argv.index('--papers') + 1])
        for n, x in t.items():
            if '--write' in sys.argv: os.makedirs(T, exist_ok=True); open(f'{T}/{n}', 'w', encoding='utf-8').write(x); print('written', n, x.count('\n') - 1, 'rows')
            else: ok('table made again, same text: ' + n, os.path.exists(f'{T}/{n}') and read(f'{T}/{n}') == x)
    elif '--check' in sys.argv: check()
    else: sys.exit(__doc__)
    print('CHECK OK' if not bad else f'{bad} BAD'); sys.exit(bool(bad))
