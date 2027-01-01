#!/usr/bin/env python3
"""Oregon criminal cases dismissed because the accused had no lawyer: makes the tables from sources/ and checks every number of the page.
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables, the papers' own totals and the printed page; exit 1 on any difference
Needs Python 3 and nothing else."""
import csv, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/sources/{n}', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t'))
N = {r['key']: int(r['value']) for r in tsv('numbers.tsv')}
KIND = [(r['kind'], r['percent']) for r in tsv('by_kind_february_to_august.tsv')]
JUNE = [(r['kind'], int(r['cases'])) for r in tsv('by_kind_to_june_30.tsv')]
COUNTY = [(r['county'], int(r['dismissed']), int(r['filed_again']), int(r['filed_again_and_on_the_list'])) for r in tsv('by_county_to_june_30.tsv')]
WAIT = [(r['day'], int(r['people']), r['note']) for r in tsv('people_waiting.tsv')]
ALL, AGAIN = N['dismissed_feb_aug'], N['refiled_by_aug_31']
def pct(a, b): return f'{100 * a / b:.0f}'
def tables():
    tot = [sum(r[i] for r in COUNTY) for i in (1, 2, 3)]
    T = {'1_by_kind_february_to_august_2026.tsv': [['kind_of_case', 'percent_of_2296_dismissed_cases']] + [list(r) for r in KIND],
         '2_filed_again_by_august_31_2026.tsv': [['what', 'cases', 'percent'], ['filed again', AGAIN, pct(AGAIN, ALL)], ['not filed again', ALL - AGAIN, pct(ALL - AGAIN, ALL)], ['all dismissed', ALL, '100']],
         '3_by_county_to_june_30_2026.tsv': [['county', 'dismissed', 'filed_again', 'percent_filed_again', 'filed_again_and_without_a_lawyer_on_june_30']] + [[c, d, a, pct(a, d), w] for c, d, a, w in COUNTY] + [['Oregon', tot[0], tot[1], pct(tot[1], tot[0]), tot[2]]],
         '4_by_kind_to_june_30_2026.tsv': [['kind_of_case', 'cases', 'percent']] + [[k, n, f'{100 * n / sum(x for _, x in JUNE):.1f}'] for k, n in JUNE] + [['All', sum(x for _, x in JUNE), '100.0']],
         '5_people_waiting_for_a_lawyer.tsv': [['day', 'people', 'note']] + [list(r) for r in WAIT]}
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in T.items()}
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    for r in tsv('numbers.tsv'): ok('the number stands in the words of the paper: ' + r['key'], f"{int(r['value']):,}" in r['words_of_the_document'])
    ok('dismissed, left the list, filed again', [ALL, N['left_list_feb_aug'], AGAIN, ALL - AGAIN], [2296, 11259, 529, 1767])
    ok('percent of dismissals filed again, of exits dismissed', [pct(AGAIN, ALL), pct(ALL, N['left_list_feb_aug'])], ['23', '20'])
    ok('kinds, February to August, percent', [p for _, p in KIND], ['46', '36', '10', '7', 'less than 1']); ok('class C and class B felonies together', int(KIND[1][1]) + int(KIND[3][1]), 43)
    ok('kinds to June 30', [n for _, n in JUNE], [891, 766, 201, 166, 7, 3, 1]); ok('kinds add up', sum(n for _, n in JUNE), N['dismissed_to_june_30'])
    ok('felonies to June 30, cases and percent', [766 + 166 + 7 + 3, pct(sum(n for k, n in JUNE if 'felon' in k), 2035)], [942, '46'])
    ok('counties', COUNTY, [('Multnomah', 1134, 126, 19), ('Washington', 424, 54, 0), ('Jackson', 307, 53, 2), ('Douglas', 153, 99, 45), ('All others', 17, 0, 0)])
    ok('counties add up', [sum(r[i] for r in COUNTY) for i in (1, 2, 3)], [N['dismissed_to_june_30'], N['refiled_to_june_30'], 66])
    ok('July and August together', ALL - N['dismissed_to_june_30'], 261)
    ok('people waiting', [n for _, n, _ in WAIT], [4117, 1138, 1104, 897, 787]); ok('fewer in percent', f'{100 - 100 * 787 / 4117:.1f}', '80.9')
    ok('other numbers', [N[k] for k in ('refiled_on_list_percent', 'february_nearly', 'monthly_average_later', 'judicial_count_more_than', 'filed_before_2025', 'million_dollars_adult_cases', 'audit_people_more_than')], [16, 1300, 157, 1800, 546, 512, 1400])
    with open(f'{ROOT}/README.md', encoding='utf-8') as f: page = f.read()
    ok('every count of the tables stands on the page', [x for x in [ALL, AGAIN, ALL - AGAIN, 261, 942] + [n for _, n in JUNE] + [v for r in COUNTY for v in r[1:3]] + [n for _, n, _ in WAIT] + [N[k] for k in N if k != 'refiled_on_list_percent'] if f'{x:,}' not in page], [])
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
