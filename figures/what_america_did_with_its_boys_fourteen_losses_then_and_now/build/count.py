#!/usr/bin/env python3
"""What America did with its boys: reads every number again out of the saved copies of our tables in sources/.
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables and with the numbers in the post; exit 1 on any difference"""
import csv, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S = f'{ROOT}/sources'
FATHER = 'children_with_no_father_at_home_11_percent_in_1960_25_percent_now'; TEACH = 'men_are_rarer_in_elementary_teaching_than_women_in_engineering'
SCOUT = 'one_in_five_boys_was_a_scout_now_one_in_26'; READ = 'boys_who_read_for_fun_almost_every_day_30_percent_in_1984_11_percent_now'
JOB = 'half_of_teenage_boys_had_a_job_now_three_in_ten'; SHOP = 'boys_with_a_shop_class_credit_38_percent_in_1990_22_percent_in_2019'
LEVEL = 'boys_below_the_lowest_reading_level_in_12th_grade_25_percent_in_1992_37_percent_in_2024'; DATE = 'twelfth_grade_boys_who_never_date_15_percent_in_1976_54_percent_in_2024'
FRIEND = 'half_of_young_men_saw_a_friend_on_an_average_day_now_3_in_10'; LICENSE = 'one_in_five_young_men_has_no_drivers_license'
DEGREE = 'every_degree_1970_to_now_men_went_from_ahead_to_behind'; HOME = 'more_men_aged_25_to_29_live_with_their_parents_than_with_a_wife'
PRIME = 'millions_of_men_in_their_prime_have_no_job_and_arent_looking'; WED = 'almost_one_in_three_men_around_40_has_never_married'
LAW = 'men_are_now_the_minority_of_new_law_medical_and_dental_graduates'; SERVED = '46_percent_of_american_men_had_served_in_1970_11_percent_now'
DEATH = 'work_kills_eleven_men_for_every_woman_in_america'; OFFICE = 'federal_law_orders_eight_health_offices_for_women_and_none_for_men'
CHURCH = 'men_at_church_nearly_every_week_34_percent_in_1972_22_percent_in_2024'
def path(page, start): return next(f'{S}/{page}/{f}' for f in sorted(os.listdir(f'{S}/{page}')) if f.startswith(start))
def tsv(page, n):
    with open(path(page, f'{n}_'), encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t'))
def col(page, n, key, c, **only): return {r[key]: float(r[c]) for r in tsv(page, n) if r[c] and all(r[k] == v for k, v in only.items())}
def girls_job():
    with open(path(JOB, 'README'), encoding='utf-8') as f: m = re.search(r'\| Girls 16 to 19 \| ([\d.]+)% \| ([\d.]+)% \|', f.read())
    return {'1979': float(m[1]), '2026': float(m[2])}
def wed_women(): r = next(r for r in tsv(WED, 2) if r['group'] == 'women 35 to 44'); return {'1970': float(r['percent_1970']), '2025': float(r['percent_2025'])}
def degrees():
    r = [r for r in tsv(DEGREE, 1) if r['level'] == "Bachelor's"]; m = {x['school_year_ending']: float(x['men_percent']) for x in r}
    return m, {y: round(100 - p, 2) for y, p in m.items()}
def shop_year(c): return col(SHOP, 1, 'class_of', c)
# +1: a rise is the loss, -1: a fall is the loss. Two first years are the top of their table and two are chosen years, see LIMITS.md
def rows():
    deg = degrees()
    return [  # key, age, row on the card, who, sign, then, now, boys, girls, federal count, page, table, source there
     ('father', 'from birth', 'No father at home', 'children under 18', 1, '1960', '2026', col(FATHER, 1, 'year', 'no_father_at_home_percent'), {'2026': next(float(r['no_father_at_home_percent']) for r in tsv(FATHER, 2) if (r['group'], r['age']) == ('girls', '0 to 17'))}, 'yes', FATHER, 'tables 1 and 2', 'Census Bureau, table CH-1; girls: survey file of 2026'),
     ('teachers', '6', 'Men among elementary teachers', 'public schools', -1, '1971', '2021', col(TEACH, 1, 'school_year_ending', 'percent_men_elementary'), {}, 'yes', TEACH, 'table 1', 'Office of Education and National Education Association (1971); National Center for Education Statistics (2021)'),
     ('scouts', '12', 'Cub Scout or Boy Scout', 'boys 8 to 17', -1, '1972', '2025', col(SCOUT, 1, 'year', 'percent'), {}, 'no', SCOUT, 'table 1', "the Scouts' own reports; boys by age from the National Cancer Institute"),
     ('reading', '13', 'Read for fun almost daily', 'age 13', -1, '1984', '2025', col(READ, 1, 'year', 'almost_every_day', sex='boys'), col(READ, 1, 'year', 'almost_every_day', sex='girls'), 'yes', READ, 'table 1', 'Education Department, NAEP Long-Term Trend'),
     ('job', '16', 'Have a job', 'ages 16 to 19', -1, '1979', '2026', col(JOB, 1, 'year', 'percent'), girls_job(), 'yes', JOB, 'table 1; girls: README', 'Economic Report of the President, Statistical Abstract, Current Population Survey'),
     ('shop', '17', 'Full credit in a shop subject', 'high school graduates', -1, '1990', '2019', shop_year('boys_percent'), shop_year('girls_percent'), 'yes', SHOP, 'table 1', 'National Center for Education Statistics, High School Transcript Study'),
     ('level', '18', 'Below lowest reading level', '12th grade', 1, '1992', '2024', col(LEVEL, 1, 'year', 'boys_percent'), col(LEVEL, 1, 'year', 'girls_percent'), 'yes', LEVEL, 'table 1', 'Education Department, NAEP, grade 12'),
     ('date', '18', 'Never go out on a date', '12th grade', 1, '1976', '2024', col(DATE, 1, 'year', 'boys_percent'), col(DATE, 1, 'year', 'girls_percent'), 'no, a university survey paid for by Washington', DATE, 'table 1', 'University of Michigan, Monitoring the Future, counted by V. Singh, New York University, with an AI program'),
     ('friend', '18', 'Saw a friend or neighbor that day', 'ages 15 to 24', -1, '2003 to 2005', '2023 to 2025', col(FRIEND, 2, 'years', 'saw_a_friend_percent', sex='men'), col(FRIEND, 2, 'years', 'saw_a_friend_percent', sex='women'), 'yes', FRIEND, 'table 2', 'Bureau of Labor Statistics, American Time Use Survey'),
     ('license', '20', "No driver's license", 'ages 20 to 24', 1, '1980', '2024', col(LICENSE, 1, 'year', 'men_percent'), col(LICENSE, 1, 'year', 'women_percent'), 'yes', LICENSE, 'table 1', 'Federal Highway Administration, table DL-220; Census Bureau'),
     ('degree', '22', "Men among bachelor's degrees", 'new graduates', -1, '1970', '2024', deg[0], deg[1], 'yes', DEGREE, 'table 1', 'National Center for Education Statistics'),
     ('parents', '25', 'Live with their parents', 'ages 25 to 34', 1, '1970', '2026', col(HOME, 2, 'year', 'men_percent'), col(HOME, 2, 'year', 'women_percent'), 'yes', HOME, 'table 2', 'Census Bureau, table AD-1'),
     ('prime', '25 to 54', 'No job and not looking', 'ages 25 to 54', 1, '1955', '2026', col(PRIME, 1, 'year', 'no_job_not_looking_percent'), {}, 'yes', PRIME, 'table 1', 'Current Population Survey, from the OECD file'),
     ('wed', '40', 'Never married', 'ages 35 to 44', 1, '1970', '2025', col(WED, 1, 'year', 'percent'), wed_women(), 'yes', WED, 'tables 1 and 2', 'Census Bureau, census of 1970 and American Community Survey'),
    ]
SAME, FURTHER, GAINED, NONE = 'girls lost about as much or more', 'boys lost more', 'boys lost, girls gained', "no number for girls on our page"
def sort(r):
    """Loss in points, boys less girls. Up to 4 points apart counts as about the same."""
    k, sign, a, b, boys, girls = r[0], r[4], r[5], r[6], r[7], r[8]; lb = sign * (boys[b] - boys[a])
    if k == 'father':  # no first number by sex: boys and girls are compared in 2026 alone
        b26 = next(float(x['no_father_at_home_percent']) for x in tsv(FATHER, 2) if (x['group'], x['age']) == ('boys', '0 to 17')); return lb, None, None, SAME if abs(girls[b] - b26) <= 4 else FURTHER
    if not girls: return lb, None, None, NONE
    lg = sign * (girls[b] - girls[a]); d = lb - lg
    return lb, lg, d, SAME if d <= 4 else GAINED if lg < 0 else FURTHER
def worst(r): y, p = max(((y, p) for y, p in r[7].items() if y[:4] >= r[5][:4]), key=lambda x: r[4] * x[1]); return p, y
# Whole numbers for card and text. Half goes up; where our page printed from more digits than its table shows, its whole number holds.
PRINTED = {('friend', 8, '2003 to 2005'): 44}
def whole(r, s, y):
    if r[0] == 'wed' and s == 7: x = next(x for x in tsv(WED, 1) if x['year'] == y); return int(100 * int(x['never_married']) / int(x['men_35_to_44']) + .5)
    if r[0] == 'parents': x = next(x for x in tsv(HOME, 2) if x['year'] == y); w = 'men' if s == 7 else 'women'; return int(100 * int(x[w + '_with_parents_thousands']) / int(x[w + '_thousands']) + .5)
    if r[0] == 'prime': x = next(x for x in tsv(PRIME, 1) if x['year'] == y); return int(float(x['no_job_not_looking_percent']) + .5)
    return PRINTED.get((r[0], s, y), int(r[s][y] + .5))
f1 = lambda x: '' if x is None else f'{x:.1f}'
def others():
    m = {r['number']: r for r in tsv(DEGREE, 2)}; ch, cw = col(CHURCH, 1, 'year', 'men_every_week_or_nearly_percent'), col(CHURCH, 1, 'year', 'women_every_week_or_nearly_percent')
    out = [['what', 'unit', 'then', 'now', 'boys_then', 'boys_now', 'girls_then', 'girls_now', 'page']]
    for n, w in (('11', 'In college by October after finishing high school'), ('16', 'In the labor force, ages 25 to 54')): r = m[n]; out.append([w, 'percent', r['first_year'], r['newest_year'], r['men_first'], r['men_newest'], r['women_first'], r['women_newest'], DEGREE])
    out.append(['At religious services every week or nearly every week, 18 and older', 'percent', '1972', '2024', f1(ch['1972']), f1(ch['2024']), f1(cw['1972']), f1(cw['2024']), CHURCH])
    sv = col(SERVED, 1, 'year', 'percent'); out.append(['Had served in the military, 18 and older', 'percent', '1970', '2025', f1(sv['1970']), f1(sv['2025']), '', '', SERVED])
    for c, w in (('law', 'Law degrees'), ('medicine', 'Medical degrees (M.D.)')):
        g = {r['school_year_ending']: r for r in tsv(LAW, 1)}; out.append([w, 'people', '1970', '2024'] + [g[y][f'{c}_{s}'] for s in ('men', 'women') for y in ('1970', '2024')] + [LAW])
    d = {r['year']: r for r in tsv(DEATH, 1)}; out.append(['Killed at work', 'people', '1992', '2024'] + [d[y][s] for s in ('men', 'women') for y in ('1992', '2024')] + [DEATH])
    o = tsv(OFFICE, 2); out.append(['Health offices that federal law orders', 'offices', '', '2026', '', sum(r['for'] == 'men' and r['ordered_by_law'] == 'yes' for r in o), '', sum(r['for'] == 'women' and r['ordered_by_law'] == 'yes' for r in o), OFFICE])
    return out
def tables():
    R = rows(); one = [['order', 'age_in_his_life', 'what', 'who', 'then', 'now', 'boys_or_men_then_percent', 'boys_or_men_now_percent', 'girls_or_women_then_percent', 'girls_or_women_now_percent', 'worst_since_percent', 'worst_year', 'federal_count', 'page_of_ours', 'table_there', 'source_there']]
    two = [['order', 'what', 'boys_lost_points', 'girls_lost_points', 'boys_lost_more_by_points', 'sorted']]
    for i, r in enumerate(R, 1):
        a, b = r[5], r[6]; w = worst(r); one.append([i, r[1], r[2], r[3], a, b, f1(r[7][a]), f1(r[7][b]), f1(r[8].get(a)), f1(r[8].get(b)), f1(w[0]), w[1], r[9], r[10], r[11], r[12]]); s = sort(r); two.append([i, r[2], f1(s[0]), f1(s[1]), f1(s[2]), s[3]])
    T = {'1_fourteen_losses_then_and_now.tsv': one, '2_the_same_for_girls_or_not.tsv': two, '3_counted_but_not_on_the_card.tsv': others()}
    return {k: '\n'.join('\t'.join(map(str, x)) for x in v) + '\n' for k, v in T.items()}
def check():
    bad = []
    def ok(what, got, want): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x, True)
    R = {r[0]: r for r in rows()}; L = list(R.values()); v = lambda k, s=7: (whole(R[k], s, R[k][5]), whole(R[k], s, R[k][6])); one = lambda k, i: round(100 / R[k][7][R[k][i]])
    ok('fourteen rows', len(L), 14)
    want = {'father': (11, 25), 'teachers': (16, 11), 'scouts': (21, 4), 'reading': (30, 11), 'job': (52, 30), 'shop': (38, 22), 'level': (25, 37), 'date': (15, 54), 'friend': (49, 29), 'license': (7, 22), 'degree': (57, 42), 'parents': (9, 20), 'prime': (3, 10), 'wed': (8, 31)}
    for k, w in want.items(): ok(f'boys, {R[k][2]}', v(k), w)
    gw = {'reading': (41, 17), 'job': (45, 32), 'shop': (5, 3), 'level': (16, 27), 'date': (16, 54), 'friend': (44, 23), 'license': (15, 24), 'degree': (43, 58), 'parents': (7, 16), 'wed': (6, 26)}
    for k, w in gw.items(): ok(f'girls, {R[k][2]}', v(k, 8), w)
    ok('no father: 1 in, then and now', (one('father', 5), one('father', 6)), (9, 4)); ok('girls with no father, 2026', round(R['father'][8]['2026']), 25)
    ok('Scouts: 1 in, then and now', (one('scouts', 5), one('scouts', 6)), (5, 26)); ok('never date, 1976: 1 in', one('date', 5), 7); ok('never married: 1 in, 1970', one('wed', 5), 13)
    ok('reading for fun fell by more than half', R['reading'][7]['2025'] < R['reading'][7]['1984'] / 2, True); ok('reading level 2024, more than a third', R['level'][7]['2024'] > 100 / 3, True)
    ok('not looking: 1 in, 2026, and of 100 in 1955', (one('prime', 6), round(R['prime'][7]['1955'])), (10, 3)); ok('almost 1 in 3 never married', 30 < R['wed'][7]['2025'] < 33.3, True)
    s = [sort(r)[3] for r in L]; ok('sorted: the same, boys more, girls gained, no number', [s.count(x) for x in (SAME, FURTHER, GAINED, NONE)], [7, 3, 1, 3])
    ok('the three that part the most', [r[0] for r in sorted((r for r in L if sort(r)[2] is not None), key=lambda r: -sort(r)[2])[:3]], ['degree', 'shop', 'job'])
    ok('not one is back where it was', [r[0] for r in L if sort(r)[0] <= 0], []); ok('the newest year of each table is used', [r[0] for r in L if r[6] != list(r[7])[-1]], [])
    ok('off the worst year by at least a point', [r[0] for r in L if abs(worst(r)[0] - r[7][r[6]]) >= 1], ['father', 'reading', 'job', 'date', 'friend', 'license', 'parents', 'prime'])
    ok('license, jobs and shop: a smaller share than then', all(sort(R[k])[0] > 0 for k in ('license', 'job', 'shop')), True); ok('federal counts', sum(r[9] == 'yes' for r in L), 12); ok('girls ahead of boys at work now', R['job'][8]['2026'] > R['job'][7]['2026'], True); ok('boys ahead in 1979', R['job'][8]['1979'] < R['job'][7]['1979'], True)
    d = {(r['school_year_ending'], r['level']): r for r in tsv(DEGREE, 1)}; a, b = d['1970', "Bachelor's"], d['2024', "Bachelor's"]; ok("more men earn a bachelor's degree, women's number grew faster", int(b['men']) > int(a['men']) and int(b['women']) / int(a['women']) > int(b['men']) / int(a['men']), True)
    for o in others()[1:]:
        if o[0].startswith(('Law', 'Medical')): ok(o[0] + ': more men than in 1970, and women the majority', int(o[5]) > int(o[4]) and int(o[7]) > int(o[5]) and int(o[6]) < int(o[4]), True)
        if o[0].startswith('In the labor'): ok(o[0] + ', 1980 to 2025, men down and women up', o[4:8], ['94.2', '89.4', '64.0', '77.8'])
        if o[0].startswith('In college'): ok(o[0], o[4:8], ['55.2', '55.4', '48.5', '69.5'])
        if o[0].startswith('Health'): ok(o[0], (o[5], o[7]), (0, 8))
    w = {r['answer']: float(r['percent_of_men_not_looking']) for r in tsv(PRIME, 2) if r['year'] == '2026'}; ok('not looking in 2026: ill or disabled, home or family, in school', (w['ill or disabled'], w['taking care of house or family'], w['in school']), (43.5, 17.3, 12.3))
    m = {r['number']: r for r in tsv(DEGREE, 2)}; ok('boys ahead in math at 9, 13 and 12th grade', all(float(m[n]['men_newest']) > float(m[n]['women_newest']) for n in ('3', '5', '7')), True); ok('men ahead in pay, full time all year', float(m['18']['men_newest']) > float(m['18']['women_newest']), True)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
