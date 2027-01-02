#!/usr/bin/env python3
"""Married men of 30 to 50, truck drivers and lawyers, high school and college, 1980 to 2024: makes the tables from sources/ and checks the numbers.
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables and with the numbers of the page and the cards; exit 1 on any difference"""
import csv, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/sources/{n}', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t'))
ST = ['married', 'widowed', 'divorced', 'separated', 'never_married']
YEARS = [1980, 1990, 2000, 2010, 2019, 2024]
T, L, H, C, J, A = 'truck_drivers', 'lawyers_and_judges', 'high_school_only', 'college_degree', 'with_a_job', 'all'
HJ, CJ = 'high_school_only_with_a_job', 'college_degree_with_a_job'
B, M, W, P = (tsv(n) for n in ('men_1980_by_age.tsv', 'men_1990_2000_weighted.tsv', 'men_2010_2019_2024_weighted.tsv', 'men_2024_by_age_partner_birth.tsv'))
def counts(g, y):
    """persons in the sample; weight by marital status"""
    if y == 1980: w = {s: sum(int(q[g]) for q in B if q['marital_status'] == s) for s in ST}; return sum(w.values()), w
    if y in (1990, 2000): q = next(q for q in M if int(q['year']) == y and q['group'] == g); return int(q['persons_in_the_sample']), {s: int(q[s]) for s in ST}
    r = [q for q in W if int(q['year']) == y and q['group'] == g]; return int(r[0]['persons_of_the_group_in_the_sample']), {q['marital_status']: int(q['weight']) for q in r}
def share(g, y, s='married'): w = counts(g, y)[1]; return 100 * w[s] / sum(w.values())
def margin(g, y, s='married'):
    """95 in 100 range from the Bureau's 80 repeat weights, survey years only"""
    if y < 2010: return None
    r = [q for q in W if int(q['year']) == y and q['group'] == g]; b = share(g, y, s); k = [f'repeat_weight_{i}' for i in range(1, 81)]
    v = [100 * sum(int(q[i]) for q in r if q['marital_status'] == s) / sum(int(q[i]) for q in r) for i in k]; return 1.96 * (4 / 80 * sum((x - b) ** 2 for x in v)) ** .5
def now(g, top, base='all'): r = [q for q in P if q['group'] == g]; return 100 * sum(int(q[top]) for q in r) / sum(int(q[base]) for q in r)
AGE = {int(q['age']): int(q['all']) for q in P if q['group'] == J}; ALL = sum(AGE.values())
def same_age(g, y):
    """every group given the ages of all working men of 30 to 50 in 2024"""
    if y == 1980: f = {a: [int(q[g]) for q in B if int(q['age']) == a] for a in AGE}; return 100 * sum(AGE[a] / ALL * f[a][0] / sum(f[a]) for a in AGE)
    f = {int(q['age']): q for q in P if q['group'] == g}; return 100 * sum(AGE[a] / ALL * int(f[a]['all_married']) / int(f[a]['all']) for a in AGE)
NAMES = {T: 'truck and delivery drivers', L: 'lawyers and judges', J: 'all men with a job', H: 'high school only', C: "bachelor's degree or more", A: 'all men', HJ: 'high school only, with a job', CJ: "bachelor's degree or more, with a job"}
def tables():
    h = ['year', 'group', 'men_in_the_sample', 'percent_married', 'margin_points', 'percent_divorced', 'percent_separated', 'percent_widowed', 'percent_never_married']
    def line(g, y): m = margin(g, y); return [y, NAMES[g], counts(g, y)[0], f'{share(g, y):.1f}', '' if m is None else f'{m:.1f}'] + [f'{share(g, y, s):.1f}' for s in ('divorced', 'separated', 'widowed', 'never_married')]
    t = {'1_jobs_1980_to_2024.tsv': [h] + [line(g, y) for g in (T, L, J) for y in YEARS], '2_schooling_1980_to_2024.tsv': [h] + [line(g, y) for g in (H, C, A) for y in YEARS],
         '3_other_ways_to_count.tsv': [['group', 'married_1980', 'married_2024', 'married_or_live_in_partner_2024', 'us_born_married_2024', 'us_born_married_or_partner_2024', 'same_ages_1980', 'same_ages_2024']] + [[NAMES[g]] + [f'{x:.1f}' for x in (share(g, 1980), now(g, 'all_married'), now(g, 'all_married_or_live_in_partner'), now(g, 'us_born_married', 'us_born'), now(g, 'us_born_married_or_live_in_partner', 'us_born'), same_age(g, 1980), same_age(g, 2024))] for g in (T, L, J, H, C, HJ, CJ, A)]}
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in t.items()}
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    r = lambda g, s='married': [f'{share(g, y, s):.1f}' for y in YEARS]
    ok('truck drivers married', r(T), ['83.8', '74.3', '69.3', '64.8', '59.7', '57.7']); ok('lawyers married', r(L), ['80.2', '78.6', '78.0', '75.3', '75.5', '73.9'])
    ok('high school married', r(H), ['81.1', '69.6', '62.7', '53.0', '47.3', '46.2']); ok('college married', r(C), ['79.9', '75.3', '73.2', '71.0', '69.0', '67.6'])
    ok('drivers ahead in', [y for y in YEARS if share(T, y) > share(L, y)], [1980]); g = [share(L, y) - share(T, y) for y in YEARS]; ok('the lawyers\' lead', [f'{x:.1f}' for x in g], ['-3.6', '4.3', '8.7', '10.5', '15.8', '16.2'])
    ok('never married, drivers and lawyers, 1980 and 2024', [f'{share(k, y, "never_married"):.1f}' for k in (T, L) for y in (1980, 2024)], ['4.9', '29.7', '10.4', '20.7'])
    ok('divorced drivers', [f'{share(T, y, "divorced"):.1f}' for y in (1980, 2024)], ['8.1', '9.8'])
    ok('margins 2024: drivers, lawyers, high school, college', [f'{margin(k, 2024):.1f}' for k in (T, L, H, C)], ['1.3', '1.9', '0.4', '0.3'])
    ok('with live-in partners', [f'{now(k, "all_married_or_live_in_partner"):.1f}' for k in (T, L, H, C)], ['68.6', '82.3', '57.8', '75.3'])
    ok('US-born', [f'{now(k, "us_born_married", "us_born"):.1f}' for k in (T, L, H, C)], ['53.4', '74.3', '43.1', '65.8'])
    ok('same ages, 1980 and 2024', [f'{same_age(k, y):.1f}' for k in (T, L) for y in (1980, 2024)], ['84.1', '57.2', '81.8', '72.5'])
    ok('men with a job', [f'{now(k, "all_married"):.1f}' for k in (HJ, CJ)], ['52.2', '68.8'])
    ok('high school men never married, 2024', f'{counts(H, 2024)[1]["never_married"]:,}', '5,008,226')
    ok('two counts of 2024 agree', all(abs(now(k, 'all_married') - share(k, 2024)) < 1e-9 for k in (T, L, J, H, C, A))); ok('state files listed', len(tsv('census_files_by_state.tsv')), 153)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
