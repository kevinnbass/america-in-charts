#!/usr/bin/env python3
"""More men aged 25 to 29 live with their parents than with a wife: makes the tables from the saved sources.
  python3 build/count.py                    writes tables/*.tsv
  python3 build/count.py --check            makes the tables again, compares them, tests selected numbers a second way and compares the lines with numbers in README.md (all but its list of sources) and ALT.txt, and some of LIMITS.md, with the tables
  python3 build/count.py --papers FOLDER    counts again from the official files of the Census Bureau that lie in FOLDER under their own names (sources.tsv), as many as there are
Reads only this folder. Needs nothing but Python 3 (--papers compares ad1.xls too if xlrd is installed)."""
import csv, gzip, io, os, re, sys, zipfile
sys.dont_write_bytecode = True
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S, T = os.path.join(ROOT, 'sources'), os.path.join(ROOT, 'tables')
read = lambda p: open(p, encoding='utf-8').read()
tsv = lambda n: list(csv.DictReader(open(f'{S}/{n}', encoding='utf-8'), delimiter='\t'))
sh = lambda a, b: 100 * a / b
YEARS = range(1998, 2027)

def tally(rows, sex, lo, hi):
    """people, child of the householder, spouse in the home, both, answers"""
    t = [0] * 5
    for r in rows:
        if r[1] == sex and lo <= r[0] <= hi:
            c, s = r[2] == 5, r[3] in (1, 2); w = r[4]
            t[0] += w; t[1] += w * c; t[2] += w * s; t[3] += w * (c and s); t[4] += 1
    return t

def wives(y, lo, hi):
    """men: share with a spouse in the home, with a wife, with parents and no spouse there; share with parents among the men without a spouse and among the men without a wife; answers: all, with a wife, with a husband"""
    t = [0] * 6; n = [0] * 3
    for k, part in (((str(y), 1),) if y != 2014 else (('2014a', 5 / 8), ('2014b', 3 / 8))):
        for r in rows(k):
            if r[1] == 1 and lo <= r[0] <= hi:
                s = r[3] in (1, 2); w = s and r[-1] == 2; c = r[2] == 5; q = r[4] * part
                for i, g in enumerate((1, s, w, c and not s, c and not w)): t[i] += q * g
                n[0] += 1; n[1] += w; n[2] += s and r[-1] == 1
    a, s, w, c, d, _ = t
    return sh(s, a), sh(w, a), sh(c, a), sh(c, a - s), sh(d, a - w), n

CACHE = {}
def rows(k):
    if k not in CACHE:
        with gzip.open(f'{S}/survey_rows/asec{k}.tsv.gz', 'rt') as f: next(f); CACHE[k] = [tuple(map(int, l.split('\t'))) for l in f]
    return CACHE[k]
def survey(y, sex, lo, hi):
    if y != 2014: return tally(rows(str(y)), sex, lo, hi)
    a, b = tally(rows('2014a'), sex, lo, hi), tally(rows('2014b'), sex, lo, hi)      # two halves of one sample that year, 5/8 and 3/8 of it
    return [5 / 8 * p + 3 / 8 * q for p, q in zip(a[:4], b[:4])] + [a[4] + b[4]]

def men():
    """year -> men 25 to 29 in thousands: all, with parents and no spouse there, with a spouse, answers"""
    out = {}
    for r in tsv('men_25_to_29_printed_reports_1970_1995.tsv'):
        n = lambda k: int(r[k])
        out[n('year')] = n('men_25_29'), n('child_not_in_subfamily'), n('head_married_wife_present') + n('husband_of_householder') + n('subfamily_married_wife_present') + n('unrelated_family_married_wife_present'), None
    for y in YEARS:
        p, c, s, b, n = survey(y, 1, 25, 29); out[y] = p / 1e5, (c - b) / 1e5, s / 1e5, n
    return out

def ad1(first=True):
    """Census table AD-1, 25 to 34: year -> (men, sons at home, percent, women, daughters at home, percent); 2011 and 2021 have two rows, the revised one (r) stands first"""
    out = {}
    for l in read(f'{S}/census_table_ad1.tsv').split('\n')[1:]:
        v = l.split('\t')
        if v[0].isdigit() and 69 <= int(v[0]) <= 119 and v[3] != 'N':
            y = int(re.search(r'\d{4}', v[1])[0]); x = tuple(float(q) for q in v[2:5] + v[6:9])
            if y not in out or not first: out[y] = x
    return out
