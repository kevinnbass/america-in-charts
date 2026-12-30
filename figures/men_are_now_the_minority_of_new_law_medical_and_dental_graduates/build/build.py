#!/usr/bin/env python3
"""Men are now the minority of new law, medical and dental graduates: makes the tables and the card from the saved sources.
  python3 build/build.py            writes tables/*.tsv and CARD.png (needs Pillow)
  python3 build/build.py --check    makes the tables again, compares them, tests the main numbers a second way and looks for each number in README.md and ALT.txt
Reads only this folder."""
import csv, html, math, os, re, sys
from collections import defaultdict
sys.dont_write_bytecode = True
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S, T = os.path.join(ROOT, 'sources'), os.path.join(ROOT, 'tables')
read = lambda p: open(p, encoding='utf-8', errors='replace').read()
tsv = lambda n: list(csv.DictReader(open(f'{S}/{n}', encoding='utf-8'), delimiter='\t'))
sh = lambda part, whole: 100 * part / whole
FIELDS = ('law', 'medicine', 'dentistry')

def nces(name):
    """rows of a printed federal table: [label, number or None, ...]"""
    out = []
    for tr in re.findall(r'<tr.*?</tr>', read(f'{S}/{name}'), re.S):
        c = [re.sub(r'\s+', ' ', html.unescape(re.sub('<[^>]+>', ' ', x))).strip() for x in re.findall(r'<t[dh].*?</t[dh]>', tr, re.S)]
        c = [x for x in c if x]
        if c and re.match(r'(19|20)\d\d-\d+( \d)?$', c[0]):
            out.append([c[0]] + [float(x.replace(',', '')) if re.fullmatch(r'[\d,.]+', x) else None for x in c[1:]])
    return out

def ipeds():
    d = defaultdict(lambda: [0, 0, 0])
    for r in tsv('ipeds_degrees_by_school.tsv'):
        if r['state_code'] and 1 <= int(r['state_code']) <= 56:          # 50 states and D.C., as the printed table
            k = int(r['school_year_ending']), r['field']; d[k] = [a + int(r[b] or 0) for a, b in zip(d[k], ('total', 'men', 'women'))]
    return d

def degrees():
    """year the school year ended -> field -> (total, men, women); printed table to 2021, then the department's school files"""
    out = {}
    for r in nces('nces_digest_324_40.html'): out[int(r[0][:4]) + 1] = {'dentistry': r[2:5], 'medicine': r[6:9], 'law': r[10:13]}
    i = ipeds()
    for y in (2022, 2023, 2024): out[y] = {'dentistry': i[y, 'dentistry'], 'medicine': i[y, 'medicine_md'], 'law': i[y, 'law']}
    return out

def acs(t):
    a = read(f'{S}/acsdt1y2025-{t.lower()}.dat').split('\n'); us = next(x for x in a if x.startswith('0100000US'))
    d = dict(zip(a[0].split('|'), us.split('|')))
    return lambda n: (int(d[f'{t}_E{n:03d}']), int(d[f'{t}_M{n:03d}']))

JOBS = {'lawyers': (149,), 'doctors': (203, 204, 205, 206), 'dentists': (199,)}      # line numbers: sources/acs2025_job_names.tsv
def workers():
    m, f = acs('B24115'), acs('B24116'); out = {}
    for j, l in JOBS.items():
        a, b = sum(m(n)[0] for n in l), sum(f(n)[0] for n in l); p = b / (a + b)
        out[j] = a, b, 100 * p, 100 * math.sqrt((1 - p) ** 2 * sum(f(n)[1] ** 2 for n in l) + p ** 2 * sum(m(n)[1] ** 2 for n in l)) / (a + b)
    return out

def ages(who, lo, hi):
    m = w = n = 0
    for r in tsv('acs2024_six_professions_by_age.tsv'):
        if r['profession'] == who and lo <= int(r['age']) <= hi:
            k = int(r['people']); n += int(r['answers_in_the_survey'])
            if r['sex_1_man_2_woman'] == '1': m += k
            else: w += k
    return m, w, n

def dental():
    t = read(f'{S}/applicants_dental_table_1.txt'); n = lambda s: [int(x.replace(',', '')) for x in re.search(rf'^ *{s} +([\d,]+) +[\d.]+% +([\d,]+)', t, re.M).groups()]
    return n('Men'), n('Women')

