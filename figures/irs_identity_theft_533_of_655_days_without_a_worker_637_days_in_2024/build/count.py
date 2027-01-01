#!/usr/bin/env python3
"""IRS identity theft cases: takes every number out of the passages in sources/passages.tsv (Python 3 alone).
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables, the page and the cards' numbers; exit 1 on any difference"""
import csv, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
with open(f'{ROOT}/sources/passages.tsv', encoding='utf-8') as f: W = {r['key']: r['words'] for r in csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE)}
def num(key, pattern):
    m = re.findall(pattern, W[key]); assert len(m) == 1, (key, pattern, m); return int(m[0].replace(',', ''))
GOAL = num('goal', r'within (\d+) calendar days'); CASES = num('sample', r'sample of (\d+) IDT'); MADE = num('sample', r'Only (\d+) of the cases'); TOTAL = num('sample', r'time was (\d+) calendar'); WAIT = num('sample', r'average (\d+) of the'); AFTER = TOTAL - WAIT
REPORTED, FOUND = num('sample', r'\((\d+) IDT 1'), num('sample', r'and (\d+) IDT 3')
ALL24 = num('all2024', r'at (\d+) days to reach'); PRIOR = num('response', r'fell to (\d+) days'); ALL26 = num('response', r'average of (\d+) days through June'); MANUAL = num('manual', r'(\d+) days'); PAGE = num('page550', r'us (\d+) days')
def years():
    d = {int(y): int(n) for y, n in re.findall(r'FY (\d{4}) (\d+) days', W['years'])}
    assert d[2023] == num('y2025', r'In 2023, it took an average of (\d+) days') and d[2024] == num('y2025', r'average of (\d+) days, but')
    d[2025] = num('y2025', r'declined to (\d+) days'); a = [int(x) for x in re.findall(r'(\d+) days', W['y2026'])]; assert a[:2] == [d[2024], d[2025]]; d[2026] = a[2]; return d
Y = years()
def flow():
    r, c, e = ([int(x.replace(',', '')) for x in re.findall(r'\d+,\d+', W[k])] for k in ('receipts', 'closures', 'ending')); assert len(r) == len(c) == len(e) == 6; return list(zip(range(2020, 2026), r, c, e))
def tables():
    T = {'1_where_the_days_went_114_cases.tsv': [['part', 'days_on_average', 'share_percent'], ['waiting_for_a_worker', WAIT, round(100 * WAIT / TOTAL)], ['after_a_worker_was_assigned', AFTER, round(100 * AFTER / TOTAL)], ['total', TOTAL, 100], ['goal_of_the_irs', GOAL, '']],
         '2_average_days_by_fiscal_year.tsv': [['fiscal_year', 'days', 'note']] + [[y, d, 'through April 2026' if y == 2026 else 'without cases that have a compliance issue; all cases: %d' % ALL24 if y == 2024 else ''] for y, d in Y.items()],
         '3_what_the_irs_said_in_2026.tsv': [['paper', 'days', 'for_which_cases'], ['letter_of_2026_08_21', PRIOR, 'prioritized: reported by the taxpayer, or a refund or credit waiting'], ['letter_of_2026_08_21', ALL26, 'all, fiscal 2026 through June'], ['manual_2026_10_01', MANUAL, 'average told to callers'], ['web_page_2026_11_17', PAGE, 'average told to victims']],
         '4_cases_in_and_out.tsv': [['fiscal_year', 'received', 'closed', 'open_at_the_end']] + [list(r) for r in flow()]}
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in T.items()}
def page_rows():
    return [f'| Waiting for a worker to be assigned | {WAIT} |', f'| After a worker was assigned | {AFTER} |', f'| From claim to closed case | {TOTAL} |', f'| Goal of the IRS | {GOAL} |'] + [f'| {y}{" (through April)" if y == 2026 else ""} | {d} |' for y, d in Y.items()] + [f'| {y} | {r:,} | {c:,} | {e:,} |' for y, r, c, e in flow()]
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    with open(f'{ROOT}/README.md', encoding='utf-8') as f: page = f.read()
    ok('rows of the tables on the page', [r for r in page_rows() if r not in page.splitlines()], [])
    ok('goal, total, wait, after', [GOAL, TOTAL, WAIT, AFTER], [120, 655, 533, 122]); ok('cases: all, reported, found by the IRS, inside the goal', [CASES, REPORTED, FOUND, MADE], [114, 82, 32, 4]); ok('the two groups make the sample', REPORTED + FOUND == CASES)
    ok('every year', list(Y.values()), [129, 279, 399, 556, 676, 630, 600]); ok('all cases in 2024', ALL24, 637); ok('2024 over 2020', round(Y[2024] / Y[2020], 1), 5.2)
    ok('the IRS in 2026: prioritized, all, manual, web page', [PRIOR, ALL26, MANUAL, PAGE], [201, 580, 580, 550]); ok('the letter says 379 days shorter', ALL26 - PRIOR == num('response', r'days - (\d+) days shorter'))
    f = flow(); ok('open at the end = open before + received - closed', [y[0] for x, y in zip(f, f[1:]) if x[3] + y[1] - y[2] != y[3]], [])
    return bad
if __name__ == '__main__':
    if '--check' in sys.argv: b = check(); print('not right:', b) if b else print('all right'); sys.exit(bool(b))
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
