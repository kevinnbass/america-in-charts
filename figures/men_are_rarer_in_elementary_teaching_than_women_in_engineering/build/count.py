#!/usr/bin/env python3
"""Men in elementary teaching, women in engineering: the tables, counted from the saved federal papers.
  python3 build/count.py --papers FOLDER          reads the papers (names in sources.tsv) and writes tables/*.tsv
  python3 build/count.py --papers FOLDER --check  counts again, compares with tables/, and tests the main numbers a second way
  python3 build/count.py --check                  without the papers: tests README.md and ALT.txt against tables/
"""
import csv, html, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); T = os.path.join(ROOT, 'tables')
read = lambda p: open(p, encoding='utf-8', errors='replace').read()
num = lambda s: float(s.replace(',', ''))
def rows(p):
    for tr in re.findall(r'<tr.*?</tr>', read(p), re.S):
        c = [re.sub(r'\s+', ' ', html.unescape(re.sub('<[^>]+>', ' ', x))).strip() for x in re.findall(r'<t[dh].*?</t[dh]>', tr, re.S)]
        c = [x for x in c if x and not x.startswith('(')]                       # standard errors stand in brackets
        if c: yield c
def text_row(t, label, start, n):
    """the first line that begins with label after the words start; its last n numbers"""
    part = t[t.index(start):]; line = re.search(rf'^ *{label} .*$', part, re.M).group(0); return [num(x) for x in re.findall(r'[\d,]+\.?\d*', line)][-n:]
def teachers(F):
    out = []
    t = read(F + '/ED052512.txt'); part = t[t.index('Number of men classroom'):]
    for m in re.finditer(r'^ +(19\d\d)-\d\d\*? +([\d,]+) +([\d,]+) +([\d,]+) +([\d.]+)%? +([\d.]+)%? +([\d.]+)%? *$', part, re.M):
        out.append([int(m[1]) + 1, num(m[5]), num(m[6]), num(m[7]), 'Office of Education and NEA'])
    t = read(F + '/93025.txt'); s = 'Table 2.3-Number of teachers'
    s = s if t.count(s) == 1 else next(m.group(0) for m in reversed(list(re.finditer(r'Table 2\.3-[^\n]*', t))))
    i = t.rindex(s); part = t[i:]; pub = part[part.index('PUBLIC'):]
    g = lambda k: float(re.search(rf'^ *{k} .*?([\d.]+) +[\d.]+ *$', pub, re.M)[1]); out.append([1988, g('Elementary'), g('Secondary'), g('PUBLIC'), 'Schools and Staffing Survey'])
    t = read(F + '/ED410225.txt'); part = t[t.rindex('Table A2.6-Number of teachers'):]
    h = lambda k: [float(x) for x in re.search(rf'^ *{k} +[\d,]+ +([\d. ]+)$', part, re.M)[1].split()][-4]; out.append([1994, h('Elementary'), h('Secondary'), h('Total'), 'Schools and Staffing Survey'])
    for f, years in (('d21_209.22.html', (2000, 2016, 2018)), ('d22_209.22.html', (2000, 2018, 2021))):
        r = next(r for r in rows(F + '/' + f) if r[0] == 'Male'); v = [num(x) for x in r[1:]]; k = len(years)      # counts then percents, each: all, elementary, secondary
        for j, y in enumerate(years):
            if y not in [o[0] for o in out]: out.append([y, v[4 * k + j], v[5 * k + j], v[3 * k + j], 'Schools and Staffing Survey' if y == 2000 else 'National Teacher and Principal Survey'])
    return sorted(out)
def engineering(F):
    out = []
    for r in rows(F + '/d22_325.45.html'):
        if re.fullmatch(r'(19|20)\d\d-\d+', r[0]): n = [num(x) for x in r[1:] if re.fullmatch(r'[\d,]+', x)]; out.append([int(r[0][:4]) + 1, *map(int, n[:3])])
    return out
def jobs(F):
    out = []
    for y in (2021, 2023, 2025):
        d = {}
        for t in ('B24115', 'B24116'):
            a = read(f'{F}/acsdt1y{y}-{t.lower()}.dat').split('\n'); d[t] = dict(zip(a[0].split('|'), next(x for x in a if x.startswith('0100000US')).split('|')))
        for n, l in (('preschool and kindergarten teachers', [156]), ('elementary and middle school teachers', [157]), ('secondary school teachers', [158]), ('engineers', range(85, 101))):
            m, w = (sum(int(d[t][f'{t}_E{i:03d}']) for i in l) for t in ('B24115', 'B24116')); out.append([y, n, m, w, f'{100 * m / (m + w):.1f}', f'{100 * w / (m + w):.1f}'])
    return out
def since1870(F):
    t = read(F + '/93442.txt'); i = t.index('Table 14.—Average daily attendance', t.index('Student Assessment')); out = []
    for m in re.finditer(r'^ *(\d{4}|1903)–(\d\d|1900) [^\n]*$', t[i:i + 60000], re.M):
        l = re.sub(r'(?<=\s)[1-5] (?=[\d,]+)', '', m.group(0)); v = [x.replace(',', '') for x in re.findall(r'\d[\d,.]*', l.split('.', 1)[1] if ' .' in l else l)]
        k = [int(x) for x in v if x.isdigit()]
        for a, b, c in zip(k, k[1:], k[2:]):
            if abs(a - b - c) <= 2 and b > 70 and a > 200 and a < 2500: out.append([int(m[1]) + 1, a, b, c, f'{100 * b / a:.1f}']); break
    return [r for j, r in enumerate(out) if j == 0 or r[0] > out[j - 1][0]]
