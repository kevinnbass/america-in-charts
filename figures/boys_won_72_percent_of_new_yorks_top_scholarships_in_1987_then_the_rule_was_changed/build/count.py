#!/usr/bin/env python3
"""New York's scholarships, the National Merit test and women's share of college students: makes the tables from sources/ (Python 3 alone).
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables, the page and the cards; exit 1 on any difference"""
import csv, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def read(name):
    with open(f'{ROOT}/{name}', encoding='utf-8', newline='') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
SAID = {r['name']: r['words'] for r in read('sources/passages.tsv')}
def nums(name): return [float(x) if '.' in x else int(x) for x in re.findall(r'\d+(?:\.\d+)?', SAID[name])]
T = nums('table')
WON = {T[i]: dict(zip(('top_boys', 'top_girls', 'regents_boys', 'regents_girls'), T[i + 1:i + 5])) for i in (0, 5)}
COMPETED = nums('shares_1987')[1]   # boys' share of the competitors, 1987
COLLEGE = [(int(r['year']), int(r['all_students']), int(r['men']), int(r['women']), r['women_percent_as_printed'], r['table']) for r in read('sources/college_students_by_sex.tsv')]
def women(year): return next(100 * w / a for y, a, m, w, p, t in COLLEGE if y == year)
def gap_before():
    """selection score of the year before the settlement: verbal twice, math once, boys minus girls"""
    bv, bm, _, _, gv, gm = nums('averages_1995'); return 2 * bv + bm - 2 * gv - gm
def tables():
    rule = {1987: 'SAT alone', 1988: 'grades and SAT, equal weight'}
    c = nums('complaint'); g = nums('gap')
    t = {'1_new_york_scholarships_1987_1988.tsv': [['year', 'decided_by', 'top_scholarship_boys_percent', 'top_scholarship_girls_percent', 'regents_scholarship_boys_percent', 'regents_scholarship_girls_percent']] + [[y, rule[y]] + list(WON[y].values()) for y in sorted(WON)],
         '2_national_merit_test.tsv': [['what', 'number', 'whose_number'], ['boys among those who took the test, percent', c[0], 'the complaint of 1994'], ['boys among the semifinalists and finalists, percent', c[1], 'the complaint of 1994'], ['average gap before the writing part, points', g[0], 'FairTest, on numbers of the College Board'], ['average gap on the first test with it, points', g[1], 'FairTest, on numbers of the College Board'], ['gap smaller by, percent', round(100 * (g[0] - g[1]) / g[0]), 'worked out from the two']],
         '3_women_among_college_students_1947_2024.tsv': [['year', 'all_students', 'men', 'women', 'women_percent', 'table']] + [[y, a, m, w, f'{100 * w / a:.1f}', t] for y, a, m, w, p, t in COLLEGE],
         '4_national_merit_test_averages_1995.tsv': [['part', 'boys', 'girls', 'boys_ahead_by']] + [list(r) for r in averages()]}
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in t.items()}
def averages():
    bv, bm, _, _, gv, gm = nums('averages_1995')
    return [(n, round(b, 1), round(g, 1), round(b - g, 1)) for n, b, g in (('Verbal', bv, gv), ('Math', bm, gm), ('Scholarship score: verbal twice, math once', 2 * bv + bm, 2 * gv + gm))]
def page_rows(): return [f'| {y} | {a:,} | {m:,} | {w:,} | {100 * w / a:.1f}% |' for y, a, m, w, p, t in COLLEGE]
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    with open(f'{ROOT}/README.md', encoding='utf-8') as f: page = f.read()
    lines = page.splitlines()
    ok('college rows on the page', [l for l in lines if re.match(r'\| (19|20)\d\d \| [\d,]{9,} ', l)] == page_rows())
    ok('scholarship rows on the page', all(f"| {y} | {r} | {WON[y]['top_boys']}% | {WON[y]['top_girls']}% | {WON[y]['regents_boys']}% | {WON[y]['regents_girls']}% |" in lines for y, r in ((1987, 'the SAT alone'), (1988, 'grades and the SAT, half and half'))))
    ok('sentence and table of the ruling agree on 1987', nums('shares_1987')[2:] == [WON[1987]['top_boys'], WON[1987]['regents_boys']])
    ok('competed, won 1987, won 1988', [COMPETED, WON[1987]['top_boys'], WON[1988]['top_boys']], [47, 72, 62])
    ok('boys and girls make 100 percent', all(v['top_boys'] + v['top_girls'] == 100 == v['regents_boys'] + v['regents_girls'] for v in WON.values()))
    ok('girls among the applicants of both years, percent', nums('applicants')[2], 54)
    ok('number and sum of the scholarships', nums('awards')[2:4] if ',' in SAID['awards'] else 0, [250, 1000])
    ok('grades, girls and boys', nums('grades')[1:], [85, 84.4])
    ok('men and women make the total, within the rounding', all(abs(m + w - a) <= 100 for y, a, m, w, p, t in COLLEGE))
    ok('shares as the table prints them', all(p == 'not printed' or p == f'{100 * w / a:.1f}' for y, a, m, w, p, t in COLLEGE))
    ok('years in the series', [len(COLLEGE), COLLEGE[0][0], COLLEGE[-1][0]], [75, 1947, 2024])
    ok('women, percent, 1947 1978 1979 1988 1996 2024', [f'{women(y):.1f}' for y in (1947, 1978, 1979, 1988, 1996, 2024)], ['29.0', '49.9', '50.9', '54.0', '55.8', '57.7'])
    ok('the majority in every year since', min(y for y, *_ in COLLEGE if all(women(z) > 50 for z, *_ in COLLEGE if z >= y)), 1979)
    ok('men, percent, 2024', f'{100 - women(2024):.1f}', '42.3')
    ok('complaint, percent', nums('complaint')[:2], [45, 60])
    ok('gap smaller by, percent', round(100 * (nums('gap')[0] - nums('gap')[1]) / nums('gap')[0]), 40)
    ok('gap from the averages in the newspaper, points', round(gap_before(), 1), 3.8)
    for n in ('help_girls', 'not_against_men', 'not_made_for_it', 'preliminary', 'not_decided', 'planned', 'state_says', 'boys_top', 'boys_scores', 'agreed', 'when', 'given', 'not_enough', 'settled', 'resolves', 'no_conclusion', 'equal_chance', 'girls_grades'): ok('on the page word for word: ' + n, SAID[n] in page)
    ok('on the page word for word: the letter', 'to provide for a better balance of male and female winners' in page and 'to provide for a better balance of male and female winners' in SAID['letter'])
    ok('averages on the page', all(f'| {n} | {b} | {g} | {x} |' in lines for n, b, g, x in averages()))
    ok('boys among the top scorers of the test, percent', nums('boys_top')[-1] if ',' in SAID['boys_top'] else 0, 60)
    ok('women, fall 1996, on the page', all(f'{w:,} women of {a:,} students, {100 * w / a:.1f}%' in page for y, a, m, w, p, t in COLLEGE if y == 1996))
    ok('the five sentences of the claim', all(page.count(s) == 2 for s in ('Boys are not supposed to win.', 'In 1996 boys led on the National Merit scholarship test.', 'Women were already 56% of college students.', 'Washington settled a complaint about the test without ruling that it was unfair.')) and '> The College Board changed the test "to help girls catch up."' in page)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
