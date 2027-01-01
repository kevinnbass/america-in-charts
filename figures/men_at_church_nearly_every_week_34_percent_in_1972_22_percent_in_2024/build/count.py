#!/usr/bin/env python3
"""Men who go to religious services every week or nearly every week: makes the tables from sources/ and checks every number of the post.
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables and with the numbers in the post; exit 1 on any difference"""
import csv, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/sources/{n}', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t'))
C = [(int(r['year']), r['sex'], r['age'], int(r['attend_code']), int(r['people_asked']), float(r['weighted_people'])) for r in tsv('gss_attendance_counts.tsv')]
YEARS = sorted({r[0] for r in C}); YOUNG = ('18 to 29', '30 to 34'); DEC = {'1970s': (1972, 1978), '1980s': (1980, 1989), '1990s': (1990, 1998), '2000s': (2000, 2008), '2010s': (2010, 2018), '2020s': (2021, 2024)}
def share(l, h, sex='men', codes=(6, 7, 8), ages=None):
    r = [x for x in C if l <= x[0] <= h and x[1] == sex and (ages is None or x[2] in ages)]; return 100 * sum(x[5] for x in r if x[3] in codes) / sum(x[5] for x in r)
def asked(l, h, sex='men', ages=None): return sum(x[4] for x in C if l <= x[0] <= h and x[1] == sex and (ages is None or x[2] in ages))
def married(): return {(int(r['year']), r['men']): 100 * float(r['weighted_every_week_or_nearly']) / float(r['weighted_people']) for r in tsv('gss_men_by_marriage.tsv')}
def gallup(): return {r['years']: {k: int(v) for k, v in r.items() if k != 'years'} for r in tsv('gallup_at_least_monthly_by_sex_and_age.tsv')}
def tables():
    T = {'1_every_survey_1972_2024.tsv': [['year', 'men_every_week_or_nearly_percent', 'women_every_week_or_nearly_percent', 'men_never_percent', 'women_never_percent', 'men_asked', 'women_asked']] + [[y] + [f'{share(y, y, s, c):.1f}' for c in ((6, 7, 8), (0,)) for s in ('men', 'women')] + [asked(y, y, s) for s in ('men', 'women')] for y in YEARS]}
    T['2_under_35_by_decade.tsv'] = [['surveys', 'first', 'last', 'men_percent', 'women_percent', 'men_never_percent', 'men_asked']] + [[k, l, h, f'{share(l, h, ages=YOUNG):.1f}', f"{share(l, h, 'women', ages=YOUNG):.1f}", f'{share(l, h, codes=(0,), ages=YOUNG):.1f}', asked(l, h, ages=YOUNG)] for k, (l, h) in DEC.items()]
    T['3_men_by_marriage.tsv'] = [['year', 'men', 'every_week_or_nearly_percent']] + [[y, k, f'{v:.1f}'] for (y, k), v in married().items()]
    return {k: '\n'.join('\t'.join(map(str, x)) for x in v) + '\n' for k, v in T.items()}
def check():
    bad = []
    def ok(what, got, want): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x, True)
    M = {y: share(y, y) for y in YEARS}; N = {y: share(y, y, codes=(0,)) for y in YEARS}; W = {y: share(y, y, 'women') for y in YEARS}
    ok('men every week or nearly, 1972, 2018, 2022, 2024', [round(M[y]) for y in (1972, 2018, 2022, 2024)], [34, 25, 18, 22])
    ok('1972 to 1994, lowest survey', round(min(M[y] for y in YEARS if y <= 1994), 1), 27.1); ok('since 2021, lowest and highest', (round(min(M[y] for y in YEARS if y > 2020)), round(max(M[y] for y in YEARS if y > 2020))), (18, 22))
    ok('men who never go, 1972 and 2024: 1 in', (round(100 / N[1972]), round(100 / N[2024])), (9, 3)); ok('1972: regulars for each man who never goes', round(M[1972] / N[1972]), 3); ok('every survey since 2012: more men never go than go nearly every week', all(N[y] > M[y] for y in YEARS if y >= 2012), True)
    ok('women 1972 and 2024', (round(W[1972]), round(W[2024])), (46, 29)); ok('women fell by more points', W[1972] - W[2024] > M[1972] - M[2024], True); ok('women above men in every survey', all(W[y] > M[y] for y in YEARS), True)
    ok('men under 35 by decade', [round(share(l, h, ages=YOUNG)) for l, h in DEC.values()], [23, 21, 20, 19, 17, 14]); ok('men under 35 asked, smallest decade', min(asked(l, h, ages=YOUNG) for l, h in DEC.values()), 1038)
    m = married(); ok('2024, married and not married men', (round(m[2024, 'married']), round(m[2024, 'not married'])), (29, 14))
    g = gallup(); ok('Gallup, men 18 to 29, 2000-2001, 2022-2023, 2024-2025', [g[k]['men_18_29'] for k in ('2000-2001', '2022-2023', '2024-2025')], [45, 33, 40]); ok('Gallup, men 50 to 64, 2000-2001, 2022-2023, 2024-2025', [g[k]['men_50_64'] for k in ('2000-2001', '2022-2023', '2024-2025')], [53, 41, 42])
    ok('Gallup, men over 30, change since 2022-2023', [g['2024-2025'][k] - g['2022-2023'][k] for k in ('men_30_49', 'men_50_64', 'men_65_plus')], [2, 1, -2])
    s = {(r['year'], r['who']): r for r in tsv('gss_margins_and_second_weight.tsv')}; ok('second weight gives the same whole numbers for men in 2022 and 2024', [round(float(s[y, 'men']['percent_with_weight_WTSSNRPS'])) for y in ('2022', '2024')], [18, 22])
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
