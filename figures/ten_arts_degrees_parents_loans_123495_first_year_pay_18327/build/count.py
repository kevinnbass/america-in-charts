#!/usr/bin/env python3
"""Parents' federal loans beside the graduates' first-year pay: makes the tables from the official rows in sources/ (Python 3 alone).
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables, the page and the numbers of the cards; exit 1 on any difference"""
import csv, hashlib, os, sys
from fractions import Fraction
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FILE = f'{ROOT}/sources/scorecard_6340_pairs.tsv'
with open(FILE, encoding='utf-8') as f: ROWS = list(csv.DictReader(f, delimiter='\t'))
loan = lambda r: int(r['DEBT_ALL_PP_EVAL_MDN']); pay = lambda r: int(r['EARN_MDN_1YR']); times = lambda r: Fraction(loan(r), pay(r)); key = lambda r: (r['OPEID6'], r['CIPCODE'], r['CREDLEV'])
BA = sorted((r for r in ROWS if r['CREDLEV'] == '3'), key=lambda r: (-times(r), key(r)))
TOP, LOW = BA[:10], BA[::-1][:10]
STEPS = [('less than half', 0, .5), ('half to one', .5, 1), ('1 to 2 times', 1, 2), ('2 to 3 times', 2, 3), ('3 to 4 times', 3, 4), ('over 4 times', 4, 99)]
def steps():
    """programs by parents' median loan divided by first-year pay; a program exactly at a border would count in the lower step"""
    return [(n, sum(lo < times(r) <= hi for r in BA)) for n, lo, hi in STEPS]
