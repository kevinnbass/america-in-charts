#!/usr/bin/env python3
"""Medicare's free COVID tests: makes the tables from sources/ and checks the numbers of the page and the cards.
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables and with the numbers in words; exit 1 on any difference"""
import csv, datetime, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/sources/{n}', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
RAW = {r['key']: r for r in tsv('oig_audit_numbers.tsv')}
A = {k: int(r['value']) for k, r in RAW.items() if '-' not in r['value']}
REGIONS = [{k: int(v) for k, v in r.items()} for r in tsv('oig_audit_table_1.tsv')]
MONTHS = [{k: v if k == 'month' else int(v) for k, v in r.items()} for r in tsv('oig_audit_table_2.tsv')]
OVER = [(r['tests_over_112'], int(r['people'])) for r in tsv('oig_audit_figure_3.tsv')]
CAP = A['cap_per_month'] * A['calendar_months']
LEAST = CAP + A['at_least_over']
def pc(a, b, n=1): return f'{100 * a / b:.{n}f}'
def tables():
    people = sum(p for _, p in OVER)
    t = {'1_cap_and_the_673.tsv': [['what', 'number'], ['cap per calendar month', A['cap_per_month']], ['calendar months', A['calendar_months']], ['cap, whole program', CAP], ['tests over the cap, at least', A['at_least_over']], ['tests paid for each, at least', LEAST], ['times the cap, at least', f'{LEAST / CAP:.2f}'], ['people', A['people_at_least_240_over']], ['of them with tests paid to the same five providers', A['people_of_those_providers']], ['in percent', pc(A['people_of_those_providers'], A['people_at_least_240_over'])]],
         '2_people_over_112.tsv': [['tests_over_112', 'people', 'percent']] + [[k, p, pc(p, people)] for k, p in OVER] + [['all', people, '100.0']],
         '3_regions_that_paid.tsv': [['regions_that_paid', 'person_months_over_eight_tests', 'percent', 'dollars_up_to']] + [[r['regions_that_paid'], r['person_months'], pc(r['person_months'], A['person_months_over_cap'], 3), r['dollars_up_to']] for r in REGIONS] + [['all', sum(r['person_months'] for r in REGIONS), '100.000', sum(r['dollars_up_to'] for r in REGIONS)]],
         '4_all_paid_tests_by_month.tsv': [['month', 'paid_dollars', 'people', 'claims', 'tests']] + [[r[k] for k in ('month', 'paid_dollars', 'people', 'claims', 'tests')] for r in MONTHS] + [['all'] + [sum(r[k] for r in MONTHS) for k in ('paid_dollars', 'people', 'claims', 'tests')]]}
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in t.items()}
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    a, b = (datetime.date.fromisoformat(RAW[k]['value']) for k in ('program_start', 'program_end'))
    ok('calendar months from the first to the last day', (b.year - a.year) * 12 + b.month - a.month + 1, 14)
    ok('the cap: 8 x 14, as the report prints it', (CAP, A['cap_whole_program']), (112, 112)); ok('at least, for each of the 673', (LEAST, A['people_at_least_240_over']), (352, 673)); ok('times the cap', f'{LEAST / CAP:.2f}', '3.14')
    ok('five providers, people, percent', (A['providers_behind_481'], A['people_of_those_providers'], pc(A['people_of_those_providers'], 673)), (5, 481, '71.5'))
    ok('people over 112: the seven groups add up', sum(p for _, p in OVER), A['people_over_112']); ok('of them, percent at most 40 over', pc(OVER[0][1], A['people_over_112']), '65.5'); ok('percent of all people', pc(A['people_over_112'], A['people'], 2), '0.81'); ok('last group', OVER[-1], ('over 240', 673))
    ok('regions: person-months add up', sum(r['person_months'] for r in REGIONS), A['person_months_over_cap']); ok('regions: dollars add up', sum(r['dollars_up_to'] for r in REGIONS), A['over_cap_dollars_up_to'])
    several = sum(r['person_months'] for r in REGIONS if r['regions_that_paid'] > 1); ok('several regions', several, A['over_cap_several_regions']); ok('percent', pc(several, A['person_months_over_cap']), '96.8'); ok('one region', REGIONS[0]['person_months'], A['over_cap_one_region'])
    ok('person-months with 11 regions, and with 12', [r['person_months'] for r in REGIONS[-2:]], [2, 0]); ok('regions in the table', len(REGIONS), A['regions'])
    ok('person-months within and over the cap add up', A['person_months_within_cap'] + A['person_months_over_cap'], A['person_months']); ok('percent over', pc(A['person_months_over_cap'], A['person_months']), '11.8')
    for k, w in (('paid_dollars', 'paid_dollars'), ('people', 'person_months'), ('claims', 'claims'), ('tests', 'tests')): ok('months add up: ' + k, sum(r[k] for r in MONTHS), A[w])
    ok('dollars over the cap', A['over_cap_dollars_up_to'], 453804367); ok('tests over the monthly cap', A['over_cap_tests'], 38690842)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
