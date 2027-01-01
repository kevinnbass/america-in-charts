#!/usr/bin/env python3
"""Boys' places on high school teams: makes the tables from sources/ and checks every number of the post.
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables and with the numbers in the post; exit 1 on any difference"""
import csv, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/sources/{n}', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t'))
N = {int(r['school_year'][:4]): (int(r['boys_places']), int(r['girls_places']), int(r['total_as_printed'])) for r in tsv('nfhs_totals_1971_2025.tsv')}
BOYS, GIRLS = {y: v[0] for y, v in N.items()}, {y: v[1] for y, v in N.items()}
ALL = {int(r['fall']): int(r['public_and_private']) for r in tsv('enrollment_grades_9_to_12_thousands.tsv') if r['public_and_private']}
PUB = {int(r['fall']): int(r['public']) for r in tsv('enrollment_grades_9_to_12_thousands.tsv')}
SEN = {int(r['year']): (float(r['boys_percent']), float(r['girls_percent'])) for r in tsv('seniors_in_sports_percent.tsv')}
CDC = {(int(r['year']), r['sex']): float(r['percent_on_at_least_one_team']) for r in tsv('cdc_survey_on_a_team_1999_2017.tsv')}
ASPEN = {(r['survey'][:10], r['year']): (int(r['boys_percent_low']), int(r['boys_percent_high'])) for r in tsv('aspen_2026_page_9.tsv')}
MISSING = [1974, 1976, 2019, 2020]
sy = lambda y: f'{y}-{(y + 1) % 100:02d}'
def tables():
    T = {'1_places_on_teams_1971_2025.tsv': [['school_year', 'boys_places', 'girls_places', 'boys_percent_of_places']] + [[sy(y), BOYS[y], GIRLS[y], f'{100 * BOYS[y] / (BOYS[y] + GIRLS[y]):.1f}'] for y in sorted(N)],
         '2_places_for_100_students_1971_2021.tsv': [['school_year', 'students_in_thousands_grades_9_to_12', 'boys_places_for_100_students', 'girls_places_for_100_students']] + [[sy(y), ALL[y], f'{BOYS[y] / ALL[y] / 10:.1f}', f'{GIRLS[y] / ALL[y] / 10:.1f}'] for y in sorted(N) if y in ALL],
         '3_seniors_who_took_part_in_sports.tsv': [['year', 'boys_percent', 'girls_percent']] + [[y, *SEN[y]] for y in SEN],
         '4_high_school_students_on_a_team_cdc_survey.tsv': [['year', 'boys_percent', 'girls_percent']] + [[y, CDC[y, 'boys'], CDC[y, 'girls']] for y in range(1999, 2018, 2)]}
    return {k: '\n'.join('\t'.join(map(str, x)) for x in v) + '\n' for k, v in T.items()}
def check():
    bad = []
    def ok(what, got, want): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x, True)
    b, g = BOYS, GIRLS
    ok('school years counted', sorted(b), [y for y in range(1971, 2026) if y not in MISSING])
    ok('boys, 1971-72 and 2025-26', (b[1971], b[2025]), (3666917, 4761095)); ok('highest year for boys', max(b, key=b.get), 2025); ok('highest year for girls', max(g, key=g.get), 2025)
    ok('girls, 1971-72 and 2025-26', (g[1971], g[2025]), (294015, 3654589)); ok('boys minus girls, 2025-26, in millions', round((b[2025] - g[2025]) / 1e6, 1), 1.1)
    ok('the fall: boys 1977-78 and 1983-84', (b[1977], b[1983]), (4367442, 3303599)); ok('1983-84 is the lowest year for boys', min(b, key=b.get), 1983)
    ok('the fall in percent: boys, girls', (round(100 - 100 * b[1983] / b[1977]), round(100 - 100 * g[1983] / g[1977])), (24, 16)); ok('fewer students, 1977 to 1983, in millions', round((ALL[1977] - ALL[1983]) / 1000, 1), 1.9)
    ok('first year above 1977-78', min(y for y in b if y > 1977 and b[y] > b[1977]), 2007)
    ok('1971 to 2024, percent: boys, public high schools', (round(100 * b[2024] / b[1971] - 100), round(100 * PUB[2024] / PUB[1971] - 100)), (29, 13))
    ok('senior boys who took part in sports', [SEN[y][0] for y in (1972, 1980, 1992, 2004)], [58.2, 64.0, 55.3, 50.6]); ok('senior girls, 1972 and 2004', (SEN[1972][1], SEN[2004][1]), (31.6, 38.2))
    ok('twelfth-grade boys on school teams, 2013 and since the pandemic', (ASPEN['Monitoring', '2013'], ASPEN['Monitoring', 'post-pandemic years']), ((65, 65), (53, 55)))
    ok('CDC survey, boys, 1999 and 2017; lowest and highest year', (CDC[1999, 'boys'], CDC[2017, 'boys'], min(v for k, v in CDC.items() if k[1] == 'boys'), max(v for k, v in CDC.items() if k[1] == 'boys')), (61.7, 59.7, 59.6, 64.0)); ok('CDC 2011, lake and Aspen agree', round(CDC[2011, 'boys']), ASPEN['Youth Risk', '2011'][0])
    ok('years in which boys plus girls is not the printed total', [sy(y) for y, v in N.items() if v[0] + v[1] != v[2]], ['2022-23'])
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
