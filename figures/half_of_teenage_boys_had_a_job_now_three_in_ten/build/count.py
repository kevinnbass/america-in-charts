#!/usr/bin/env python3
"""Teenage boys with a job: makes the tables from sources/ and checks every number of the post.
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables and with the numbers in the post; exit 1 on any difference"""
import csv, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/sources/{n}', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t'))
def report(): return {int(r['year']): {k: float(v) for k, v in r.items() if k != 'year'} for r in tsv('president_report_teens_at_work.tsv')}
def abstract(sex='boys'): return {int(r['year']): float(r[sex + '_16_19_percent']) for r in tsv('statistical_abstract_civilian_participation.tsv')}
def months(sex, age, year=None): return [r for r in tsv('monthly_survey_our_count.tsv') if r['sex'] == sex and r['age'] == age and year in (None, int(r['year']))]
def mean(rows, k): return sum(float(r[k]) for r in rows) / len(rows)
def from_rate(y, sex='boys'):
    """share at work = participation rate x the employed part of the labor force, all three printed"""
    e, u = report()[y][sex + '_16_19_employed_thousands'], report()[y][sex + '_unemployed_thousands']; return abstract(sex)[y] * e / (e + u)
def series():
    """year -> (percent of boys 16 to 19 with a job, how it was counted)"""
    R, A, s = report(), abstract(), {}; E, U = 'boys_16_19_employed_thousands', 'boys_unemployed_thousands'
    for r in tsv('historical_statistics_boys_labor_force.tsv'):
        y, lf = int(r['year']), float(r['boys_16_19_total_labor_force_thousands_with_armed_forces']); soldiers = lf - R[y][E] - R[y][U]
        s[y] = 100 * R[y][E] / (lf / float(r['participation_rate_percent']) * 100 - soldiers), 'soldiers taken out'
    both = lambda y: (R[y][E] + R[y]['girls_16_19_employed_thousands']) / R[y]['both_sexes_employed_percent_of_population'] * 100
    for y in A:
        if 1970 < y < 1994: s[y] = from_rate(y), 'printed rate'
    share = {y: R[y][E] / s[y][0] * 100 / both(y) for y in s if y >= 1970}; share[1994] = mean(months('boys', '16 to 19', 1994), 'people_thousands_final_weight') / both(1994)
    k = sorted(share)
    for y in range(1971, 1994):
        if y not in s:
            a, b = max(q for q in k if q < y), min(q for q in k if q > y); w = share[a] + (share[b] - share[a]) * (y - a) / (b - a); s[y] = 100 * R[y][E] / (both(y) * w), "boys' part of all teenagers between two printed years"
    for y in range(1994, 2027):
        m = months('boys', '16 to 19', y)
        if y < 1998: s[y] = 100 * R[y][E] / mean(m, 'people_thousands_final_weight'), 'printed count over the survey file'
        else: s[y] = 100 * mean(m, 'employed_thousands_composite_weight') / mean(m, 'people_thousands_composite_weight'), 'survey files'
    return dict(sorted(s.items()))
def girls(y): m = months('girls', '16 to 19', y); return 100 * mean(m, 'employed_thousands_composite_weight') / mean(m, 'people_thousands_composite_weight')
def july(): return {int(r['year']): 100 * float(r['employed_thousands_final_weight']) / float(r['people_thousands_final_weight']) for r in months('boys', '16 and 17') if r['month'] == '7'}
def school(y): return {r['school']: (float(r['boys_16_19_thousands_final_weight']), float(r['employed_thousands_final_weight'])) for r in tsv('october_survey_boys_by_school_our_count.tsv') if int(r['year']) == y}
def school_part(a=1994, b=2026):
    """percent in October of year a and b, and a year a in which as many boys are in school as in year b"""
    A, B = school(a), school(b); t = lambda d, k: sum(v[k] for v in d.values()); return 100 * t(A, 1) / t(A, 0), 100 * t(B, 1) / t(B, 0), sum(B[k][0] / t(B, 0) * 100 * A[k][1] / A[k][0] for k in A)
