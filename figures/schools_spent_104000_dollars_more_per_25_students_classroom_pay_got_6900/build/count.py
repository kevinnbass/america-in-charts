#!/usr/bin/env python3
"""Where the new school money went: makes the tables from the official rows in sources/ (Python 3 alone).
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables, the page and the numbers of the cards; exit 1 on any difference"""
import csv, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def read(n):
    with open(f'{ROOT}/sources/{n}', encoding='utf-8', newline='') as f: return list(csv.DictReader(f, delimiter='\t'))
D = {(r['function'], r['kind']): r for r in read('digest_2025_table_236_60_per_pupil_2024_25_dollars.tsv')}
A, Z = '2000-01', '2022-23'; CUR = 'Current expenditures for public schools'
def v(f, k='all', y=Z): return int(D[f, k][y])
def up(f, k='all', a=A): return v(f, k) - v(f, k, a)
ONE = {r['what']: float(r['value']) for r in read('single_numbers.tsv')}
def groups():
    """the rise per pupil, 2000-01 to 2022-23, dollars of 2024-25, split into seven places that leave nothing out"""
    i, s, b = up('Instruction'), up('Instruction', 'Salaries'), up('Instruction', 'Employee benefits')
    return [('Classroom pay', 'salaries for instruction: teachers, aides, substitutes', s), ('Their benefits', 'pensions, health plans, payroll taxes', b),
            ('Rest of instruction', 'outside services, tuition, textbooks, supplies', i - s - b),
            ('Student and staff support', 'counselors, nurses, libraries, training', up('Student support') + up('Instructional staff support')),
            ('Offices', "principals' offices, district offices, business services", up('School administration') + up('General administration') + up('Other support services')),
            ('Buildings', 'cleaning, repair, energy', up('Operation and maintenance')),
            ('Buses, meals, other', 'transportation, food, enterprise operations', up('Student transportation') + up('Food services') + up('Enterprise operations'))]
F = read('school_district_finance_survey_2001_and_2024.tsv')
NAMES = {'3620580': 'New York City', '0622710': 'Los Angeles', '1200390': 'Miami-Dade', '1709930': 'Chicago', '3200060': 'Las Vegas (Clark County)', '1200180': 'Broward (Florida)', '1200870': 'Tampa (Hillsborough)', '1201440': 'Orlando (Orange)', '1201500': 'Palm Beach', '4823640': 'Houston'}
def share(r, y, how='plain'):
    g = lambda k: int(r[f'{k}_{y}']); pay, all_, other = g('Z33'), g('TCURELSC'), g('E13') - g('Z33') - g('V10')
    return 100 * {'plain': pay / all_, 'with_benefits': (pay + g('V10')) / all_, 'without_other_instruction': pay / (all_ - other), 'without_benefits': pay / (all_ - g('Z34')), 'without_both': pay / (all_ - other - g('Z34'))}[how]
