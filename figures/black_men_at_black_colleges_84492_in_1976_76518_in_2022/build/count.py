#!/usr/bin/env python3
"""Black men and women at historically Black colleges: makes the tables from the official rows in sources/ (Python 3 alone).
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables, the page and the numbers of the cards; exit 1 on any difference"""
import csv, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def rows(n):
    with open(f'{ROOT}/sources/{n}', encoding='utf-8') as f: return [l.rstrip('\n').split('\t') for l in f]
num = lambda s: float(s.replace(',', ''))
def edition(y):
    """{year: (Black students, men, women)} at the Black colleges, as the Digest of year y prints them"""
    R = rows(f'table_313_20_digest_{y}.tsv'); i = [k for k, r in enumerate(R) if any(c.strip() == 'Black students' for c in r)][0]
    return {int(r[0]): tuple(int(num(c)) for c in r[1:4]) for r in R[i + 1:] if re.fullmatch(r'(19|20)\d\d', r[0])}
B = edition(2023); YEARS = sorted(B)
def all_colleges():
    """{year: (Black students, women, men)} at all colleges, thousands"""
    R = rows('table_306_10_digest_2025.tsv'); Y = next(r for r in R if r[0] == '1976'); n = len(Y) // 2; T = [r for r in R if r[0].strip() == 'Black'][:3]
    return {int(y): tuple(num(t[1 + i]) for t in T) for i, y in enumerate(Y[:n])}
A = all_colleges(); AY = sorted(A)
IP = list(csv.DictReader(open(f'{ROOT}/sources/ipeds_black_colleges_2022_2023.tsv', encoding='utf-8'), delimiter='\t'))
def raw(y, k, s): return sum(int(r[k + s]) for r in IP if r['fall'] == str(y))
def college(y, unit, k, s): return next(int(r[k + s]) for r in IP if r['fall'] == str(y) and r['UNITID'] == unit)
def men_share(y): return 100 * B[y][1] / B[y][0]
def men_share_all(y): return 100 * A[y][2] / (A[y][1] + A[y][2])
def survey(n, y, cols):
    """values of one year in a survey table, standard errors left out"""
    r = next(r for r in rows(n) if re.fullmatch(f'{y}\\d?(,\\d)?', r[0])); v = [c for c in r[1:] if not c.startswith('(') and c != '!']; return [float(v[c]) for c in cols]