LAW_APPLICANTS = {2013: (50, 49, 79, 75), 2019: (44, 54, 72, 69), 2024: (40, 57, 72, 68)}  # printed on the chart: men's and women's share of applicants, men's and women's admission rate

def tables():
    t = {}; g = degrees(); i = ipeds()
    t['1_degrees_by_sex_1950_2024.tsv'] = [['school_year_ending'] + [f'{f}_{k}' for f in FIELDS for k in ('degrees', 'men', 'women', 'percent_women')]] + [
        [y] + [z for f in FIELDS for z in ([*map(int, g[y][f]), f'{sh(g[y][f][2], g[y][f][0]):.2f}'] if g[y][f][0] else [''] * 4)] for y in sorted(g)]
    rows = []
    for y in (2021, 2022, 2023, 2024):
        md, do = (g[y]['medicine'] if y == 2021 else i[y, 'medicine_md']), i[y, 'medicine_do']; s = [int(a + b) for a, b in zip(md, do)]
        rows += [[y, n, *map(int, v), f'{sh(v[2], v[0]):.2f}'] for n, v in (('M.D.', md), ('D.O.', do), ('both', s))]
    t['2_medicine_with_osteopathic_degrees_2021_2024.tsv'] = [['school_year_ending', 'degree', 'degrees', 'men', 'women', 'percent_women']] + rows
    (ma, me), (wa, we) = dental()
    t['3_applicants_by_sex.tsv'] = [['school', 'year', 'men_percent_of_applicants', 'women_percent_of_applicants', 'men_who_got_in_percent', 'women_who_got_in_percent', 'what_got_in_means']] + [
        ['law', y, *v, 'admitted'] for y, v in LAW_APPLICANTS.items()] + [['dental', 'fall 2022', '42.0', '57.9', f'{sh(me, ma):.2f}', f'{sh(we, wa):.2f}', 'enrolled'],
        ['medical', '2024-25', '', '56.8', '', '', 'women were 55.1 percent of those who started']]
    t['4_people_at_work_2025.tsv'] = [['job', 'men', 'women', 'percent_women', 'margin_90_percent_points']] + [[j, a, b, f'{p:.1f}', f'{e:.1f}'] for j, (a, b, p, e) in workers().items()]
    t['5_by_age_2024.tsv'] = [['job', 'age', 'men', 'women', 'percent_women', 'answers_in_the_survey']] + [
        [n, f'{lo} to {hi}' if hi < 99 else f'{lo} and older', m, w, f'{sh(w, m + w):.1f}', k] for n, p in (('lawyers and judges', 'lawyers and judges'), ('doctors', 'physicians'), ('dentists', 'dentists'))
        for lo, hi in ((16, 34), (65, 99)) for m, w, k in [ages(p, lo, hi)]]
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in t.items()}

# ------------------------------------------------------------------ the look: one table of colours and type
PAPER, INK, INK2, MUTE, LINE, ACC, BLUE, TEAL = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#275a82', '#31736b'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    from PIL import ImageFont
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size)
    f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f