def ad3(y):
    v = next(l.split('\t') for l in read(f'{S}/census_table_ad3_25_to_34.tsv').split('\n') if l.split('\t')[1:2] == [str(y)]); return [float(q) if q else None for q in v[2:]]
ms2 = lambda y: next(l.split('\t') for l in read(f'{S}/census_table_ms2.tsv').split('\n') if l.split('\t')[1:2] and re.match(rf'{y}t?$', l.split('\t')[1]))[2:4]
def work(lo=25, hi=34, sexes=(1, 2)):
    h = [r for r in rows('2026') if r[1] in sexes and lo <= r[0] <= hi and r[2] == 5]; t = sum(r[4] for r in h)
    return t / 1e5, sh(sum(r[4] for r in h if r[6] in (1, 2)), t), sh(sum(r[4] for r in h if r[7] in (1, 2)), t), len(h)
def partner(y=2026):
    m = [r for r in rows(str(y)) if r[1] == 1 and r[0] <= 29]; return sh(sum(r[4] for r in m if r[5] > 0 and r[3] not in (1, 2)), sum(r[4] for r in m))

def tables():
    t = {}; M = men()
    t['1_men_25_to_29_1970_2026.tsv'] = [['year', 'men_25_to_29_thousands', 'with_parents_thousands', 'with_a_spouse_thousands', 'with_parents_percent', 'with_a_spouse_percent', 'with_parents_percent_of_those_without_a_spouse', 'men_who_answered']] + [
        [y, f'{a:.0f}', f'{c:.0f}', f'{s:.0f}', f'{sh(c, a):.1f}', f'{sh(s, a):.1f}', f'{sh(c, a - s):.1f}', n or ''] for y, (a, c, s, n) in sorted(M.items())]
    t['2_men_and_women_25_to_34_1960_2026.tsv'] = [['year', 'men_thousands', 'men_with_parents_thousands', 'men_percent', 'women_thousands', 'women_with_parents_thousands', 'women_percent', 'both_with_parents_thousands', 'both_percent']] + [
        [y, *(f'{q:.0f}' for q in v[:2]), f'{v[2]:.1f}', *(f'{q:.0f}' for q in v[3:5]), f'{v[5]:.1f}', f'{v[1] + v[4]:.0f}', f'{sh(v[1] + v[4], v[0] + v[3]):.1f}'] for y, v in sorted(ad1().items())]
    t['3_at_home_and_at_work_2026.tsv'] = [['group', 'at_home_thousands', 'had_a_job_percent', 'in_school_percent', 'people_who_answered']] + [
        [n, f'{a:.0f}', f'{b:.1f}', f'{c:.1f}', d] for n, q in (('men and women 25 to 34', (25, 34)), ('men 25 to 34', (25, 34, (1,))), ('women 25 to 34', (25, 34, (2,))), ('men 25 to 29', (25, 29, (1,)))) for a, b, c, d in [work(*q)]]
    t['wives_alone.tsv'] = [['year', 'men_aged', 'with_a_spouse_percent', 'with_a_wife_percent', 'with_parents_percent', 'with_parents_percent_of_those_without_a_spouse', 'with_parents_percent_of_those_without_a_wife', 'men_who_answered', 'men_with_a_wife_who_answered', 'men_with_a_husband_who_answered']] + [
        [y, f'{lo} to {hi}', *(f'{q:.1f}' for q in v[:5]), *v[5]] for lo, hi in ((25, 29), (25, 34)) for y in YEARS for v in [wives(y, lo, hi)]]
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in t.items()}

def error(y, group, what): return next((float(q['percent']), float(q['standard_error'])) for q in tsv('sampling_error.tsv') if (q['year'], q['group'], q['what']) == (str(y), group, what))
larger = lambda y: {k: float(v) for k, v in next(q for q in tsv('larger_survey_men_25_to_29.tsv') if q['year'] == str(y)).items()}

