#!/usr/bin/env python3
"""Seven official mistakes with a number, a code or a unit, and the two deadlines (Python 3 alone).
  python3 build/count.py           writes tables/*.tsv from sources/passages.tsv
  python3 build/count.py --check   makes them again, compares them with the tables and the page; exit 1 on any difference"""
import csv, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
with open(f'{ROOT}/sources/passages.tsv', encoding='utf-8') as f: Q = {r['id']: r for r in csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE)}
def num(i): return [float(x.replace(',', '')) for x in re.findall(r'\d[\d,]*(?:\.\d+)?', Q[i]['passage'])]
def d(x): return f'${x:,.2f}' if x != int(x) else f'${int(x):,}'
H1R, H1W, H1S = num('hospital_1')
H2R, H2W, H2S = num('hospital_2')[:3]
HS = num('hospitals_sum')[0]; HT = num('hrsa_table')
N24, N23 = num('irs_notices')[1], num('irs_notices')[2]
CHECK, OWED = num('refund')[2], num('refund')[4]
BACK, KEPT = num('refund_kept'); JUDG = num('refund_judgment')[0]
PAID, DUE, OVER = num('medicare_code')[-3:]
TYPED, ROUND, READ = [x for x in num('student_form') if x > 100]
RERUN = num('student_count')[2]; DEV, OPS, COST = num('orbiter_cost')
def tables():
    m = [['year', 'office', 'as_it_should_have_been', 'as_it_was_taken', 'what_it_came_to', 'paper', 'page'],
      ['2020 to 2023', 'Health Resources and Services Administration, hospital 1', d(H1R), d(H1W), d(H1S) + ' potential overpayment', Q['hospital_1']['paper'], '12'],
      ['2020 to 2023', 'Health Resources and Services Administration, hospital 2', d(H2R), d(H2W), d(H2S) + ' potential overpayment', Q['hospital_2']['paper'], '12'],
      ['2017', 'Internal Revenue Service', d(OWED), d(CHECK), d(KEPT) + ' not returned; judgment of ' + d(JUDG) + ' with interest', Q['refund']['paper'] + '; ' + Q['refund_judgment']['paper'], '4; 8'],
      ['2009 to 2012', 'Medicare, paid by its contractor', 'C9272', 'C9274', d(PAID) + ' paid instead of ' + d(DUE), Q['medicare_code']['paper'], '6'],
      ['2014', 'Department of Education', d(TYPED), d(READ), f'{int(RERUN):,} applications run again', Q['student_form']['paper'] + '; ' + Q['student_count']['paper'], ''],
      ['1999', 'NASA', 'newton-seconds', 'pound-seconds', f'${COST} million for the orbiter and a lander, without launch vehicles', Q['orbiter_unit']['paper'] + '; ' + Q['orbiter_cost']['paper'], '6; 6']]
    i = [['returns_of', 'math_error_notices_in_fiscal_year_2025'], ['tax year 2024', int(N24)], ['tax year 2023 and earlier', int(N23)], ['together', int(N24 + N23)]]
    h = [['two_hospitals_in_the_agencys_own_table', 'dollars'], ["as the auditors calculated it", HT[0]], ["after the agency's corrections for errors and rounding", HT[1]], ['after offsets and returns', HT[2]]]
    return {'mistakes.tsv': m, 'irs_notices.tsv': i, 'hrsa_answer.tsv': h}
def text(t): return '\n'.join('\t'.join(map(str, r)) for r in t) + '\n'
def check():
    bad = []
    def ok(w, g): print('OK ' if g else 'BAD', w); g or bad.append(w)
    for n, t in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == text(t))
    with open(f'{ROOT}/README.md', encoding='utf-8') as f: page = f.read()
    ok('hospital 1: the two numbers differ by three zeros', H1W * 1000 == H1R)
    ok('hospital 2: the two numbers differ by $800,000,000', H2R - H2W == 8e8)
    ok('the two potential overpayments make the sum of the report', H1S + H2S == HS)
    ok("the agency's three columns are the same", HT[0] == HT[1] == HT[2] and int(HT[0]) == HS)
    ok('the notices make 1,440,328', N24 + N23 == 1440328)
    ok('check less refund less returned makes what was kept', abs(CHECK - OWED - BACK - KEPT) < .005)
    ok('paid less due makes the overpayment on the drug', PAID - DUE == OVER)
    ok('development and operations make the cost of the two spacecraft', abs(DEV + OPS - COST) < .05)
    for x in (H1R, H1W, H1S, H2R, H2W, H2S, HS, HT[0], OWED, CHECK, BACK, KEPT, JUDG, PAID, DUE, TYPED, READ): ok(d(x) + ' on the page', d(x) in page)
    for x in (N24, N23, N24 + N23, RERUN): ok(f'{int(x):,} on the page', f'{int(x):,}' in page)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    for n, t in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(text(t))