def card():
    from PIL import Image, ImageDraw
    H = 3600; im = Image.new('RGB', (W, H), PAPER); d = ImageDraw.Draw(im); g = degrees(); P = lambda y, f: sh(g[y][f][2], g[y][f][0])
    def t(x, y, s, size, col=INK, wt=400, a='la', k='i'):
        f = font(k, size, wt); b = d.textbbox((x, y), s, font=f, anchor=a); assert b[0] >= L - 6 and b[2] <= R + 2 and b[3] <= H - 60, ('past the margin', s, b); d.text((x, y), s, font=f, fill=col, anchor=a); return b
    x = L                                                            # the kicker, letter by letter
    for ch in 'NEW GRADUATES IN THE UNITED STATES, 1950 TO 2024': d.text((x, 105), ch, font=font('i', 72, 600), fill=MUTE); x += d.textlength(ch, font=font('i', 72, 600)) + 8
    d.rectangle([L, 218, R, 221], fill=LINE)
    title = ['Men are now the minority of new', 'law, medical and dental graduates']; z = 220
    while max(d.textlength(s, font=font('n', z, 650)) for s in title) > R - L: z -= 2
    for k, s in enumerate(title): t(L, 280 + k * int(z * 1.07), s, z, wt=650, k='n')
    y = 280 + 2 * int(z * 1.07) + 45; t(L, y, "Women's share of each year's degrees", 90, INK2)
    X0, X1, Y1, Y0 = 350, 2165, y + 335, 2885; X = lambda q: X0 + (q - 1950) * (X1 - X0) / 74; Y = lambda p: Y0 - p * (Y0 - Y1) / 58
    for p in (0, 25): d.rectangle([X0, Y(p) - 2, X1, Y(p) + 1], fill=LINE); t(X0 - 30, Y(p), f'{p}%', 78, MUTE, a='rm')
    q = X0
    while q < X1: d.rectangle([q, Y(50) - 3, min(q + 34, X1), Y(50) + 3], fill=INK2); q += 58
    t(X0 - 30, Y(50), '50%', 82, wt=700, a='rm')
    t(X0 + 15, Y(50) - 32, 'Women the majority', 80, INK2, 600, 'ls'); t(X0 + 15, Y(50) + 30, 'Men the majority', 80, INK2, 600)
    for q in (1950, 1970, 1990, 2010, 2024): b = q in (1970, 2024); t(X(q), Y0 + 46, str(q), 80, INK if b else MUTE, 700 if b else 400, 'ma')
    d.rectangle([X(1970) - 2, Y(42.5), X(1970) + 1, Y0], fill=MUTE)
    F = {'law': ('Law', ACC), 'dentistry': ('Dentistry', TEAL), 'medicine': ('Medicine', BLUE)}
    for f, (n, col) in F.items():
        p = [(X(q), Y(P(q, f))) for q in sorted(g) if g[q][f][0]]; d.line(p, fill=col, width=18, joint='curve')
        for x, v in p: d.ellipse([x - 8, v - 8, x + 8, v + 8], fill=col)
    lab = {'law': -118, 'dentistry': 0, 'medicine': 118}; mid = Y(55.9) - 20
    for f, (n, col) in F.items():
        e = X1, Y(P(2024, f)); ly = mid + lab[f]; assert ly + 48 < Y(50) - 10, 'a label at the 50 percent line'
        d.line([e, (X1 + 62, ly), (X1 + 82, ly)], fill=col, width=7, joint='curve'); t(X1 + 100, ly, f'{P(2024, f):.0f}% {n}', 88, col, 700, 'lm')
        for v in (e, (X(1970), Y(P(1970, f)))): d.ellipse([v[0] - 25, v[1] - 25, v[0] + 25, v[1] + 25], fill=col)
    t(X1 + 100, mid - 236, '2024', 92, wt=700, a='lm')
    t(X(1970) - 38, Y(42.5), '1970', 92, wt=700, a='ra')
    for k, f in enumerate(('medicine', 'law', 'dentistry')): t(X(1970) - 38, Y(42.5) + 122 + k * 116, f'{P(1970, f):.0f}% {F[f][0]}', 88, F[f][1], 700, 'ra')
    d.rectangle([L, 3050, R, 3053], fill=LINE)
    t(L, 3092, 'All three crossed the line between 2019 and 2021.', 84, wt=600)
    t(L, 3205, 'Degrees: J.D., M.D., D.D.S. and D.M.D. 2024 is the school year 2023-24.', 72, MUTE)
    b = t(L, 3300, 'Source: U.S. Department of Education, table 324.40 and IPEDS files.', 72, MUTE)
    im = im.crop((0, 0, W, int(b[3]) + 95)) if b[3] + 95 < H else im
    assert im.size[1] <= 1.25 * W; im.save(os.path.join(ROOT, 'CARD.png'), optimize=True); print('CARD.png', im.size, 'title size', z)