def lines():
    """the lines with numbers as README.md, ALT.txt and LIMITS.md must have them"""
    M, A = men(), ad1(); P = {y: (sh(c, a), sh(s, a), sh(c, a - s)) for y, (a, c, s, _) in M.items()}; B = read(f'{S}/boston_college_brief_excerpts.txt')
    bw, bm = re.search(r'The answer is ([\d.]+) and ([\d.]+) percentage', B).groups(); rw, rm = re.search(r'by ([\d.]+) and ([\d.]+) percentage', B).groups()
    a, b = P[1970], P[2026]; w, v, tie = wives(2026, 25, 29), wives(2026, 25, 34), wives(2022, 25, 29); job = work(); men29 = 'men 25-29'
    g26, g25, g22, gw = (error(y, men29, 'gap parents minus ' + k) for y, k in ((2026, 'spouse'), (2025, 'spouse'), (2022, 'spouse'), (2026, 'wife')))
    op, os_, og = (error(2026, men29, 'of those out of school: ' + k) for k in ('child of householder, no spouse', 'spouse', 'gap parents minus spouse')); L = {y: larger(y) for y in (2017, 2018, 2024)}
    fw, fp = (error(2026, 'women 25-29', k)[0] for k in ('spouse', 'child of householder, no spouse')); s34, p34 = v[0], A[2026][2]; low = min(P, key=lambda y: P[y][2]); h = next(q for q in tsv('men_25_to_29_printed_reports_1970_1995.tsv') if q['year'] == '1970')
    out = f'Among men aged 25 to 29 recorded as out of school in 2026, {op[0]:.1f}% lived with parents and {os_[0]:.1f}% with a spouse'
    readme = ['# More American men aged 25 to 29 live with their parents than with a wife',
        f'In the 2026 survey, {b[0]:.0f}% of them lived with their parents and {b[1]:.0f}% with a wife. In 1970 it was {a[0]:.0f}% and {a[1]:.0f}%.',
        f'The lines first crossed in {next(y for y in sorted(P) if P[y][0] > P[y][1])}. They were level in 2022 and 2025.',
        f'![Men aged 25 to 29 living with a wife and with their parents, 1970 to 2026: {a[1]:.0f} and {a[0]:.0f} percent in 1970, {b[1]:.0f} and {b[0]:.0f} percent in 2026](CARD.png)',
        *(f'| {y} | {P[y][0]:.1f}% | {P[y][1]:.1f}% | {P[y][2]:.1f}% |' for y in (1970, 1980, 1990, 2000, 2010, 2018, 2020, 2022, 2025, 2026)),
        'Available years: `tables/1_men_25_to_29_1970_2026.tsv`.',
        f'- The line for a wife counts a spouse in the home, since {next(y for y in YEARS if wives(y, 25, 29)[5][2])} also husbands of men.',
        f"- Wives alone are {w[1]:.1f}% in 2026. The order of the two lines stays the same in every year but 2022, a tie either way: {tie[2]:.1f}% with their parents, {tie[0]:.1f}% with a spouse, {tie[1]:.1f}% with a wife.",
        f"- Of all men aged 25 to 34, a third live with a wife either way: {v[0]:.1f}% with a spouse, {v[1]:.1f}% with a wife. Of the men aged 25 to 29 who don't live with a wife, {w[4]:.0f}% live with their parents; of those who don't live with a spouse it's {w[3]:.0f}%, too.",
        'Both counts since 1998: `tables/wives_alone.tsv`.',
        "## Men and women aged 25 to 34, the Census Bureau's own table",
        *(f'| {y} | {A[y][2]:.1f}% | {A[y][5]:.1f}% |' for y in (1960, 1970, 1980, 1990, 2000, 2010, 2020, 2022, 2025, 2026)),
        f"The men's highest year is {max(A, key=lambda y: A[y][2])}, the women's {max(A, key=lambda y: A[y][5])}. Together {(A[2026][1] + A[2026][4]) / 1000:.1f} million lived with their parents in 2026, {sh(A[2026][1] + A[2026][4], A[2026][0] + A[2026][3]):.1f}% of that age. Available years since 1960: `tables/2_men_and_women_25_to_34_1960_2026.tsv`.",
        f'In the 2026 survey, {job[1]:.0f}% of the men and women aged 25 to 34 who lived with their parents had a job, and {job[2]:.0f}% were in school. `tables/3_at_home_and_at_work_2026.tsv`',
        f'A study at Boston College compared 2007 with 2025, ages 25 to 34. The share living with parents rose {rm} points for men and {rw} for women. Rents, rental vacancies, inflation, jobs and wages together explain {bm} points for men and {bw} for women, the study estimates.',
        f"By hand: open report No. 212, page 13. Men aged 25 to 29, in thousands: {int(h['men_25_29']):,} in all, {int(h['head_married_wife_present']):,} + {h['subfamily_married_wife_present']} + {h['unrelated_family_married_wife_present']} with a wife, {h['child_not_in_subfamily']} with their parents.",
        f"- Another {partner():.0f}% of these men live with an unmarried partner. With a wife or a partner it's {b[1] + partner():.0f}%, more than with their parents.",
        f'- It holds for the late twenties. Of all men aged 25 to 34, {s34:.0f}% live with a wife and {p34:.0f}% with their parents.',
        f"- It doesn't hold for women. At 25 to 29, {fw:.0f}% live with a spouse and {fp:.0f}% with their parents.",
        f'- The gap of 2026 is {g26[0]:.1f} points, with a standard error of {g26[1]:.1f}. In 2025 both shares rounded to {P[2025][1]:.0f}%.',
        f'- The larger survey shows the same order with far more answers. There the share with parents went down, from {L[2018]["parents_no_spouse_percent"]:.0f}% in 2018 to {L[2024]["parents_no_spouse_percent"]:.0f}% in 2024.',
        f"- Of the men who don't live with a wife, a smaller share lives with parents than in 1970: {b[2]:.0f}% against {a[2]:.0f}%. The low was {P[low][2]:.0f}%, in {low}.",
        f'- Unmarried college students in dorms count as living at home in this survey. {out}.']
    alt = (f'Line chart titled "More men 25 to 29 live with parents than with a wife". It shows men aged 25 to 29 in the United States from 1970 to 2026. In 1970, {a[1]:.0f}% lived with a wife and {a[0]:.0f}% with their parents. The line for a wife falls almost without a break, the line for parents climbs with ups and downs. They cross in 2018. '
        f"In the 2026 survey, {b[0]:.0f}% lived with their parents and {b[1]:.0f}% with a wife. The two were level in 2022 and 2025. The line for parents counts men in a parent's home with no wife there, and unmarried dorm students; through 1995 it leaves out sons raising children there. 1996 and 1997 are missing. Recent years count husbands of men, too; wives alone are also {w[1]:.0f}% in 2026. "
        'Source: U.S. Census Bureau, Current Population Survey, printed reports of 1970 to 1995 and person files of 1998 to 2026.\n')
    limits = [f'there a wife is still ahead of parents: {s34:.0f}% against {p34:.0f}% of the men in 2026', f'rests on {M[2026][3]:,} answers. The gap between parents and a spouse is {g26[0]:.1f} points, standard error {g26[1]:.1f}; for wives alone it is {gw[0]:.2f} points, standard error {gw[1]:.2f}. In 2025 it was {-g25[0]:.1f} points the other way, standard error {g25[1]:.1f}, and in 2022 {-g22[0]:.1f} points, standard error {g22[1]:.1f}.',
        f'from {P[2025][0]:.0f}% to {b[0]:.0f}%', f"{L[2024]['parents_no_spouse_percent']:.1f}% with their parents, {L[2024]['spouse_percent']:.1f}% with a spouse, gap {L[2024]['gap_points']:.1f} points", f"In 2017 it already had {L[2017]['parents_no_spouse_percent']:.1f}% and {L[2017]['spouse_percent']:.1f}%", f'{out}, a gap of {og[0]:.2f} points, standard error {og[1]:.2f}',
        f"2026 is {error(2026, men29, 'child of householder')[0]:.1f}% instead of {b[0]:.1f}%"]
    return readme, alt, limits

