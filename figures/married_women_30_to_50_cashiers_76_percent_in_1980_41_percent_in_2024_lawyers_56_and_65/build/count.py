#!/usr/bin/env python3
"""Married women of 30 to 50, cashiers and lawyers, high school and college, 1980 to 2024: makes the tables from sources/ and checks the numbers.
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables and with the numbers of the page and the cards; exit 1 on any difference"""
import csv, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/sources/{n}', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t'))
ST = ['married', 'widowed', 'divorced', 'separated', 'never_married']
YEARS = [1980, 1990, 2000, 2010, 2019, 2024]
K, L, H, C, J, A = 'cashiers', 'lawyers_and_judges', 'high_school_only', 'college_degree', 'with_a_job', 'all_women'
NAMES = {K: 'cashiers', L: 'lawyers and judges', J: 'all women with a job', H: 'high school only', C: "bachelor's degree or more", A: 'all women'}
B, W, P, S = (tsv(n) for n in ('women_1980_1990_2000_by_age.tsv', 'women_2010_2019_2024_weighted.tsv', 'women_2024_by_age_partner_birth.tsv', 'separate_1_percent_sample_1980.tsv'))
def counts(g, y):
    """women in the sample; weight by marital status"""
    if y < 2010: r = [q for q in B if int(q['year']) == y and q['group'] == g]; return sum(int(q['persons_in_the_sample']) for q in r), {s: sum(int(q[s]) for q in r) for s in ST}
    r = [q for q in W if int(q['year']) == y and q['group'] == g]; return int(r[0]['persons_of_the_group_in_the_sample']), {q['marital_status']: int(q['weight']) for q in r}
def share(g, y, s='married'): w = counts(g, y)[1]; return 100 * w[s] / sum(w.values())
def people(g, y): return sum(counts(g, y)[1].values()) * (20 if y == 1980 else 1)  # in 1980 every woman in the 5 percent sample stands for 20
def margin(g, y, s='married'):
    """95 in 100 range from the Bureau's 80 repeat weights, survey years only"""
    if y < 2010: return None
    r = [q for q in W if int(q['year']) == y and q['group'] == g]; b = share(g, y, s); k = [f'repeat_weight_{i}' for i in range(1, 81)]
    v = [100 * sum(int(q[i]) for q in r if q['marital_status'] == s) / sum(int(q[i]) for q in r) for i in k]; return 1.96 * (4 / 80 * sum((x - b) ** 2 for x in v)) ** .5
def now(g, top, base='all'): r = [q for q in P if q['group'] == g]; return 100 * sum(int(q[top]) for q in r) / sum(int(q[base]) for q in r)
AGE = {int(q['age']): int(q['all']) for q in P if q['group'] == J}; ALL = sum(AGE.values())
def same_age(g, y):
    """every group given the ages of all working women of 30 to 50 in 2024"""
    if y == 1980: f = {int(q['age']): int(q['married']) / sum(int(q[s]) for s in ST) for q in B if q['year'] == '1980' and q['group'] == g}
    else: f = {int(q['age']): int(q['all_married']) / int(q['all']) for q in P if q['group'] == g}
    return 100 * sum(AGE[a] / ALL * f[a] for a in AGE)
def around_40(y):
    if y == 1980: r = [q for q in B if q['year'] == '1980' and q['group'] == K and 38 <= int(q['age']) <= 42]; return 100 * sum(int(q['married']) for q in r) / sum(int(q[s]) for q in r for s in ST)
    r = [q for q in P if q['group'] == K and 38 <= int(q['age']) <= 42]; return 100 * sum(int(q['all_married']) for q in r) / sum(int(q['all']) for q in r)
