#!/usr/bin/env python3
"""First immigration court cases by how they ended: makes the tables from sources/ and checks every number of the page and the cards.
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables and the printed numbers; exit 1 on any difference
Needs Python 3 and nothing else."""
import csv, os, sys, zipfile
from xml.etree import ElementTree as ET
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
YEARS = list(range(2018, 2024)); KINDS = ['total', 'relief', 'termination', 'removal', 'voluntary_departure', 'other']
def book():
    """the twelve rows of table 2 that hold six counts and six percentages: first cases, then later cases"""
    with zipfile.ZipFile(f'{ROOT}/sources/icsfy1823_t02.xlsx') as z: root = ET.fromstring(z.read('xl/worksheets/sheet1.xml'))
    rows = [[float(c.findtext('{*}v')) for c in r.findall('{*}c') if c.get('t') != 's' and c.findtext('{*}v') is not None] for r in root.findall('.//{*}row')]
    rows = [r for r in rows if len(r) == 12]; assert len(rows) == 12
    pick = lambda R, k: {y: {n: R[i][2 * j + k] for i, n in enumerate(KINDS)} for j, y in enumerate(YEARS)}
    return pick(rows[:6], 0), pick(rows[:6], 1), pick(rows[6:], 0)
def tsv(n):
    with open(f'{ROOT}/sources/{n}', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
FIRST, PRINTED, LATER = book()
AFTER = {int(q['fiscal_year']): q for q in tsv('later_years.tsv')}
NONOTICE = {int(q['fiscal_year']): int(q['dismissed_no_notice_to_appear_filed']) for q in tsv('trac_no_notice_filed.tsv')}
pct = lambda a, b: 100 * a / b
SHARE = {y: pct(FIRST[y]['termination'], FIRST[y]['total']) for y in YEARS}
SHARE.update({y: float(AFTER[y]['percent_terminated_or_dismissed']) for y in (2024, 2025)})
SHARE[2026] = pct(int(AFTER[2026]['terminated_or_dismissed']), int(AFTER[2026]['initial_decisions']))
THREE = {n: sum(int(FIRST[y][n]) for y in (2021, 2022, 2023)) for n in KINDS}
WITHOUT = {y: pct(FIRST[y]['termination'] - NONOTICE[y], FIRST[y]['total'] - NONOTICE[y]) for y in YEARS}
def tables():
    SRC = {2024: 'Congressional Research Service', 2025: 'Congressional Research Service', 2026: "Immigration Analytics, copy of the courts' table"}
    T = {'1_share_terminated_every_year.tsv': [['fiscal_year', 'percent_of_first_cases_terminated', 'source']] + [[y, f'{SHARE[y]:.1f}' if y not in (2024, 2025) else f'{SHARE[y]:.0f}', SRC.get(y, 'Bureau of Justice Statistics, table 2')] for y in sorted(SHARE)],
         '2_how_first_cases_ended_2018_2023.tsv': [['fiscal_year'] + KINDS + ['percent_' + k for k in KINDS[1:]]] + [[y] + [int(FIRST[y][k]) for k in KINDS] + [f'{pct(FIRST[y][k], FIRST[y]["total"]):.1f}' for k in KINDS[1:]] for y in YEARS] + [['2021 to 2023'] + [THREE[k] for k in KINDS] + [f'{pct(THREE[k], THREE["total"]):.1f}' for k in KINDS[1:]]],
         '3_without_cases_where_no_notice_was_filed.tsv': [['fiscal_year', 'terminated', 'dismissed_no_notice_filed_TRAC', 'percent_terminated', 'percent_terminated_with_all_of_those_taken_out']] + [[y, int(FIRST[y]['termination']), NONOTICE[y], f'{SHARE[y]:.1f}', f'{WITHOUT[y]:.1f}'] for y in YEARS]}
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in T.items()}
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    ok('the kinds add up to the total, every year, first and later cases', all(D[y]['total'] == sum(D[y][k] for k in KINDS[1:]) for D in (FIRST, LATER) for y in YEARS))
    ok('the percentages as the Bureau prints them', all(abs(pct(FIRST[y][k], FIRST[y]['total']) - PRINTED[y][k]) < .051 for y in YEARS for k in KINDS[1:]))
    ok('terminated', [int(FIRST[y]['termination']) for y in YEARS], [18984, 20579, 19941, 42756, 139971, 207819])
    ok('completed', [int(FIRST[y]['total']) for y in YEARS], [179738, 258321, 218794, 100788, 291963, 494542])
    ok('removal orders', [int(FIRST[y]['removal']) for y in YEARS], [115687, 180622, 159588, 35612, 108180, 230997])
    ok('relief', [int(FIRST[y]['relief']) for y in YEARS], [22754, 30355, 23458, 17539, 36178, 45608])
    ok('voluntary departure', [int(FIRST[y]['voluntary_departure']) for y in YEARS], [21839, 26265, 15552, 4668, 5886, 8370])
    ok('share, every year', [f'{SHARE[y]:.1f}' for y in sorted(SHARE)], ['10.6', '8.0', '9.1', '42.4', '47.9', '42.0', '45.0', '27.0', '10.0']); ok('peak', max(SHARE, key=SHARE.get), 2022)
    ok('2021 to 2023 together', list(THREE.values()), [887293, 99325, 390546, 374789, 18924, 3709]); ok('their shares', [f'{pct(THREE[k], THREE["total"]):.1f}' for k in KINDS[1:]], ['11.2', '44.0', '42.2', '2.1', '0.4'])
    ok('removal orders and voluntary departures together', THREE['removal'] + THREE['voluntary_departure'], 393713)
    ok('terminated for each one that won relief', f'{THREE["termination"] / THREE["relief"]:.2f}', '3.93'); ok('times as many terminated, times as many removal orders, 2018 to 2023', [f'{FIRST[2023][k] / FIRST[2018][k]:.1f}' for k in ('termination', 'removal')], ['10.9', '2.0'])
    ok('first and later cases together, 2022', f'{pct(FIRST[2022]["termination"] + LATER[2022]["termination"], FIRST[2022]["total"] + LATER[2022]["total"]):.1f}', '49.1')
    ok('two publishers, the same share in 2023', [round(SHARE[2023]), int(AFTER[2023]['percent_terminated_or_dismissed'])], [42, 42])
    ok('no notice filed, 2021 to 2023', sum(NONOTICE[y] for y in (2021, 2022, 2023)), 182263); ok('with all of them taken out', [f'{WITHOUT[y]:.1f}' for y in YEARS], ['10.2', '5.0', '6.3', '13.4', '28.4', '32.6']); ok('2023 over 2018 then', f'{WITHOUT[2023] / WITHOUT[2018]:.1f}', '3.2')
    ok('their size against the terminations, percent', [round(pct(NONOTICE[y], FIRST[y]['termination'])) for y in (2021, 2022, 2023)], [79, 57, 33])
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
