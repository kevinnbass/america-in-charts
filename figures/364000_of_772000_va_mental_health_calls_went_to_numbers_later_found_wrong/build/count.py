#!/usr/bin/env python3
"""Calls to VA clinics at numbers later found wrong: makes the tables from sources/ and checks the numbers of the page and the cards.
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables and with the numbers in words; exit 1 on any difference"""
import csv, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/sources/{n}', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
num = lambda s: int(s.replace(',', ''))
T1 = {q['clinic']: {k: num(v) for k, v in q.items() if k != 'clinic'} for q in tsv('report_table_1.tsv')}
PAGE = {q['key']: q['words_of_the_report'] for q in tsv('report_passages.tsv')}
WORD = {'two': 2, 'four': 4, 'nine': 9}
CLINICS = [c for c in T1 if c != 'Total']
def share(c): return 100 * T1[c]['attempts_to_inaccurate_numbers'] / T1[c]['total_attempts']
def find(k, rx): return [WORD.get(x) or num(x) for x in re.search(rx, PAGE[k]).groups()]
TESTED, WRONG, WRONG_HIGH = find('tested', r'Of the (\d+) numbers tested, (\d+) .*?with (\d+) of')
IN_HIGH, N_HIGH, IN_LOW, N_LOW = find('groups', r'(\d+) from the (\d+) higher.*?and (\d+) from the (\w+) lower')
DIRECTORY, = find('directories', r'(\d+) were listed only'); WEB, BOTH = find('websites', r'Another (\w+) of.*?and (\w+) were')
CENTERS, GIVEN = find('corrected', r'the (\d+) facilities reviewed with the (\d+)'); FIXERS, FIXED = find('corrected', r'2026, (\d+) of these facilities reported (\d+)')
def tables():
    t = {'1_calls_to_numbers_later_found_wrong_by_clinic.tsv': [['clinic', 'calls_to_numbers_later_found_wrong', 'all_calls', 'percent', 'wrong_numbers', 'numbers_tested']] +
            [[c, r['attempts_to_inaccurate_numbers'], r['total_attempts'], f'{share(c):.1f}', r['inaccurate_numbers'], r['inaccurate_numbers'] + r['accurate_numbers']] for c, r in T1.items()],
         '2_where_the_78_wrong_numbers_were_listed.tsv': [['listed', 'wrong_numbers', 'percent']] +
            [[k, v, f'{100 * v / WRONG:.1f}'] for k, v in (("only in the operators' directories", DIRECTORY), ('only on public websites', WEB), ('in both', BOTH))],
         '3_wrong_numbers_by_kind_of_medical_center.tsv': [['medical_centers', 'how_many', 'numbers_tested', 'wrong_numbers', 'percent']] +
            [[k, n, a, b, f'{100 * b / a:.1f}'] for k, n, a, b in (('higher complaint rate', N_HIGH, IN_HIGH, WRONG_HIGH), ('lower complaint rate', N_LOW, IN_LOW, WRONG - WRONG_HIGH), ('all', CENTERS, TESTED, WRONG))]}
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in t.items()}
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    m, t = T1['Mental health'], T1['Total']
    ok('mental health: wrong, all, percent', (m['attempts_to_inaccurate_numbers'], m['total_attempts'], f'{share("Mental health"):.1f}'), (364000, 772000, '47.2'))
    ok('percents as the report prints them', [round(share(c)) for c in T1], [r['printed_percent'] for r in T1.values()])
    ok('shares of the six kinds of clinics', [round(share(c)) for c in CLINICS], [47, 16, 13, 9, 3, 2])
    ok('the six rows add up to the total of numbers', [sum(T1[c][k] for c in CLINICS) for k in ('accurate_numbers', 'inaccurate_numbers')], [t['accurate_numbers'], t['inaccurate_numbers']])
    ok('the six rows add up to the rounded total of calls', [round(sum(T1[c][k] for c in CLINICS), d) for k, d in (('attempts_to_inaccurate_numbers', -3), ('total_attempts', -5))], [t['attempts_to_inaccurate_numbers'], t['total_attempts']])
    ok('tested, wrong', (TESTED, WRONG), (t['accurate_numbers'] + t['inaccurate_numbers'], t['inaccurate_numbers'])); ok('wrong in the table and in words', (TESTED, WRONG), (219, 78))
    ok('mental health numbers tested and wrong', (m['accurate_numbers'] + m['inaccurate_numbers'], m['inaccurate_numbers']), (45, 19))
    ok('directories, websites, both', (DIRECTORY, WEB, BOTH), (67, 9, 2)); ok('they add up to all wrong numbers', DIRECTORY + WEB + BOTH, WRONG)
    ok('at least this many wrong mental health numbers were in directories', m['inaccurate_numbers'] - WEB, 10)
    ok('medical centers', (CENTERS, N_HIGH, N_LOW), (15, 11, 4)); ok('tested by group', IN_HIGH + IN_LOW, TESTED); ok('wrong by group', (WRONG_HIGH, WRONG - WRONG_HIGH), (73, 5))
    ok('handed over, reported corrected, by how many', (GIVEN, FIXED, FIXERS), (78, 43, 11))
    ok('mental health share of all calls to wrong numbers', f'{100 * m["attempts_to_inaccurate_numbers"] / t["attempts_to_inaccurate_numbers"]:.0f}', '64')
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
