#!/usr/bin/env python3
"""Twelfth-grade boys who never go out on a date: makes the tables from sources/ and checks every number of the post.
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables and with the numbers in the post; exit 1 on any difference"""
import csv, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NEVER, OUT = 'never go out with a date', 'go out for fun three or more evenings a week'
def tsv(n):
    with open(f'{ROOT}/sources/{n}', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t'))
def nyu(answer, sex='boys', col='percent'): return {int(r['year']): float(r[col]) for r in tsv('nyu_yearly_by_sex.tsv') if (r['answer'], r['sex']) == (answer, sex)}
def second(sex='boys'): return {int(r['year']): float(r['percent_never_date_read_off_the_picture']) for r in tsv('second_chart_read_off_1995_2025.tsv') if r['sex'] == sex}
def births(): return {int(r['year']): float(r['births_per_1000']) for r in tsv('teen_births_per_1000_girls_15_to_19.tsv')}
YEARS = range(1976, 2025)
FOURTH = range(1976, 2025, 4)      # the bars of CARD__v2.png
def tables():
    b, g, eb, n = nyu(NEVER), nyu(NEVER, 'girls'), nyu(NEVER, col='standard_error'), nyu(NEVER, col='students'); o, p = nyu(OUT), nyu(OUT, 'girls'); s, t = second(), second('girls')
    T = {'1_seniors_who_never_date_1976_2024.tsv': [['year', 'boys_percent', 'girls_percent', 'boys_margin_95_percent', 'boys_asked']] + [[y, f'{b[y]:.1f}', f'{g[y]:.1f}', f'{1.96 * eb[y]:.1f}', f'{n[y]:.0f}'] for y in YEARS],
         '2_seniors_out_three_or_more_evenings_a_week_1976_2024.tsv': [['year', 'boys_percent', 'girls_percent']] + [[y, f'{o[y]:.1f}', f'{p[y]:.1f}'] for y in YEARS],
         '3_two_authors_side_by_side_1995_2025.tsv': [['year', 'boys_nyu', 'boys_second_chart', 'girls_nyu', 'girls_second_chart']] + [[y, f'{b[y]:.1f}' if y in b else '', f'{s[y]:.1f}', f'{g[y]:.1f}' if y in g else '', f'{t[y]:.1f}'] for y in s],
         '4_boys_who_never_date_every_fourth_year.tsv': [['year', 'boys_percent', 'on_the_card', 'boys_margin_95_percent', 'boys_asked']] + [[y, f'{b[y]:.2f}', f'{b[y]:.0f}%', f'{1.96 * eb[y]:.1f}', f'{n[y]:.0f}'] for y in FOURTH]}
    return {k: '\n'.join('\t'.join(map(str, x)) for x in v) + '\n' for k, v in T.items()}
def check():
    bad = []
    def ok(what, got, want): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x, True)
    b, g, o = nyu(NEVER), nyu(NEVER, 'girls'), nyu(OUT); e = range(1976, 1992)
    ok('every year from 1976 to 2024 is there, boys and girls', (sorted(b), sorted(g), sorted(o)) == (list(YEARS),) * 3, True)
    ok('boys who never date, 1976 and 2024', (b[1976], b[2024]), (14.81, 54.2)); ok('1976 is 1 in', round(100 / b[1976]), 7)
    ok('1976 to 1991, every year between 12 and 15 percent', (min(b[y] for y in e), max(b[y] for y in e)), (12.23, 14.81))
    ok('1991 to 2024, times', round(b[2024] / b[1991], 1), 4.0); ok('2007, the year of the first iPhone', round(b[2007]), 27); ok('2018, still on paper', round(b[2018]), 50)
    ok('worst year', max((round(p, 1), y) for y, p in b.items()), (57.8, 2021)); ok('above half in every year since 2020', [y for y in b if b[y] > 50], [2020, 2021, 2022, 2023, 2024])
    ok('girls who never date, 1976 and 2024', (round(g[1976]), round(g[2024])), (16, 54)); ok('boys out three or more evenings, 1976 and 2024', (round(o[1976]), round(o[2024])), (57, 29))
    for sex, n in (('boys', b), ('girls', g)): s = second(sex); ok(f'second author, {sex}, 30 years, widest gap in points under 0.5', max(abs(s[y] - n[y]) for y in range(1995, 2025)) < .5, True)
    ok('second author, boys 2025, read off the picture', round(second()[2025]), 53)
    m = float(tsv('michigan_1985_report_page_92.tsv')[0]['boys_percent']); ok('Michigan, 1985 report, boys of the classes 1976 to 1980', m, 12.5); ok('  is within 1 point of the NYU mean of those years', abs(m - sum(b[y] for y in range(1976, 1981)) / 5) < 1, True)
    a = {int(r['year']): float(r['percent']) for r in tsv('nyu_yearly_never_date_all_seniors.tsv')}; h = {int(r['year']): 100 - float(r['percent_of_seniors_who_date']) for r in tsv('health_department_report_2008.tsv')}
    ok('health department report, all seniors who never date, 1990 and 2006, same whole number', [(h[y], round(a[y])) for y in h], [(14.0, 14), (27.0, 27)])
    q = births(); ok('births for every 1,000 girls of 15 to 19, 1991 and 2019', (round(q[1991]), round(q[2019])), (62, 17))
    # the card with every fourth year, and the sentences about it
    text = {k: ' '.join(open(f'{ROOT}/{k}', encoding='utf-8').read().split()) for k in ('README.md', 'LIMITS.md', 'ALT__v2.txt')}
    ok('bars of the card', [(y, round(b[y])) for y in FOURTH], [(1976, 15), (1980, 12), (1984, 14), (1988, 14), (1992, 15), (1996, 18), (2000, 21), (2004, 27), (2008, 28), (2012, 34), (2016, 45), (2020, 51), (2024, 54)])
    for y in FOURTH: ok(f'ALT__v2 has the bar of {y}', f'{y}: {b[y]:.0f}%' in text['ALT__v2.txt'], True)
    ok('years on the card and years counted', (len(FOURTH), len(b)), (13, 49)); z = max(b, key=b.get); ok('the highest year is not among the bars', (z, z in FOURTH), (2021, False))
    k = {y: n_ for y, n_ in nyu(NEVER, col='students').items()}; e2 = nyu(NEVER, col='standard_error'); ok('boys asked and margin, 2020', (round(k[2020]), round(1.96 * e2[2020], 1)), (1637, 3.4))
    ok('README and LIMITS say so', all(s in text['README.md'] for s in ('1 in 7', '14.8%', '54.2%', '57.8% in 2021')) and all(s in text['LIMITS.md'] for s in ('13 of the 49 years', '57.8%', '1,637 boys')), True)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
