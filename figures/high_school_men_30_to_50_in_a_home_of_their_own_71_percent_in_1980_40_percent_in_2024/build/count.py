#!/usr/bin/env python3
"""Who lives in a home of his own: makes the tables from sources/ and checks the numbers of the page and the cards.
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables and with the numbers in words; exit 1 on any difference
sources/ holds weighted sums. build/recount.c makes them from the Census Bureau's files of individual people (README, How to check)."""
import csv, math, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/sources/{n}', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t'))
YEARS = ['1980', '1990', '2000', '2010', '2019', '2024']; HS, CO = 'high_school', 'four_years_of_college'
GROUPS = [('men', HS), ('men', CO), ('women', HS), ('women', CO)]; AGES = ['30-34', '35-39', '40-44', '45-50']
PLACES = ['own_self_or_spouse', 'own_partner', 'rent_self_or_spouse', 'rent_partner', 'parents_home_owned', 'parents_home_rented', 'other_relative_owned', 'other_relative_rented', 'not_related_owned', 'not_related_rented', 'institution', 'other_group_quarters']
OWN, FLOOR = PLACES[:2], PLACES[:1]; ANY = ['own_self_or_spouse', 'own_partner', 'parents_home_owned', 'other_relative_owned', 'not_related_owned']
SUM = {}
for r in tsv('weighted_sums_by_place.tsv'): SUM[r['year'], r['sex'], r['schooling'], r['born'], r['place']] = (int(r['persons_in_file']), [float(r['weighted'])] + [float(x) for x in r['replicates'].split()])
AGE = {(r['year'], r['sex'], r['schooling'], r['ages'], r['place']): (int(r['persons_in_file']), float(r['weighted'])) for r in tsv('weighted_sums_by_age.tsv')}
ANSWER = {(r['year'], r['sex'], r['answer'], r['own_home']): (int(r['persons_in_file']), float(r['weighted'])) for r in tsv('weighted_sums_by_schooling_answer.tsv')}
JOBS = {r['group']: float(r['weighted']) for r in tsv('jobs_2024_high_school_men_30_to_50.tsv')}
def share(year, sex, school, places, born='all'):
    """share of 100, half of the 95 in 100 range, persons in the file"""
    c = {p: SUM[year, sex, school, born, p] for p in PLACES if (year, sex, school, born, p) in SUM}
    al = [sum(x) for x in zip(*(v[1] for v in c.values()))]; of = [sum(x) for x in zip(*(c[p][1] for p in places if p in c))] or [0.0] * len(al)
    s = [100 * a / b for a, b in zip(of, al)]; x = s[1:]
    if len(x) == 80: se = math.sqrt(4 / 80 * sum((q - s[0]) ** 2 for q in x))          # the Bureau's 80 replicate weights
    else: m = sum(x) / 100; se = math.sqrt(sum((q - m) ** 2 for q in x) / 9900)         # the Bureau's 100 random subsamples
    return s[0], 1.96 * se, sum(v[0] for v in c.values())
def by_age(year, sex, school, ages, places):
    c = {p: AGE[year, sex, school, ages, p] for p in PLACES if (year, sex, school, ages, p) in AGE}
    return 100 * sum(c[p][1] for p in places if p in c) / sum(v[1] for v in c.values()), sum(v[0] for v in c.values())
READ = [('diploma or GED (1980: 12th grade finished)', ('hs', 'hs_ged')), ('plus 12th grade without finishing or diploma', ('hs', 'hs_ged', 'grade12_no_diploma')),
        ('plus college begun, no full year', ('hs', 'hs_ged', 'college_begun_no_year')), ('diploma only, GED left out (not apart in 1980)', ('hs',))]
def reading(year, answers):
    y, n = (sum(ANSWER.get((year, 'men', a, o), (0, 0))[1] for a in answers) for o in ('yes', 'no')); return 100 * y / (y + n)
def slice_of_men(year):
    t = {a: sum(ANSWER.get((year, 'men', a, o), (0, 0))[1] for o in ('yes', 'no')) for a in ('hs', 'hs_ged', 'grade12_no_diploma', 'college_begun_no_year', 'college4', 'other')}; return 100 * (t['hs'] + t['hs_ged']) / sum(t.values())