def check():
    bad = 0
    def ok(what, a, b=True):
        nonlocal bad; g = a == b; bad += not g; print('OK  ' if g else 'BAD ', what, '' if a is True else a, '' if g else f'wanted {b}')
    for n, x in tables().items(): ok('table made again, same text: ' + n, os.path.exists(f'{T}/{n}') and read(f'{T}/{n}') == x)
    M, A = men(), ad1(); P = {y: (sh(c, a), sh(s, a), sh(c, a - s)) for y, (a, c, s, _) in M.items()}; r = lambda y: [round(q) for q in P[y]]
    ok('men 25 to 29, percent: parents, spouse, parents among those without a spouse, 1970', r(1970), [11, 75, 46]); ok('the same, 1980', r(1980), [14, 59, 33]); ok('the same, 2000', r(2000), [17, 41, 29]); ok('the same, 2025', r(2025), [23, 23, 30]); ok('the same, 2026', r(2026), [28, 23, 36])
    ok('years in which more lived with their parents', [y for y in sorted(P) if P[y][0] > P[y][1]], [2018, 2019, 2020, 2021, 2023, 2024, 2026]); ok('level years, percent', [r(2022)[:2], r(2025)[:2]], [[23, 23], [23, 23]])
    for q in tsv('men_25_to_29_printed_reports_1970_1995.tsv'):
        n = {k: int(v) if v else 0 for k, v in q.items()}; y = n['year']; d = n['head_of_family'] + n['husband_of_householder'] + n['in_subfamilies'] + n['child_not_in_subfamily'] + n['other_relative'] - n['in_families']
        if abs(d) > 1: ok(f'{y}: the only printed column that does not add up', (y, d), (1983, -86))
        if y > 1982: ok(f'{y}: printed 25 to 29 and 30 to 34 together give table AD-1', abs(n['child_not_in_subfamily'] + n['child_in_subfamily'] + n['men_30_34_child_not_in_subfamily'] + n['men_30_34_child_in_subfamily'] - A[y][1]) <= 1 and abs(n['men_25_29'] + n['men_30_34'] - A[y][0]) <= 1)
    off, F = {}, ad1(False)      # the public files of 2011 and 2021 carry the weights of the unrevised row
    for y in YEARS:
        for sex, k in ((1, 0), (2, 3)):
            p, c, *_ = survey(y, sex, 25, 34); d = sh(c, p) - F[y][k + 2]
            if abs(d) > .15: off[y, sex] = round(d, 1)
    ok('1998 to 2026: our count of the 25 to 34 year olds against table AD-1, years off by more than 0.15 points', sorted({y for y, _ in off}), [2003]); print('     ', off)
    ok('AD-1 men 1970, 2020, 2026', [A[y][2] for y in (1970, 2020, 2026)], [9.5, 22.0, 20.2]); ok('AD-1 women 1970, 2026', [A[1970][5], A[2026][5]], [6.6, 15.6]); ok('women: 2026 is the highest', max(A, key=lambda y: A[y][5]), 2026); ok('men: 2020 is the highest', max(A, key=lambda y: A[y][2]), 2020)
    ok('at home and at work, 25 to 34', [round(q) for q in work()[1:3]], [72, 12]); ok('unmarried partner, men 25 to 29', round(partner()), 15); ok('median age at first marriage, men 1970 and 2026', [ms2(1970)[0], ms2(2026)[0]], ['23.2', '30.5'])
    L = larger(2024); ok('larger survey 2024, percent: parents, spouse', [round(L['parents_no_spouse_percent']), round(L['spouse_percent'])], [26, 22])
    W = {y: wives(y, 25, 29) for y in YEARS}; ok('men 25 to 29 with a wife alone, 2026, against the count with the replicate weights', [f'{W[2026][1]:.2f}', f"{wives(2026, 25, 34)[1]:.2f}"], [f"{error(2026, g, 'wife')[0]:.2f}" for g in ('men 25-29', 'men 25-34')]); ok('the same, 2026, percent and answers', [f'{W[2026][1]:.1f}', W[2026][5]], ['23.0', [3696, 934, 15]])
    ok('years in which more lived with their parents than with a wife alone', [y for y in YEARS if W[y][2] > W[y][1]], [2018, 2019, 2020, 2021, 2022, 2023, 2024, 2026]); ok('first year with husbands of men in the file', min(y for y in YEARS if W[y][5][2]), 2019)
    ok('every spouse in the home has a sex on file', all(r[-1] in (1, 2) for y in YEARS for k in ((str(y),) if y != 2014 else ('2014a', '2014b')) for r in rows(k) if r[3] in (1, 2)))
    B = read(f'{S}/boston_college_brief_excerpts.txt'); ok('Boston College', all(q in B for q in ('3.0 and 2.7', '4.9 and 5.9')))
    want, alt, limits = lines(); R_ = read(f'{ROOT}/README.md'); a, z = R_.index('## Sources'), R_.index('## How to check')
    have = [l for l in (R_[:a] + R_[z:]).split('\n') if re.search(r'\d', l) and not re.match(r'(python3|sha256sum|It makes the four tables)', l)]
    for l in have:
        if l not in want: ok('README line not borne out: ' + l, False)
    for l in want:
        if l not in have: ok('README lacks: ' + l, False)
    ok('README: lines with numbers', len(have), len(want)); ok('ALT', read(f'{ROOT}/ALT.txt') == alt); K = read(f'{ROOT}/LIMITS.md')
    for l in limits: ok('LIMITS: ' + l, l in K)
    print('CHECK OK' if not bad else f'{bad} BAD'); return bad