def tables():
    out = {'1_boys_16_to_19_with_a_job_1950_2026.tsv': [['year', 'percent', 'how_counted']] + [[y, f'{p:.1f}', h] for y, (p, h) in series().items()]}
    out['2_july_boys_16_and_17_with_a_job_1994_2026.tsv'] = [['july_of_year', 'percent']] + [[y, f'{p:.1f}'] for y, p in july().items()]
    out['3_high_school_students_with_a_job_1970_2022.tsv'] = [['october_of_year', 'boys_percent', 'girls_percent']] + [[r['october_of_year'], r['boys_percent_employed'], r['girls_percent_employed']] for r in tsv('digest_high_school_students_at_work.tsv')]
    a, b, c = school_part(); out['4_does_school_explain_it_october.tsv'] = [['what', 'percent']] + [['October 1994', f'{a:.1f}'], ['October 2026', f'{b:.1f}'], ['1994 with as many boys in school as in 2026', f'{c:.1f}']]
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in out.items()}
def check():
    bad = []
    def ok(what, got, want): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x, True)
    S = series(); s = {y: p for y, (p, _) in S.items()}; R = report(); J = july(); D = {int(r['october_of_year']): r for r in tsv('digest_high_school_students_at_work.tsv')}
    ok('boys 16 to 19 with a job, 1979', round(s[1979], 1), 51.7); ok('boys 16 to 19 with a job, January to November 2026', round(s[2026], 1), 29.8); ok('boys 16 to 19 with a job, 2025 without October', round(s[2025], 1), 30.3)
    ok('years from 1950 to 2026', len(s), 77); ok('boys at work 1979, thousands', R[1979]['boys_16_19_employed_thousands'], 4300.0)
    m = months('boys', '16 to 19', 2026); ok('boys at work 2026, million', round(mean(m, 'employed_thousands_composite_weight') / 1000, 2), 2.66); ok('boys 16 to 19 in 2026, million', round(mean(m, 'people_thousands_composite_weight') / 1000, 1), 8.9)
    ok('more boys at work at the share of 1979, million', round((s[1979] - s[2026]) / 100 * mean(m, 'people_thousands_composite_weight') / 1000, 1), 2.0)
    ok('lowest year before 2002', min((round(p, 1), y) for y, p in s.items() if y < 2002), (42.0, 1992)); ok('lowest year of all', min((round(p, 1), y) for y, p in s.items()), (24.6, 2011))
    ok('1960, 1965, 1970 agree with the printed civilian rate within 0.3 points', all(abs(s[y] - from_rate(y)) < .3 for y in (1960, 1965, 1970)), True)
    ok('our 2010 and 2012 counts of boys at work are the printed ones within 2 thousand', all(abs(mean(months('boys', '16 to 19', y), 'employed_thousands_composite_weight') - R[y]['boys_16_19_employed_thousands']) < 2 for y in (2010, 2012)), True)
    ok('girls 1979 and 2026', (round(from_rate(1979, 'girls'), 1), round(girls(2026), 1)), (45.3, 32.1)); ok('girls ahead of boys in every year since 2001', all(girls(y) > s[y] for y in range(2001, 2027)), True)
    ok('July, boys 16 and 17, 1994 and 2026', (round(J[1994]), round(J[2026])), (48, 24)); ok('high school boys, October 1980 and 2022', (D[1980]['boys_percent_employed'], D[2022]['boys_percent_employed']), ('36.9', '22.0'))
    a, b, c = school_part(); ok('October 1994, 2026, and 1994 with the schooling of 2026', (round(a, 1), round(b, 1), round(c, 1)), (43.9, 30.8, 44.3))
    c = {x: [sum(int(r[k]) for r in tsv('american_community_survey_2025_b14005.tsv') if r['sex'] == x) for k in ('people_16_to_19', 'employed')] for x in ('boys', 'girls')}; ok('second survey, 2025, boys and girls', tuple(round(100 * c[x][1] / c[x][0], 1) for x in c), (32.7, 34.7))
    ok('down in every year since 2022', all(s[y] < s[y - 1] for y in range(2023, 2027)) and round(s[2022]) == 32, True)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
