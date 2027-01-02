#!/usr/bin/env python3
"""Sweden's tie-break and its targets for women professors: makes the tables from sources/ and checks the numbers of the page and the cards.
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables; exit 1 on any difference"""
import csv, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/sources/{n}.tsv', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
AVG = {r['period']: r for r in tsv('average_targets_uka_table_7')}; CNT = {r['period']: r for r in tsv('universities_with_targets_uka_table_6')}
NUM = {r['key']: int(r['value']) for r in tsv('numbers')}; ONE = tsv('fixed_targets_by_university'); PAS = tsv('passages')
def english(k, n=0): return [p['english_translation'] for p in PAS if p['source_key'] == k][n]
def universities(p): return int(CNT[p]['fixed_target']) + int(CNT[p]['target_as_a_range'])
def mean(p): v = [int(r['target_percent_women']) for r in ONE if r['period'] == p]; return len(v), sum(v) / len(v)
def target(p): return float(AVG[p]['average_target_percent_women'])
def hired(p): return float(AVG[p]['result_percent_women'])
def women_cases(): return round(NUM['cases_2009'] * NUM['percent_women_among_cases'] / 100)
def places(): return NUM['places_2006'] + NUM['places_2007']
def tables():
    a = [['period', 'universities_and_colleges_with_a_target', 'average_target_percent_women', 'women_among_new_professors_percent', 'below_target_points']]
    a += [[p, universities(p), target(p), hired(p), f'{target(p) - hired(p):.1f}'] for p in AVG]
    b = [['what', 'number'], ['cases_counted_in_2009', NUM['cases_2009']], ['percent_women', NUM['percent_women_among_cases']], ['women_about', women_cases()], ['women_in_the_lawsuit', NUM['women_in_the_lawsuit']], ['places_in_their_group_2006_and_2007', places()], ['of_them_to_men', places()], ['damages_kronor_each', NUM['damages_kronor_each']]]
    return {n: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for n, v in (('1_targets_for_women_professors_1997_2023.tsv', a), ('2_the_tie_break.tsv', b))}
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    ok('average targets', [f'{target(p):.0f}' for p in AVG], ['18', '24', '27', '36', '46', '48']); ok('women among new professors', [f'{hired(p):.0f}' for p in AVG], ['20', '22', '24', '30', '36', '39'])
    ok('universities with a target in 2012-2015', universities('2012-2015'), 36); ok('in 2021-2023', universities('2021-2023'), 33)
    ok('second way, plain average of each university\'s own target', [(n, f'{m:.1f}') for n, m in (mean('1997-1999'), mean('2021-2023'))], [(16, '18.1'), (29, '48.4')])
    ok('the same number of universities as in the table of averages', [mean(p)[0] == int(AVG[p]['universities_with_a_fixed_target']) for p in ('1997-1999', '2021-2023')], [True, True])
    ok('the count of 2009', (NUM['cases_2009'], NUM['percent_women_among_cases'], women_cases()), (5375, 95, 5106)); ok('places in the group', places(), 8); ok('women in the lawsuit', NUM['women_in_the_lawsuit'], 44)
    ok('29 of 35 is the 83 percent that the newspaper prints', round(100 * NUM['universities_whose_rules_allowed_the_tie_break'] / NUM['universities_in_the_count']), 83)
    ok('the chance in each draw mirrors the share of men among applicants', 100 - NUM['men_percent_of_applicants_vet_school_2006_2007'], NUM['men_chance_in_each_draw_percent'])
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