HOW = ['plain', 'with_benefits', 'without_other_instruction', 'without_benefits', 'without_both']
TEN = F[:10]; S = {r['fall']: {k: int(x) for k, x in r.items() if k != 'fall'} for r in read('digest_2023_table_213_10_staff.tsv')}
PUP = {r['fall']: int(r['pupils']) for r in read('digest_2025_table_203_20_pupils.tsv')}
def grow(k): return 100 * (S['2022'][k] / S['2000'][k] - 1)
N = {(r['place'], r['year']): float(r['percent_below_basic']) for r in read('naep_math_grade_8_below_basic.tsv')}; PLACES = ['Large city', 'Chicago', 'Los Angeles', 'New York City', 'Philadelphia']; NY = sorted({y for _, y in N})
PAY = {r['school_year']: r for r in read('digest_2022_table_211_50_teacher_pay.tsv')}
FAC = {r['what'][-7:]: int(r['the_same_in_dollars_of_2024_25']) / int(r['current_spending_thousands_of_that_year']) for r in read('digest_2025_table_236_10_price_factors.tsv')}
ST = {r['what']: int(r['dollars']) for r in read('state_finance_survey_2024_united_states.tsv')}
OLD_PAY = int(PAY[A]['current_dollars']) * FAC[A]
def tables():
    tot = up(CUR); f = lambda x: f'{x:.1f}'
    T = {'1_where_the_new_money_went.tsv': [['where', 'what_it_is', 'more_per_pupil', 'more_per_25_pupils', 'percent_of_all']] + [[a, b, d, 25 * d, f(100 * d / tot)] for a, b, d in groups()] + [['All current spending', '', tot, 25 * tot, '100.0']],
         '2_ten_biggest_districts.tsv': [['district', 'pupils_2001', 'pupils_2024'] + [f'{h}_{y}' for h in HOW for y in (2001, 2024)]] + [[NAMES[r['leaid']], r['V33_2001'], r['V33_2024']] + [f(share(r, y, h)) for h in HOW for y in (2001, 2024)] for r in TEN],
         '3_other_first_years.tsv': [['from', 'current_spending_more_per_pupil', 'classroom_pay_more_per_pupil', 'percent']] + [['1990-91', v(CUR) - int(ONE['current spending per pupil 1990-91, dollars of 2024-25']), v('Instruction', 'Salaries') - int(ONE['salaries for instruction per pupil 1990-91, dollars of 2024-25'])]] + [[y, up(CUR, a=y), up('Instruction', 'Salaries', y)] for y in (A, '2009-10', '2010-11', '2018-19', '2019-20', '2020-21')],
         '4_staff_2000_2022.tsv': [['group', 'fall_2000', 'fall_2022', 'more', 'percent']] + [[k, S['2000'][k], S['2022'][k], S['2022'][k] - S['2000'][k], f(grow(k))] for k in S['2000']] + [['not_teachers'] + [S[y]['all_staff'] - S[y]['teachers'] for y in ('2000', '2022')] + [others(), f(100 * others() / (S['2000']['all_staff'] - S['2000']['teachers']))], ['pupils', PUP['2000'], PUP['2022'], PUP['2022'] - PUP['2000'], f(100 * (PUP['2022'] / PUP['2000'] - 1))]],
         '5_math_grade_8_below_basic.tsv': [['year'] + [p.lower().replace(' ', '_') for p in PLACES]] + [[y] + [f(N[p, y]) if (p, y) in N else '' for p in PLACES] for y in NY]}
    for r in T['3_other_first_years.tsv'][1:]: r.append(f(100 * r[2] / r[1]))
    return {k: '\n'.join('\t'.join(map(str, r)) for r in x) + '\n' for k, x in T.items()}