def official(folder):
    """the same rows out of the official files"""
    n = bad = 0
    for q in csv.DictReader(open(f'{ROOT}/sources.tsv', encoding='utf-8'), delimiter='\t'):
        m = re.match(r'survey_rows/asec(\w+)\.tsv\.gz', q['file_here']); f = os.path.join(folder, q['address'].split('/')[-1])
        if not m or not os.path.exists(f): continue
        k = m[1]; z = zipfile.ZipFile(f); p = [x for x in z.namelist() if x.lower().split('/')[-1].startswith('pppub')]; got = []; sex = {}
        if p:
            r = csv.reader(io.TextIOWrapper(z.open(p[0]), 'latin-1')); h = next(r); i = [h.index(c) for c in ('A_AGE', 'A_SEX', 'A_EXPRRP', 'A_MARITL', 'MARSUPWT', 'PECOHAB', 'PEMLR', 'A_HSCOL')]; e = [h.index(c) for c in ('PH_SEQ', 'A_LINENO', 'A_SPOUSE')]
            for x in r:
                H, n1, n2 = (int(x[j]) for j in e); sex[H, n1] = int(x[i[1]])
                if 25 <= int(x[i[0]]) <= 34: got.append((tuple(round(float(x[j])) for j in i), (H, n2)))
        else:
            at = ((14, 16), (19, 20), (12, 14), (16, 17), (65, 73)) if int(k[:4]) < 2011 else ((18, 20), (23, 24), (14, 16), (20, 21), (154, 162)); e = ((1, 6), (8, 10), (17, 19)) if int(k[:4]) < 2011 else ((1, 6), (10, 12), (21, 23))      # household, line number, line number of the spouse
            for l in z.open(max(z.infolist(), key=lambda t: t.file_size)):
                if l[:1] != b'3': continue
                H, n1, n2 = (int(l[slice(*a)]) for a in e); sex[H, n1] = int(l[slice(*at[1])])
                if 25 <= int(l[slice(*at[0])]) <= 34: got.append((tuple(int(l[slice(*a)]) for a in at), (H, n2)))
        got = [v + (sex[s] if v[3] in (1, 2) else 0,) for v, s in got]      # last column: the sex of the spouse in the home, 1 a husband, 2 a wife
        g = got == rows(k); n += 1; bad += not g; print('SAME' if g else 'DIFFERENT', k, len(got), 'people', f)
    f = os.path.join(folder, 'ad1.xls')
    if os.path.exists(f):
        try: import xlrd
        except ImportError: print('ad1.xls: xlrd is not installed, not compared')
        else:
            s = xlrd.open_workbook(f).sheet_by_index(0); A = ad1(); d = {}
            for i in range(68, 119):
                v = s.row_values(i)
                if v[2] != 'N': d.setdefault(int(re.search(r'\d{4}', str(v[0]))[0]), (v[1], v[2], v[5], v[6]))
            g = all((A[y][0], A[y][1], A[y][3], A[y][4]) == x for y, x in d.items()); n += 1; bad += not g; print('SAME' if g else 'DIFFERENT', 'ad1.xls', len(d), 'years')
    print(n, 'official files compared,', bad, 'different'); return bad or not n

if __name__ == '__main__':
    if '--papers' in sys.argv: sys.exit(1 if official(sys.argv[sys.argv.index('--papers') + 1]) else 0)
    if '--check' in sys.argv: sys.exit(1 if check() else 0)
    os.makedirs(T, exist_ok=True)
    for n, x in tables().items(): open(f'{T}/{n}', 'w', encoding='utf-8').write(x); print('wrote', n)