def check():
    bad = 0
    def ok(what, a, b=True):
        nonlocal bad; good = a == b; bad += not good; print('OK  ' if good else 'BAD ', what, '' if a is True else a, '' if good else f'wanted {b}')
    for n, x in tables().items(): ok('table made again, same text: ' + n, os.path.exists(f'{T}/{n}') and read(f'{T}/{n}') == x)
    g, i = degrees(), ipeds()
    for f, k in (('law', 'law'), ('medicine', 'medicine_md'), ('dentistry', 'dentistry')): ok(f'2021 {f}: printed table and school files within 0.2 points', abs(sh(g[2021][f][2], g[2021][f][0]) - sh(i[2021, k][2], i[2021, k][0])) < .2)
    ok('men and women add up in every year', all(v[1] + v[2] == v[0] for y in g.values() for v in y.values() if v[0]))
    ok('years with more women than men', {f: [y for y in sorted(g) if g[y][f][0] and g[y][f][2] > g[y][f][1]] for f in FIELDS}, {'law': [*range(2019, 2025)], 'medicine': [*range(2021, 2025)], 'dentistry': [*range(2019, 2025)]})
    p = lambda y, f: round(sh(g[y][f][2], g[y][f][0]))
    ok('women 1970, law, medicine, dentistry', [p(1970, f) for f in FIELDS], [5, 8, 1]); ok('women 2024', [p(2024, f) for f in FIELDS], [56, 54, 55]); ok('law 1972', p(1972, 'law'), 7)
    dm = [int(g[y]['dentistry'][1]) for y in (1970, 1976, 1994, 2024)]; ok('men in dentistry 1970, 1976, 1994, 2024', dm, [3684, 5187, 2330, 3055])
    ok('1994 is the low since 1970', min((v['dentistry'][1], y) for y, v in g.items() if y >= 1970)[1], 1994)
    (ma, me), (wa, we) = dental(); ok('dental schools, men and women who enrolled, percent of applicants', [round(sh(me, ma)), round(sh(we, wa))], [58, 55])
    law = read(f'{S}/applicants_law_school_chart.txt')
    ok('law chart: every number stands on the page', all(f'{v}%' in law for y in LAW_APPLICANTS.values() for v in y)); ok('law chart: its sentence', 'the admission rate among men has remained higher than that for women' in ' '.join(law.split()))
    ok('medicine sentence', '56.8% of applicants, 55.1% of matriculants' in read(f'{S}/applicants_medicine_sentence.txt'))
    ok('law of 1972', 'professional education, and graduate higher education' in ' '.join(read(f'{S}/title_ix_statute_page.txt').split())); ok('law of 1971', 'on the basis of sex in the admission of individuals' in ' '.join(read(f'{S}/sex_in_admissions_1971_page_461.txt').split()))
    w = workers(); ok('men at work 2025, lawyers, doctors, dentists', [round(100 - w[j][2]) for j in JOBS], [58, 59, 61])
    o, y = ages('lawyers and judges', 65, 99), ages('lawyers and judges', 16, 34); ok('lawyers and judges: men 65 and older, women under 35', [round(sh(o[0], o[0] + o[1])), round(sh(y[1], y[0] + y[1]))], [75, 54])
    b = {int(r[0][:4]) + 1: r for r in nces('nces_digest_318_10.html') if len(r) > 8}; ok("bachelor's degrees, women 1970 and 2024", [b[1970][8], round(sh(i[2024, 'all_bachelors'][2], i[2024, 'all_bachelors'][0]), 1)], [43.1, 58.3])
    both = lambda q: round(sh(g[q]['medicine'][2] + i[q, 'medicine_do'][2], g[q]['medicine'][0] + i[q, 'medicine_do'][0]), 1); ok('medicine with D.O. degrees 2021, 2022, 2024', [both(2021), both(2022), both(2024)], [49.4, 50.5, 53.1])
    R_, A = read(f'{ROOT}/README.md'), read(f'{ROOT}/ALT.txt')
    for f, n in zip(FIELDS, ('Law', 'Medicine', 'Dentistry')):
        row = next((l for l in R_.split('\n') if l.startswith('| ' + n)), ''); want = [f'{int(g[q][f][k]):,}' for q in (1970, 2024) for k in (1, 2)] + [f'{p(q, f)}%' for q in (1970, 2024)]
        ok(f'README row {n}', [x for x in want if x not in row], []); ok(f'ALT {n}', all(f'{p(q, f)}%' in A for q in (1970, 2024)))
    print('CHECK OK' if not bad else f'{bad} BAD'); return bad

if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(1 if check() else 0)
    os.makedirs(T, exist_ok=True)
    for n, x in tables().items(): open(f'{T}/{n}', 'w', encoding='utf-8').write(x)
    card()