def manual(): return 100 * (1 - JOBS['rest'] / JOBS['working'])
f1 = lambda x: f'{x:.1f}'
def tables():
    h = ['year', 'sex', 'schooling', 'own_home_percent', 'margin_95', 'own_home_without_partners_percent', 'in_any_owned_home_percent', 'persons_in_file']
    t1 = [h] + [[y, s, c, f1(share(y, s, c, OWN)[0]), f1(share(y, s, c, OWN)[1]), f1(share(y, s, c, FLOOR)[0]), f1(share(y, s, c, ANY)[0]), share(y, s, c, OWN)[2]] for s, c in GROUPS for y in YEARS]
    t2 = [['sex', 'schooling', 'place'] + [f'{k}_{y}' for y in YEARS for k in ('percent', 'margin_95')]] + [[s, c, p] + [f1(v) for y in YEARS for v in share(y, s, c, [p])[:2]] for s, c in GROUPS for p in PLACES]
    t3 = [h[:5] + ['persons_in_file']] + [[y, s, c, *(f1(v) for v in share(y, s, c, OWN, 'united_states')[:2]), share(y, s, c, OWN, 'united_states')[2]] for s, c in GROUPS for y in YEARS]
    t4 = [['year', 'sex', 'schooling', 'ages', 'own_home_percent', 'parents_owned_home_percent', 'persons_in_file']] + [[y, s, c, a, f1(by_age(y, s, c, a, OWN)[0]), f1(by_age(y, s, c, a, PLACES[4:5])[0]), by_age(y, s, c, a, OWN)[1]] for s, c in GROUPS for y in YEARS for a in AGES]
    t5 = [['who_counts_as_stopped_at_high_school_men', 'own_home_percent_1980', 'own_home_percent_2024']] + [[n, '' if a == ('hs',) else f1(reading('1980', a)), f1(reading('2024', a))] for n, a in READ]
    t6 = [['men_30_to_50_stopped_at_high_school_with_a_job_2024', 'percent_of_those_with_a_job']] + [[k, f1(100 * v / JOBS['working'])] for k, v in JOBS.items()]
    n = ['1_own_home_1980_to_2024', '2_every_place_they_live', '3_born_in_the_united_states_only', '4_by_age', '5_other_readings_of_high_school', '6_jobs_2024']
    return {a + '.tsv': '\n'.join('\t'.join(map(str, r)) for r in t) + '\n' for a, t in zip(n, (t1, t2, t3, t4, t5, t6))}
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    S = lambda s, c, p, d=1, b='all': [f'{share(y, s, c, p, b)[0]:.{d}f}' for y in ('1980', '2024')]
    ok('high school men, own home, partners in', S('men', HS, OWN), ['71.2', '40.0']); ok('without partners', S('men', HS, FLOOR), ['70.8', '37.2'])
    ok('college men', S('men', CO, OWN), ['75.3', '64.2']); ok('college men without partners', S('men', CO, FLOOR), ['74.8', '62.5'])
    ok('the gap between them, both readings of 1980, and 2024', [f1(share(y, 'men', CO, p)[0] - share(y, 'men', HS, p)[0]) for y, p in (('1980', OWN), ('1980', FLOOR), ('2024', OWN))], ['4.1', '4.0', '24.3'])
    ok('all six years, high school men', [f'{share(y, "men", HS, OWN)[0]:.0f}' for y in YEARS], ['71', '60', '57', '46', '38', '40']); ok('all six years, college men', [f'{share(y, "men", CO, OWN)[0]:.0f}' for y in YEARS], ['75', '72', '72', '70', '63', '64'])
    ok('high school women', S('women', HS, OWN), ['74.8', '41.9']); ok('without partners', S('women', HS, FLOOR), ['74.4', '38.8'])
    ok('women fell further under both readings', all(share('1980', 'women', HS, p)[0] - share('2024', 'women', HS, OWN)[0] > share('1980', 'men', HS, OWN)[0] - share('2024', 'men', HS, OWN)[0] for p in (OWN, FLOOR)))
    ok("grown sons in a parent's owned home", S('men', HS, PLACES[4:5]), ['3.5', '11.7']); ok('in any owned home', S('men', HS, ANY), ['76.3', '58.1'])
    ok('of them in the home of a parent, another relative or somebody else', f'{share("2024", "men", HS, ANY[2:])[0]:.0f}', '18'); ok('not in a home of their own, 2024', f'{100 - share("2024", "men", HS, OWN)[0]:.0f}', '60')
    ok('rents, he, his wife or his partner', S('men', HS, PLACES[2:4]), ['20.9', '28.6']); ok('institutions and group quarters', S('men', HS, PLACES[10:]), ['1.2', '4.9'])
    ok('born in the United States only, high school and college men', S('men', HS, OWN, 1, 'united_states') + S('men', CO, OWN, 1, 'united_states'), ['72.3', '41.4', '76.9', '67.9'])
    ok('persons in the files, high school men', [share(y, 'men', HS, OWN)[2] for y in ('1980', '2024')], [439074, 111202]); ok('college men', [share(y, 'men', CO, OWN)[2] for y in ('1980', '2024')], [347258, 164151])
    ok('it fell in each of the four age groups, in all four groups of people', all(by_age('2024', s, c, a, OWN)[0] < by_age('1980', s, c, a, OWN)[0] for s, c in GROUPS for a in AGES))
    ok('high school men of 45 to 50 in 2024, of 30 to 34 in 1980', [f1(by_age('2024', 'men', HS, '45-50', OWN)[0]), f1(by_age('1980', 'men', HS, '30-34', FLOOR)[0])], ['52.0', '59.3'])
    ok('other readings of high school, 2024', [f1(reading('2024', a)) for _, a in READ], ['40.0', '39.4', '42.0', '41.0']); ok('1980', [f1(reading('1980', a)) for _, a in READ[:3]], ['71.2', '70.8', '71.1'])
    ok('high school men among all men of these ages', [f1(slice_of_men(y)) for y in ('1980', '2024')], ['31.7', '25.9']); ok('build, repair, make or move things, of those with a job', f1(manual()), '54.7')
    ok('the places add up to 100', all(abs(sum(share(y, s, c, [p])[0] for p in PLACES) - 100) < 1e-9 for y in YEARS for s, c in GROUPS))
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