def others(): return (S['2022']['all_staff'] - S['2022']['teachers']) - (S['2000']['all_staff'] - S['2000']['teachers'])
def page_rows():
    o = [f'| {a} ({b}) | ${d:,} | ${25 * d:,} | {100 * d / up(CUR):.1f}% |' for a, b, d in groups()] + [f'| **All** | **${up(CUR):,}** | **${25 * up(CUR):,}** | 100% |']
    o += [f"| {NAMES[r['leaid']]} | {share(r, 2001):.1f} | {share(r, 2024):.1f} | {share(r, 2001, 'with_benefits'):.1f} | {share(r, 2024, 'with_benefits'):.1f} | {share(r, 2001, 'without_other_instruction'):.1f} | {share(r, 2024, 'without_other_instruction'):.1f} |" for r in TEN]
    for n, k in (('All staff', 'all_staff'), ('Teachers', 'teachers'), ('Classroom aides', 'instructional_aides'), ('Support staff', 'support_staff'), ('Principals and assistants', 'principals_and_assistants'), ('District administrative staff', 'district_administrative_staff'), ('Guidance counselors', 'guidance_counselors'), ('Librarians', 'librarians')): o.append(f"| {n} | {S['2000'][k]:,} | {S['2022'][k]:,} | {grow(k):+.1f}% |")
    o.append(f"| Pupils | {PUP['2000']:,} | {PUP['2022']:,} | {100 * (PUP['2022'] / PUP['2000'] - 1):+.1f}% |")
    return o + ['| ' + ' | '.join([y] + [f'{N[p, y]:.0f}' if (p, y) in N else '' for p in PLACES]) + ' |' for y in NY]
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    with open(f'{ROOT}/README.md', encoding='utf-8') as f: page = f.read()
    ok('rows missing on the page', [r for r in page_rows() if r not in page.splitlines()], [])
    ok('table rows on the page', sum(l.startswith('| ') for l in page.splitlines()), len(page_rows()) + 4)
    ok('more per pupil, all and classroom pay', (up(CUR), up('Instruction', 'Salaries')), (4158, 276)); ok('for 25 pupils', (25 * up(CUR), 25 * up('Instruction', 'Salaries')), (103950, 6900))
    ok('cents of each new dollar: pay; pay and benefits', (round(100 * 276 / 4158, 1), round(100 * (276 + up('Instruction', 'Employee benefits')) / 4158, 1)), (6.6, 35.4))
    ok('the seven places against the whole, rounding only', abs(sum(d for *_, d in groups()) - up(CUR)) <= 3); ok('offices against pay', round(groups()[4][2] / groups()[0][2], 2), 2.07)
    ok('of each dollar 2022-23: instruction, classroom pay', (round(100 * v('Instruction') / v(CUR), 1), round(100 * v('Instruction', 'Salaries') / v(CUR), 1)), (58.9, 35.4))
    ok('the same in 2023-24, state survey', (round(100 * ST['instruction, all (STE1)'] / ST['current spending (TE5)'], 1), round(100 * ST['salaries, instruction (E11)'] / ST['current spending (TE5)'], 1)), (58.6, 35.1))
    ok('parts of instruction add up', abs(sum(v('Instruction', k) for k in ('Salaries', 'Employee benefits', 'Purchased services', 'Tuition', 'Supplies', 'Textbooks', 'Other')) - v('Instruction')) <= 80)
    ok('average teacher pay 2000-01 in dollars of 2024-25, and the gap to 2024-25', (round(OLD_PAY), round(OLD_PAY - ONE['average teacher salary 2024-25, dollars'])), (78731, 4236))
    ok('ten biggest districts, falling, every way of counting', [sum(share(r, 2024, h) < share(r, 2001, h) for r in TEN) for h in HOW], [10] * 5)
    ok('the ten are the biggest', [int(r['V33_2024']) for r in F] == sorted((int(r['V33_2024']) for r in F), reverse=True) and len(TEN) == 10)
    ok('Los Angeles, New York, Chicago', [(round(share(r, 2001), 1), round(share(r, 2024), 1)) for r in (TEN[1], TEN[0], TEN[3])], [(45.9, 28.0), (49.5, 38.4), (44.7, 30.5)])
    ok('districts of 50,000 pupils or more, and falling', (len(F), sum(share(r, 2024) < share(r, 2001) for r in F)), (88, 80))
    ok('added from 2000 to 2022: teachers, others, others for each teacher', (S['2022']['teachers'] - S['2000']['teachers'], others(), round(others() / (S['2022']['teachers'] - S['2000']['teachers']), 2)), (287434, 798283, 2.78))
    ok('growth in percent: pupils, teachers, district administrative staff, librarians', (round(100 * (PUP['2022'] / PUP['2000'] - 1), 1), *(round(grow(k), 1) for k in ('teachers', 'district_administrative_staff', 'librarians'))), (5.1, 9.8, 94.7, -27.5))
    ok('math below Basic, large cities 2003, 2013, 2024; Philadelphia 2024', [round(N[p, y]) for p, y in (('Large city', '2003'), ('Large city', '2013'), ('Large city', '2024'), ('Philadelphia', '2024'))], [50, 35, 48, 62])
    c = [ONE[f'Chicago {k}, fiscal 2025, thousands'] for k in ('interest', 'food services', 'transportation')]; ok('Chicago: interest, food and transportation, millions', (round(c[0] / 1000, 1), round((c[1] + c[2]) / 1000, 1)), (529.5, 438.7))
    for t in ('$103,950', '$6,900', '6.6 cents', '35.4 cents', '58.9 cents', '58.6', '35.1', '$78,731', '$74,495', '94.8%', '$470', '$350', '$529.5 million', '$438.7 million', '798,283', '287,434', '80 of 88'): ok('on the page: ' + t, t in page)
    d = lambda x: f'${x:,}'; pay = ('Instruction', 'Salaries')
    for s in (f'spent {d(25 * up(CUR))} more a year', f'got {d(25 * up(*pay))} of it: {100 * up(*pay) / up(CUR):.1f} cents of each new dollar', f'went from {d(v(*pay, A))} to {d(v(*pay))} per student', f'went from {d(v(CUR, y=A))} to {d(v(CUR))}', f'instruction was {100 * v("Instruction") / v(CUR):.1f} cents', f'classroom pay alone was {100 * v(*pay) / v(CUR):.1f}',
              f'added {S["2022"]["teachers"] - S["2000"]["teachers"]:,} teachers and {others():,} other staff', f'which is {d(round(OLD_PAY))} in dollars of 2024-25', f'or {d(round(OLD_PAY) - 74495)} less', f'was {d(v(*pay, "2020-21"))} in 2020-21, in the same dollars, and {d(v(*pay))} two years later', f'{PUP["2000"] / S["2000"]["teachers"]:.1f} students per teacher in 2000 and {PUP["2022"] / S["2022"]["teachers"]:.1f} in 2022', 'It was 50% below Basic then, 35% in 2013 and 48% in 2024', 'They took $29,850 per 25 students', 'got 16.8 cents of each new dollar instead of 6.6'): ok('sentence on the page: ' + s, s in page)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
