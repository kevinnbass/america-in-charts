#!/usr/bin/env python3
"""One gene test, billing code 81408: takes the numbers out of the official passages in sources/ and writes the tables (Python 3 alone).
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables and the page; exit 1 on any difference"""
import csv, os, re, sys
sys.dont_write_bytecode = True
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def rows(n):
    with open(f'{ROOT}/sources/{n}', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
WORDS = {r['id']: r['words'] for r in rows('passages.tsv')}
def num(i, pattern): return int(re.search(pattern, WORDS[i])[1].replace(',', ''))
PEOPLE = num('people', r'to ([\d,]+) enrollees'); TESTS = num('tests', r'for ([\d,]+) genetic tests'); PRICE = num('price', r'was \$([\d,]+), which')
NO_TIE = num('relationship', r'81408, ([\d,]+) \(80 percent\)'); NO_VISIT = num('relationship', r'enrollees, ([\d,]+) had not visited')
TIE, SOME = PEOPLE - NO_TIE, NO_TIE - NO_VISIT
GROUPS = [('no_visit_in_the_year_before', NO_VISIT, 'printed, p. 8'), ('a_visit_in_the_year_but_fewer_than_two_in_six_months', SOME, 'worked out: 193,085 - 166,779'), ('two_or_more_visits_in_the_six_months_before', TIE, 'worked out: 239,944 - 193,085')]
share = lambda v: f'{100 * v / PEOPLE:.1f}'
PLAIN = {'I10': 'High blood pressure', 'Z803': 'Breast cancer in the family', 'Z853': 'Breast cancer in the past', 'Z800': 'Digestive cancer in the family', 'E7800': 'High cholesterol', 'Z1509': 'Genetic risk of another cancer', 'Z8546': 'Prostate cancer in the past', 'E785': 'High blood fats, unspecified', 'I429': 'Heart muscle disease', 'I2510': 'Narrowed heart arteries'}
DIAG = [(r['code'], PLAIN[r['code']], r['description'], float(r['percent_of_payments_printed']), int(r['total_payment_dollars_2018_2021'].replace(',', ''))) for r in rows('audit_p9_diagnoses.tsv')]
TOTAL = 888169038          # audit, p. 14, dollars paid for the code, 2018 to 2021 together
def tables():
    T = {'1_people_by_visits_to_the_ordering_provider.tsv': [['group', 'people', 'percent_of_people', 'where_from']] + [[a, b, share(b), c] for a, b, c in GROUPS] + [['all', PEOPLE, '100.0', 'printed, p. 14']],
         '2_main_diagnosis_share_of_payments.tsv': [['diagnosis_code', 'plain_words', 'official_description', 'percent_of_payments_2018_2021']] + [[a, b, c, p] for a, b, c, p, _ in DIAG]}
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in T.items()}
def page_rows():
    n = ('No visit in the year before the test', 'A visit in that year, but fewer than two in the six months before', 'Two or more visits in the six months before')
    return [f'| {l} | {b:,} | {share(b)}% |' for l, (_, b, _) in zip(n, GROUPS)] + [f'| All | {PEOPLE:,} | 100% |'] + [f'| {b} | {a} | {p}% |' for a, b, _, p, _ in DIAG]
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    with open(f'{ROOT}/README.md', encoding='utf-8') as f: page = f.read().splitlines()
    ok('rows of the two tables on the page', [l for l in page if re.match(r'\| .*\d%', l)] == page_rows())
    ok('people, tests, dollars a test', [PEOPLE, TESTS, PRICE], [239944, 450795, 2000])
    ok('no visit, a visit but fewer than two, two or more', [NO_VISIT, SOME, TIE], [166779, 26306, 46859])
    ok('the three groups make all people', NO_VISIT + SOME + TIE == PEOPLE)
    ok('shares, percent', [share(v) for v in (NO_VISIT, SOME, TIE)], ['69.5', '11.0', '19.5'])
    ok('no established relationship, the audit prints 80 percent', round(100 * NO_TIE / PEOPLE), 80)
    ok('ten diagnoses, percent as printed', [d[3] for d in DIAG], [24.3, 4.2, 4.1, 3.9, 2.6, 2.6, 2.1, 1.8, 1.7, 1.3])
    ok('diagnoses whose printed percent is not the rounded share of the printed dollars', [d[0] for d in DIAG if round(100 * d[4] / TOTAL, 1) != d[3]], ['Z800'])
    ok('the ten together, percent of payments, the audit prints 49', round(100 * sum(d[4] for d in DIAG) / TOTAL), 49)
    ok('tests in 2021', num('tests_2021', r'billed ([\d,]+) genetic'), 137138)
    ok('years in prison, the separate case', num('owner', r'to (\d+) years'), 13)
    ok('two contractors, percent of payments', num('two_contractors', r'made up (\d+) percent'), 97)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