def tables(F):
    t = {'1_men_among_public_school_teachers_by_level_1961_2021.tsv': [['school_year_ending', 'percent_men_elementary', 'percent_men_secondary', 'percent_men_all', 'survey']] + teachers(F),
         '2_women_among_engineering_bachelors_degrees_1950_2021.tsv': [['school_year_ending', 'degrees', 'men', 'women', 'percent_women']] + [[*r, f'{100 * r[3] / r[1]:.2f}'] for r in engineering(F)],
         '3_people_at_work_2021_2025.tsv': [['year', 'job', 'men', 'women', 'percent_men', 'percent_women']] + jobs(F),
         '4_men_among_all_public_school_teachers_1870_1991.tsv': [['school_year_ending', 'teachers_thousands', 'men_thousands', 'women_thousands', 'percent_men']] + since1870(F),
         '5_degrees_counted_again_2021_2024.tsv': [l.split('\t') for l in read(F + '/ipeds_bachelors_2021_2024.tsv').strip().split('\n')]}
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in t.items()}
def check(F):
    bad = 0
    def ok(what, a, b=True):
        nonlocal bad; good = a == b; bad += not good; print('OK  ' if good else 'BAD ', what, '' if a is True else a, '' if good else f'wanted {b}')
    tab = lambda n: list(csv.DictReader(open(os.path.join(T, next(x for x in os.listdir(T) if x.startswith(n)))), delimiter='\t'))
    e = {int(r['school_year_ending']): r for r in tab('1_')}; g = {int(r['school_year_ending']): r for r in tab('2_')}; w = {(r['year'], r['job']): r for r in tab('3_')}; d = {(r['school_year_ending'], r['field']): r for r in tab('5_')}
    pe = lambda y: float(e[y]['percent_men_elementary']); pg = lambda y: float(g[y]['percent_women'])
    ok('men, elementary 1961 1971 1988 1994 2000 2016 2018 2021', [pe(y) for y in (1961, 1971, 1988, 1994, 2000, 2016, 2018, 2021)], [14.2, 15.6, 12.4, 11.7, 11.5, 10.7, 11.3, 10.7])
    ok('men, secondary 1971 1988 2021', [float(e[y]['percent_men_secondary']) for y in (1971, 1988, 2021)], [53.7, 47.0, 35.7])
    ok('women, engineering 1960 1971 1980 1988 2021', [round(pg(y), 1) for y in (1960, 1971, 1980, 1988, 2021)], [0.4, 0.8, 9.4, 14.0, 23.0])
    ok('men and women add up in every year of table 2', all(int(r['men']) + int(r['women']) == int(r['degrees']) for r in g.values()))
    ok('second count of the 2021 degrees, from the school files, within 0.1 points', abs(float(d['2021', 'engineering and technologies']['percent_women']) - pg(2021)) < .1)
    ok('women, working engineers 2025 above men, elementary 2021', float(w['2025', 'engineers']['percent_women']) > pe(2021))
    ok('no year with both numbers after 1988 where men are ahead', [y for y in e if y >= 1988 and pe(y) >= pg(y)], [])
    if F:
        for n, x in tables(F).items(): ok('counted again, same text: ' + n, os.path.exists(f'{T}/{n}') and read(f'{T}/{n}') == x)
        r = next(r for r in rows(F + '/d22_209.22.html') if r[0] == 'Male'); a = next(r for r in rows(F + '/d22_209.22.html') if r[0] == 'Total' and len(r) > 15); ok('2021 from the printed counts', round(100 * num(r[6]) / num(a[6]), 1), 10.7)
        t = ' '.join(read(F + '/ED052512.txt').split()); ok('1971 from the printed counts', round(100 * 175548 / 1124816, 1) == 15.6 and '1,124,816' in t and '175,548' in t)
        r = next(r for r in rows(F + '/d23_318.30.html') if r[0] == 'Elementary education and teaching'); ok('elementary education degrees 2022, men percent', round(100 * num(r[2]) / num(r[1])), 7)
        h = read(F + '/hinrichs.txt'); part = h[h.index('Table 6: Determinants of Positive Responses by Level'):]; ok('experiment, table 6, elementary schools: men, women', [re.search(rf'^ *{k} +([\d.]+)', part, re.M)[1] for k in ('Male', 'Female')], ['0.0504', '0.0438'])
        ok('experiment: 6,000 resumes', '6,000 fictitious resumes' in ' '.join(h.split()))
        s = ' '.join(read(F + '/stat94_3007.txt').split()); ok('law of Dec. 12, 1980', 'WOMEN IN SCIENCE' in s and 'increase the participation of women in courses of study' in s and 'DEC. 12, 1980' in s)
        b = ' '.join(read(F + '/s5029_text.html').split()); ok('bill of July 16, 2026', 'underrepresented in the teaching profession, including men' in b and 'July 16, 2026' in b)
        ok('the bill: latest action is the committee', 'Read twice and referred to the Committee on Health, Education, Labor, and Pensions.' in read(F + '/s5029.xml'))
    R, A = read(ROOT + '/README.md'), read(ROOT + '/ALT.txt')
    for x in ('15.6%', '10.7%', '9.4%', '23.0%', '53.7%', '35.7%', '2.6%', '15.5%'): ok('README has ' + x, x in R)
    for x in ('11 percent', '23 percent', '1980'): ok('ALT has ' + x, x in A)
    print('CHECK OK' if not bad else f'{bad} BAD'); return bad
if __name__ == '__main__':
    F = sys.argv[sys.argv.index('--papers') + 1] if '--papers' in sys.argv else None
    if '--check' in sys.argv: sys.exit(1 if check(F) else 0)
    if not F: sys.exit(__doc__)
    os.makedirs(T, exist_ok=True)
    for n, x in tables(F).items(): open(f'{T}/{n}', 'w', encoding='utf-8').write(x); print(n, x.count('\n') - 1, 'rows')