def on_time(): r = next(r for r in rows('table_219_40_digest_2015.tsv') if r[0].startswith('United States')); return float(r[9]), float(r[15])
DROP = lambda y: survey('table_219_70_digest_2023.tsv', y, (5, 9))       # Black men, Black women, 16 to 24
INCOL = lambda y: survey('table_302_60_digest_2023.tsv', y, (14, 15))    # Black men, Black women, 18 to 24
def tables():
    T = {'1_black_students_at_black_colleges_1976_2022.tsv': [['fall', 'black_students', 'men', 'women', 'men_percent', 'women_for_100_men']] + [[y, *B[y], f'{men_share(y):.1f}', round(100 * B[y][2] / B[y][1])] for y in YEARS],
         '2_black_students_at_all_colleges_1976_2024.tsv': [['fall', 'black_students_thousands', 'men_thousands', 'women_thousands', 'men_percent']] + [[y, A[y][0], A[y][2], A[y][1], f'{men_share_all(y):.1f}'] for y in AY],
         '3_raw_college_files_2022_2023.tsv': [['fall', 'sex', 'colleges', 'black', 'two_or_more_races', 'race_unknown', 'all_three_together']] + [[y, n, sum(r['fall'] == str(y) for r in IP), *(x := [raw(y, k, s) for k in ('EFBKAA', 'EF2MOR', 'EFUNKN')]), sum(x)] for y in (2022, 2023) for s, n in (('M', 'men'), ('W', 'women'))],
         '4_same_year_in_older_editions.tsv': [['fall', 'sex', 'edition', 'printed_then', 'printed_in_digest_2023']] + [[y, n, e, edition(e)[y][i], B[y][i] if y in B else 'left out'] for e in (2013, 2019, 2022) for y in sorted(edition(e)) for i, n in ((1, 'men'), (2, 'women')) if y not in B or edition(e)[y][i] != B[y][i]],
         '5_young_people_before_and_in_college.tsv': [['what', 'year', 'black_men_or_boys', 'black_women_or_girls']] + [['aged 16 to 24, out of school without a diploma or GED, percent', y, *DROP(y)] for y in (1976, 2022)] + [['aged 18 to 24, in college, percent', y, *INCOL(y)] for y in (1976, 2022)] + [['public high school finished in four years, estimate, percent', '2012-13', *on_time()]]}
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in T.items()}
def page_rows():
    return [f'| {y} | {B[y][1]:,} | {B[y][2]:,} | {men_share(y):.1f}% |' for y in YEARS] + [f'| {y} | {A[y][2] * 1000:,.0f} | {A[y][1] * 1000:,.0f} | {men_share_all(y):.1f}% |' for y in AY]
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    with open(f'{ROOT}/README.md', encoding='utf-8') as f: page = f.read().splitlines()
    ok('rows of the two year tables on the page', [l for l in page if re.match(r'\| (19|20)\d\d \| [\d,]+ \| [\d,]+ \| ', l)] == page_rows())
    ok('men and women add up to all Black students, every year', all(B[y][0] == B[y][1] + B[y][2] for y in YEARS))
    ok('the same at all colleges, within rounding', all(abs(A[y][0] - A[y][1] - A[y][2]) < .15 for y in AY))
    ok('men 1976 and 2022', (B[1976][1], B[2022][1]), (84492, 76518)); ok('women 1976 and 2022', (B[1976][2], B[2022][2]), (105813, 142809))
    ok('men fewer by, women more by', (B[1976][1] - B[2022][1], B[2022][2] - B[1976][2]), (7974, 36996))
    ok('most men', max((B[y][1], y) for y in YEARS), (101605, 2010)); ok('fewest men', min((B[y][1], y) for y in YEARS), (72727, 2020))
    ok('years with fewer men than 1976', [y for y in YEARS if B[y][1] < B[1976][1]], [1980, 1982, 1984, 1986, 1988, 1990, 2016, 2017, 2018, 2019, 2020, 2021, 2022])
    ok('years with fewer women than 1976', [y for y in YEARS if B[y][2] < B[1976][2]], [1982, 1984, 1986])
    ok('men, percent of Black students there', [round(men_share(y)) for y in (1976, 2022)], [44, 35])
    ok('all colleges, men, percent', [round(men_share_all(y)) for y in (1976, 2022, 2024)], [45, 36, 36])
    ok('all colleges 1976 to 2024, times', [round(A[2024][i] / A[1976][i], 2) for i in (2, 1)], [1.96, 2.91])
    ok('1976 in every edition and in the reports of 1996 and 2004', all(edition(e)[1976] == B[1976] for e in (2013, 2019, 2022)) and all(all(w in open(f'{ROOT}/sources/{f}', encoding='utf-8').read() for w in ('84,492', '105,813')) for f in ('report_1996_rows.txt', 'report_2004_table_a6.txt')))
    ok('raw files, 2023, men: Black, two or more races, unknown, together', [raw(2023, k, 'M') for k in ('EFBKAA', 'EF2MOR', 'EFUNKN')] + [sum(raw(2023, k, 'M') for k in ('EFBKAA', 'EF2MOR', 'EFUNKN'))], [75110, 2822, 4528, 82460])
    ok('together still fewer than in 1976', 82460 < B[1976][1])
    ok('Howard University 2022, women and men', (college(2022, '131520', 'EFBKAA', 'W'), college(2022, '131520', 'EFBKAA', 'M')), (6163, 2418))
    ok('women for 100 men', [round(100 * B[y][2] / B[y][1]) for y in (1976, 2022)], [125, 187]); ok('since 2010, men and women, percent', [round(100 * B[2022][i] / B[2010][i] - 100) for i in (1, 2)], [-25, -13])
    ok('colleges in the raw files', [sum(r['fall'] == y for r in IP) for y in ('2022', '2023')], [100, 101])
    ok('out of school without a diploma', (DROP(1976), DROP(2022)), ([21.2, 19.9], [5.1, 6.2])); ok('in college, 18 to 24', (INCOL(1976), INCOL(2022)), ([22.0, 22.9], [32.5, 39.2])); ok('finished on time 2013', on_time(), (64.3, 74.8))
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
