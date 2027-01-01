#!/usr/bin/env python3
"""Asylum cases at the immigration service: makes the tables from the official files in sources/ and checks every number of the page and the cards.
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables and with the printed numbers; exit 1 on any difference
Needs Python 3 and nothing else."""
import csv, os, re, sys, zipfile
from xml.etree import ElementTree as ET
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
COLS = ['Cases Filed', 'Cases Granted1', 'Cases Denied1', 'Cases Referred to Immigration Judge1', 'Cases Closed1', 'Cases Pending as of January 31, 2025']
def workload():
    """the Total row of Homeland Security's workbook, by fiscal year, with its own column heads checked: {year: [six numbers]}"""
    with zipfile.ZipFile(f'{ROOT}/sources/asylum_workload_fy2014_fy2024.xlsx') as z:
        ss = [''.join(t.text or '' for t in s.iter() if t.tag.endswith('}t')) for s in ET.fromstring(z.read('xl/sharedStrings.xml'))]; sheet = ET.fromstring(z.read('xl/worksheets/sheet1.xml'))
    rows = [[ss[int(c.find('{*}v').text)] if c.get('t') == 's' else c.find('{*}v').text for c in r if c.find('{*}v') is not None] for r in sheet.iter('{http://schemas.openxmlformats.org/spreadsheetml/2006/main}row')]
    years, heads, total = [int(y) for y in rows[1]], rows[2], next(r for r in rows if r[0] == 'Total')
    assert heads == COLS * len(years) and len(total) == 1 + 6 * len(years), 'the columns have changed'
    return {y: [int(x) for x in total[1 + 6 * i:7 + 6 * i]] for i, y in enumerate(years)}
def tsv(n):
    with open(f'{ROOT}/sources/{n}', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
W = workload(); YEARS = sorted(W); FILED = {y: W[y][0] for y in YEARS}; DONE = {y: sum(W[y][1:5]) for y in YEARS}; WAIT = {y: W[y][5] for y in YEARS}
NOW = {q['what']: int(q['value']) for q in tsv('uscis_form_i589_fiscal_2026.tsv')}
def tables():
    T = {'1_cases_filed_and_still_pending.tsv': [['fiscal_year_filed', 'cases_filed', 'still_pending_january_31_2025', 'percent_still_pending']] + [[y, FILED[y], WAIT[y], f'{100 * WAIT[y] / FILED[y]:.1f}'] for y in YEARS] + [['all', sum(FILED.values()), sum(WAIT.values()), f'{100 * sum(WAIT.values()) / sum(FILED.values()):.1f}']],
         '2_cases_filed_and_finished.tsv': [['fiscal_year', 'filed', 'finished', 'granted', 'denied', 'referred_to_a_judge', 'closed', 'filed_minus_finished']] + [[y, FILED[y], DONE[y], *W[y][1:5], FILED[y] - DONE[y]] for y in YEARS],
         '3_fiscal_2026.tsv': [['what', 'applications']] + [[k, v] for k, v in NOW.items()]}
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in T.items()}
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    ok('every fiscal year from 2014 to 2024', YEARS, list(range(2014, 2025)))
    ok('filed', [FILED[y] for y in YEARS], [56920, 83410, 116110, 141770, 107810, 100250, 97910, 64980, 245230, 461120, 420590])
    ok('still pending', [WAIT[y] for y in YEARS], [3260, 15520, 50920, 75370, 43720, 45840, 68120, 44990, 188710, 359410, 372950])
    ok('finished', [DONE[y] for y in YEARS], [27080, 35400, 28020, 45140, 73400, 70650, 51660, 36250, 37370, 48740, 129090])
    ok('all filed, all pending, percent', [sum(FILED.values()), sum(WAIT.values()), f'{100 * sum(WAIT.values()) / sum(FILED.values()):.1f}'], [1896100, 1268810, '66.9'])
    ok('years in which fewer were finished than filed', sum(DONE[y] < FILED[y] for y in YEARS), 11)
    ok('pending and filed before October 2023', sum(v for y, v in WAIT.items() if y < 2024), 895860); ok('share of the pending ones filed in 2023 and 2024, percent', round(100 * (WAIT[2023] + WAIT[2024]) / sum(WAIT.values())), 58)
    ok('closed in 2024 and their share of the finished, percent', [W[2024][4], round(100 * W[2024][4] / DONE[2024])], [105200, 81])
    ok('fiscal 2026', list(NOW.values()), [120194, 8021, 51585, 212952, 1360220])
    net = NOW['completed in fiscal 2026'] - NOW['received in fiscal 2026']; ok('finished minus new, 2026, and years to empty the line at that pace', [net, f"{NOW['pending on September 30, 2026'] / net:.1f}"], [92758, '14.7'])
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