def second(g): q = next(q for q in S if q['group'] == g); return 100 * int(q['married']) / int(q['women_in_the_sample'])
def tables():
    h = ['year', 'group', 'women_in_the_sample', 'women_they_stand_for', 'percent_married', 'margin_points', 'percent_divorced', 'percent_separated', 'percent_widowed', 'percent_never_married']
    def line(g, y): m = margin(g, y); return [y, NAMES[g], counts(g, y)[0], people(g, y), f'{share(g, y):.1f}', '' if m is None else f'{m:.1f}'] + [f'{share(g, y, s):.1f}' for s in ('divorced', 'separated', 'widowed', 'never_married')]
    o = ['group', 'married_1980', 'married_1980_separate_1_percent_sample', 'married_2024', 'married_or_live_in_partner_2024', 'us_born_married_2024', 'us_born_married_or_partner_2024', 'same_ages_1980', 'same_ages_2024']
    def other(g): return [NAMES[g], f'{share(g, 1980):.1f}', f'{second(g):.1f}' if g not in (J, A) else ''] + [f'{x:.1f}' for x in (now(g, 'all_married'), now(g, 'all_married_or_live_in_partner'), now(g, 'us_born_married', 'us_born'), now(g, 'us_born_married_or_live_in_partner', 'us_born'), same_age(g, 1980), same_age(g, 2024))]
    t = {'1_jobs_1980_to_2024.tsv': [h] + [line(g, y) for g in (K, L, J) for y in YEARS], '2_schooling_1980_to_2024.tsv': [h] + [line(g, y) for g in (H, C, A) for y in YEARS], '3_other_ways_to_count.tsv': [o] + [other(g) for g in (K, L, J, H, C, A)]}
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in t.items()}
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    r = lambda g, s='married': [f'{share(g, y, s):.1f}' for y in YEARS]
    ok('cashiers married', r(K), ['76.1', '68.8', '59.6', '51.5', '44.9', '41.4']); ok('lawyers married', r(L), ['56.2', '59.0', '62.8', '66.2', '65.0', '65.0'])
    ok('high school married', r(H), ['79.2', '72.0', '66.2', '57.0', '51.1', '49.6']); ok('college married', r(C), ['74.1', '70.6', '70.6', '69.4', '68.3', '67.1'])
    ok('cashiers never married', r(K, 'never_married'), ['4.2', '8.8', '15.5', '24.9', '34.6', '39.7']); ok('cashiers divorced', r(K, 'divorced'), ['13.0', '15.5', '17.4', '16.5', '13.9', '13.1'])
    ok('lawyers never married', r(L, 'never_married'), ['20.2', '24.8', '23.3', '22.5', '24.4', '24.7'])
    ok('cashiers ahead of lawyers in', [y for y in YEARS if share(K, y) > share(L, y)], [1980, 1990]); ok('high school ahead of college in', [y for y in YEARS if share(H, y) > share(C, y)], [1980, 1990])
    ok('women lawyers and judges of 30 to 50', [people(L, y) for y in (1980, 2024)], [32540, 301127]); ok('women cashiers of 30 to 50', [people(K, y) for y in (1980, 2024)], [389440, 486686])
    ok('margins 2024: cashiers, lawyers, high school, college', [f'{margin(k, 2024):.1f}' for k in (K, L, H, C)], ['1.9', '2.4', '0.4', '0.3'])
    ok('with live-in partners', [f'{now(k, "all_married_or_live_in_partner"):.1f}' for k in (K, L, H, C)], ['52.1', '72.3', '60.6', '74.3'])
    ok('US-born', [f'{now(k, "us_born_married", "us_born"):.1f}' for k in (K, L, H, C)], ['34.4', '64.9', '45.5', '65.2'])
    ok('same ages, 1980 and 2024', [f'{same_age(k, y):.1f}' for k in (K, L) for y in (1980, 2024)], ['76.2', '41.8', '58.2', '64.9'])
    ok('cashiers of 38 to 42', [f'{around_40(y):.1f}' for y in (1980, 2024)], ['77.0', '43.5'])
    ok('separate sample of 1980', [f'{second(k):.1f}' for k in (K, L, H, C)], ['76.1', '54.2', '79.3', '74.5'])
    ok('two counts of 2024 agree', all(abs(now(k, 'all_married') - share(k, 2024)) < 1e-9 for k in NAMES)); ok('state files listed', len(tsv('census_files_by_state.tsv')), 153)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