SVA = sorted((r for r in ROWS if r['OPEID6'] == '007468' and r['CREDLEV'] == '3'), key=lambda r: -times(r))      # School of Visual Arts, bachelor's: CARD__v2.png
ON_CARD = {'1003': 'Graphic communications', '5004': 'Design', '5006': 'Film and photography', '1108': 'Computer software and media'}
SHORT = {'Registered Nursing, Nursing Administration, Nursing Research and Clinical Nursing': 'Registered Nursing and related', 'Allied Health Diagnostic, Intervention, and Treatment Professions': 'Allied Health Diagnostic and Treatment'}
def line(i, r): return [i, r['INSTNM'], SHORT.get(r['CIPDESC'], r['CIPDESC']), r['CONTROL'], loan(r), r['DEBT_ALL_PP_EVAL_N'], pay(r), r['EARN_COUNT_WNE_1YR'], f'{float(times(r)):.2f}', r['EARN_MDN_7YR']]
HEAD = ['place', 'school', 'field', 'kind_of_school', 'parents_median_loan', 'graduates_with_a_parent_loan', 'median_first_year_pay', 'graduates_at_work', 'loan_divided_by_pay', 'median_pay_seven_years_out_earlier_graduates']
def tables():
    T = {'1_ten_highest_bachelors.tsv': [HEAD] + [line(i, r) for i, r in enumerate(TOP, 1)],
         '2_ten_lowest_bachelors.tsv': [HEAD] + [line(i, r) for i, r in enumerate(LOW, 1)],
         '3_bachelors_programs_by_loan_divided_by_pay.tsv': [['parents_loan_against_first_year_pay', 'programs']] + [list(x) for x in steps()] + [['all', len(BA)]],
         '4_school_of_visual_arts_four_degrees.tsv': [['field_on_the_card', 'field', *HEAD[4:]]] + [[ON_CARD[r['CIPCODE']], r['CIPDESC'], *line(0, r)[4:]] for r in SVA]}
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in T.items()}
def page_rows():
    num = lambda x, d='': d + f'{int(x):,}' if x.isdigit() else 'not published'
    g = lambda rows: [f'| {i} | {r["INSTNM"]} | {SHORT.get(r["CIPDESC"], r["CIPDESC"])} | ${loan(r):,} | {num(r["DEBT_ALL_PP_EVAL_N"])} | ${pay(r):,} | {num(r["EARN_COUNT_WNE_1YR"])} | {float(times(r)):.2f} | {num(r["EARN_MDN_7YR"], "$")} |' for i, r in enumerate(rows, 1)]
    four = [f'| {ON_CARD[r["CIPCODE"]]} | ${loan(r):,} | {num(r["DEBT_ALL_PP_EVAL_N"])} | ${pay(r):,} | {num(r["EARN_COUNT_WNE_1YR"])} | {float(times(r)):.2f} | {num(r["EARN_MDN_7YR"], "$")} |' for r in SVA]
    return four + g(TOP) + [f'| {n} | {c:,} |' for n, c in steps()] + g(LOW)
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    with open(f'{ROOT}/sources.tsv', encoding='utf-8') as f: pin = {r['file_here']: r['sha256_of_the_file_here'] for r in csv.DictReader(f, delimiter='\t')}
    for n in sorted(set(pin)):
        with open(f'{ROOT}/sources/{n}', 'rb') as f: ok('rows here unchanged: ' + n, hashlib.sha256(f.read()).hexdigest() == pin[n])
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    with open(f'{ROOT}/README.md', encoding='utf-8') as f: page = f.read().splitlines()
    ok('rows of the tables on the page', [l for l in page if l.startswith('| ') and not l.startswith(('| Place', '| Degree', "| Parents'"))] == page_rows())
    ok('each program once', len({key(r) for r in ROWS}), 6340)
    ok('bachelor programs, and those with the loan above the pay', [len(BA), sum(loan(r) > pay(r) for r in BA)], [5536, 1281])
    ok('all programs, loan above pay', sum(loan(r) > pay(r) for r in ROWS), 1307)
    ok('the ten highest bachelor degrees are the ten highest of all', [key(r) for r in sorted(ROWS, key=lambda r: (-times(r), key(r)))[:10]] == [key(r) for r in TOP])
    ok('first place', [TOP[0]['INSTNM'], loan(TOP[0]), pay(TOP[0]), TOP[0]['EARN_MDN_7YR'], TOP[0]['CONTROL']], ['School of Visual Arts', 123495, 18327, '37507', 'Private, for-profit'])
    ok('each of the ten above four times', min(times(r) for r in TOP) > 4)
    ok('the ten: arts and graphic fields, private schools', all(r['CIPCODE'][:2] == '50' or r['CIPCODE'] == '1003' for r in TOP) and all(r['CONTROL'].startswith('Private') for r in TOP))
    ok('schools among the ten', len({r['OPEID6'] for r in TOP}), 7)
    ok('Florida, computer science, in the ten lowest', [(loan(r), pay(r)) for r in LOW if r['INSTNM'] == 'University of Florida'], [(10631, 92820)])
    ok('steps add up', [sum(c for _, c in steps()), sum(c for _, c in steps()[2:])], [5536, 1281])
    ok('above three and above four times', [sum(times(r) > n for r in BA) for n in (3, 4)], [44, 19])
    big = [r for r in BA if all(r[c].isdigit() and int(r[c]) >= 100 for c in ('DEBT_ALL_PP_EVAL_N', 'EARN_COUNT_WNE_1YR'))]; ok('first place with 100 graduates and more in both groups', big[0]['INSTNM'] + ', ' + big[0]['CIPDESC'], 'American Musical and Dramatic Academy, Drama/Theatre Arts and Stagecraft')
    with open(f'{ROOT}/sources/school_of_visual_arts_bachelors_fields.tsv', encoding='utf-8') as f: seven = list(csv.DictReader(f, delimiter='\t'))
    both = [r for r in seven if r['DEBT_ALL_PP_EVAL_MDN'].isdigit() and r['EARN_MDN_1YR'].isdigit()]; cols = ('CIPCODE', 'DEBT_ALL_PP_EVAL_MDN', 'DEBT_ALL_PP_EVAL_N', 'debt_file_row', 'EARN_MDN_1YR', 'EARN_COUNT_WNE_1YR', 'earnings_file_row')
    ok('School of Visual Arts: bachelor fields, and those with both medians', [len(seven), len(both)], [7, 4])
    ok('School of Visual Arts: the four are the same rows in both files here', sorted(tuple(r[c] for c in cols) for r in both) == sorted(tuple(r[c] for c in cols) for r in SVA))
    ok('School of Visual Arts: loan above pay', sum(loan(r) > pay(r) for r in SVA), 4)
    ok('School of Visual Arts: newest loan above the same pay', sum(int(r['newest_DEBT_ALL_PP_EVAL_MDN']) > int(r['EARN_MDN_1YR']) for r in both), 4)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
    if '--rows' in sys.argv: print('\n'.join(page_rows()))
