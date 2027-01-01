#!/usr/bin/env python3
"""Pending immigration court cases: makes the tables from the official files in sources/ and checks every number of the page and the cards.
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables and with the printed numbers; exit 1 on any difference
Needs Python 3 and nothing else."""
import csv, os, sys, zipfile
from xml.etree import ElementTree as ET
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def book(name):
    """rows of an official workbook that begin with a fiscal year: {year: [numbers]}"""
    with zipfile.ZipFile(f'{ROOT}/sources/icsfy1823_{name}.xlsx') as z: root = ET.fromstring(z.read('xl/worksheets/sheet1.xml'))
    out = {}
    for row in root.findall('.//{*}row'):
        v = [c.findtext('{*}v') for c in row.findall('{*}c') if c.get('t') != 's' and c.findtext('{*}v') is not None]
        if v and v[0].isdigit() and 2000 <= int(v[0]) <= 2030: out[int(v[0])] = [int(x) for x in v[1:]]
    return out
def tsv(n):
    with open(f'{ROOT}/sources/{n}', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t'))
ALL, JUDGES, DAYS = book('t01'), book('t03'), book('at04')
PENDING, IN, DONE = ({y: r[i] for y, r in ALL.items()} for i in (8, 0, 4))
PEOPLE = {int(q['year']): int(q['residents']) for q in tsv('census_residents_july.tsv')}
def tables():
    T = {'1_pending_cases_every_year.tsv': [['fiscal_year', 'pending_at_the_end_of_the_year', 'change_from_the_year_before', 'pending_first_notice_to_appear', 'pending_later_notice_to_appear', 'pending_other_case_types']] + [[y, r[8], r[8] - PENDING[y - 1] if y - 1 in PENDING else '', *r[9:12]] for y, r in sorted(ALL.items())],
         '2_received_and_completed_every_year.tsv': [['fiscal_year', 'received', 'completed', 'received_minus_completed', 'change_in_pending_cases', 'difference_the_table_leaves_open']] + [[y, IN[y], DONE[y], IN[y] - DONE[y]] + ([PENDING[y] - PENDING[y - 1], IN[y] - DONE[y] - PENDING[y] + PENDING[y - 1]] if y - 1 in PENDING else ['', '']) for y in sorted(ALL)],
         '3_judges_notice_to_appear_cases_only.tsv': [['fiscal_year', 'judges_with_5_or_more_completed_cases', 'completed_cases', 'completed_per_judge', 'pending_cases', 'pending_per_judge', 'median_days_to_completion_not_detained_first_cases']] + [[y, r[0], r[3], r[4], r[5], r[6], DAYS[y][2]] for y, r in sorted(JUDGES.items())],
         '4_pending_cases_per_million_residents.tsv': [['year', 'pending_cases', 'residents_in_july', 'pending_per_million_residents']] + [[y, PENDING[y], n, f'{PENDING[y] / n * 1e6:.0f}'] for y, n in sorted(PEOPLE.items())]}
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in T.items()}
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    ys = list(range(2008, 2024)); ok('every year from 2008 to 2023 is there', sorted(ALL) == ys)
    ok('the parts add up to the total, every year, received, completed and pending', all(r[i] == sum(r[i + 1:i + 4]) for r in ALL.values() for i in (0, 4, 8)))
    ok('pending, every year', [PENDING[y] for y in ys], [187357, 225267, 264271, 299703, 329261, 358215, 432437, 461760, 521664, 654484, 799159, 1096237, 1267494, 1416291, 1800947, 2479600])
    ok('times as many, 2008 to 2023 and 2018 to 2023', [f'{PENDING[2023] / PENDING[y]:.2f}' for y in (2008, 2018)], ['13.23', '3.10'])
    step = {y: PENDING[y] - PENDING[y - 1] for y in ys[1:]}; ok('yearly steps up', sum(v > 0 for v in step.values()), 15); ok('largest step', max((v, y) for y, v in step.items()), (678653, 2023))
    ok('received and completed, 2008 and 2023', [IN[2008], DONE[2008], IN[2023], DONE[2023]], [250723, 229998, 1280145, 564481])
    ok('times as many received and completed', [f'{d[2023] / d[2008]:.1f}' for d in (IN, DONE)], ['5.1', '2.5']); ok('years in which more came in than was completed', sum(IN[y] > DONE[y] for y in ys), 16)
    ok('2023: left open by the table', IN[2023] - DONE[2023] - step[2023], 37011)
    left = {y: IN[y] - DONE[y] - step[y] for y in step}; ok('left open, smallest and largest', [min((v, y) for y, v in left.items()), max((v, y) for y, v in left.items())], [(3727, 2020), (53639, 2016)])
    ok('fewest received, fewest completed', [min((v, y) for y, v in d.items()) for d in (IN, DONE)], [(220974, 2013), (126897, 2021)]); ok('Notice to Appear cases, pending, 2008 and 2023', [ALL[y][9] + ALL[y][10] for y in (2008, 2023)], [186104, 2459798]); ok('their share in 2023, percent', round(100 * (ALL[2023][9] + ALL[2023][10]) / PENDING[2023]), 99)
    ok('the same cases in the table of judges', all(JUDGES[y][5] == ALL[y][9] + ALL[y][10] and JUDGES[y][3] == ALL[y][5] + ALL[y][6] for y in JUDGES)); ok('per judge as printed', all(int(r[i - 1] / r[0] + .5) == r[i] for r in JUDGES.values() for i in (2, 4, 6)))
    ok('judges, completed per judge, pending per judge', [[JUDGES[y][i] for i in (0, 4, 6)] for y in (2018, 2023)], [[478, 400, 1652], [748, 697, 3289]]); ok('more judges, more pending cases, 2018 to 2023, percent', [round(100 * JUDGES[2023][i] / JUDGES[2018][i] - 100) for i in (0, 5)], [56, 211])
    ok('median days, people not detained', [DAYS[y][2] for y in sorted(DAYS)], [615, 510, 361, 1126, 1099, 979])
    ok('median days, detained, 2023', DAYS[2023][0], 46); ok('times as many per resident', f'{PENDING[2023] / PEOPLE[2023] / PENDING[2008] * PEOPLE[2008]:.1f}', '12.0'); ok('per million residents', [f'{PENDING[y] / PEOPLE[y] * 1e6:.0f}' for y in (2008, 2023)], ['616', '7363']); ok('residents, more in percent', f'{100 * PEOPLE[2023] / PEOPLE[2008] - 100:.1f}', '10.7')
    ok('TRAC, October 2026', [int(q['cases']) for q in tsv('trac_october_2026.tsv')], [2979301, 45888, 97874])
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
