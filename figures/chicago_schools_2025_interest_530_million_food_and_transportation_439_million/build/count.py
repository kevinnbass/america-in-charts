#!/usr/bin/env python3
"""Interest against food and transportation in Chicago Public Schools: makes the tables from sources/ and checks the numbers of the page and the cards.
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables and with the numbers in words; exit 1 on any difference"""
import csv, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/sources/{n}', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t'))
TEN = {int(q['fiscal_year']): {k: int(v) for k, v in q.items() if k != 'fiscal_year'} for q in tsv('cps_report_2025_ten_years.tsv')}
ONE = {q['what']: int(q['number']) for q in tsv('cps_report_2025_single_numbers.tsv')}
BONDS = tsv('cps_report_2025_bonds.tsv')
FIFTY = [dict(q, pupils=int(q['V33']), interest=int(q['I86']), food=int(q['E11']), ride=int(q['V45'])) for q in tsv('federal_survey_2024_districts_of_50000_pupils.tsv')]
BIG = [q for q in FIFTY if q['pupils'] >= 100000]
YEARS = sorted(TEN)
def parts(y): return TEN[y]['interest_p128_129'], TEN[y]['food_services_p128_129'], TEN[y]['transportation_p182_183']
def per_dollar(y): i, f, t = parts(y); return i / (f + t)
def ratio(q): return q['interest'] / (q['food'] + q['ride'])
def tables():
    flag = lambda q: ', '.join(n for n, k in (('interest', 'FL_I86'), ('food', 'FL_E11'), ('transportation', 'FL_V45')) if q[k] == 'I') or 'none'
    t = {'1_chicago_ten_years.tsv': [['fiscal_year', 'interest_thousand', 'food_thousand', 'transportation_thousand', 'food_and_transportation_thousand', 'interest_per_dollar_of_food_and_transportation']] + [[y, *parts(y), sum(parts(y)[1:]), f'{per_dollar(y):.2f}'] for y in YEARS],
         '2_ten_biggest_districts_2024.tsv': [['district', 'pupils_fall_2023', 'interest_dollars', 'food_dollars', 'transportation_dollars', 'interest_per_dollar_of_food_and_transportation', 'estimated_by_the_survey']] + [[q['NAME'], q['pupils'], q['interest'], q['food'], q['ride'], f'{ratio(q):.2f}', flag(q)] for q in BIG[:10]],
         '3_bonds_by_purpose.tsv': [['purpose', 'bond_issues', 'principal_outstanding_june_30_2025_thousand']] + [[p, len(v), sum(v)] for p in ('Capital Improvement', 'Refunding', 'Capital Improvement/Refunding', 'Capital Improvement/Working Capital') for v in [[int(b['principal_outstanding_june_30_2025_thousand_dollars']) for b in BONDS if b['purpose'] == p]]]}
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in t.items()}
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    i, f, t = parts(2025)
    ok('2025 in thousands: interest, food, transportation, both', (i, f, t, f + t), (529509, 249213, 189454, 438667)); ok('in millions', [round(v / 1000) for v in (i, f, t, f + t)], [530, 249, 189, 439])
    ok('the same food and transportation on the other pages', (ONE['food_services_statement_of_expenditures'], ONE['student_transportation_fund_schedule']), (f, t))
    ok('interest to food alone', f'{i / f:.2f}', '2.12'); ok('per dollar 2025', f'{per_dollar(2025):.2f}', '1.21')
    ok('years in which interest was larger', [y for y in YEARS if per_dollar(y) > 1], list(range(2016, 2026))); ok('narrowest years', [f'{per_dollar(y):.2f}' for y in (2016, 2017)], ['1.02', '1.27'])
    a = [(q['interest_expense_accrual_p124_125'] - q['food_services_accrual_p124_125'] - q['transportation_p182_183']) > 0 for q in TEN.values()]; ok('larger in every year also by the accrual statement', all(a))
    ok('accrual 2025: interest, food', (ONE['interest_expense_statement_of_activities'], ONE['food_services_statement_of_activities']), (533822, 260757))
    ok('state aid into the debt service fund, percent', f"{100 * ONE['state_aid_into_the_debt_service_fund'] / ONE['state_aid_all_funds']:.1f}", '19.5')
    ok('grants for food, percent of its cost', f"{100 * ONE['grants_for_food_services'] / ONE['food_services_statement_of_activities']:.0f}", '98')
    ok('bond debt, billion', f"{ONE['bonds_with_accreted_interest_and_premiums_june_30_2025'] / 1e6:.1f}", '9.9'); ok('land, buildings, equipment, billion', f"{ONE['land_buildings_equipment_after_depreciation_june_30_2025'] / 1e3:.1f}", '7.3')
    ok('interest per student, dollars', round(i * 1000 / ONE['students_september_2024']), 1628); ok('lunches and breakfasts, million', f"{(ONE['lunches_served'] + ONE['breakfasts_served']) / 1e6:.1f}", '49.0')
    ok('bond issues, and those for refunding only', (len(BONDS), sum(b['purpose'] == 'Refunding' for b in BONDS)), (34, 13)); ok('principal of all bonds as printed, thousand', sum(int(b['principal_outstanding_june_30_2025_thousand_dollars']) for b in BONDS), 9083806)
    ok('largest first', [q['pupils'] for q in BIG], sorted((q['pupils'] for q in BIG), reverse=True)); ok('of the ten biggest, larger interest', [q['NAME'] for q in BIG[:10] if ratio(q) > 1], ['Chicago Public Schools Dist 299'])
    ok('Chicago in the federal survey', f'{ratio(BIG[3]):.2f}', '1.28'); ok('districts of 100,000 pupils and more, larger interest', (len(BIG), [q['NAME'] for q in BIG if ratio(q) > 1]), (27, ['Chicago Public Schools Dist 299', 'CYPRESS-FAIRBANKS ISD']))
    ok('districts of 50,000 pupils and more, larger interest', (len(FIFTY), sum(ratio(q) > 1 for q in FIFTY)), (90, 12)); ok('all meals 2020 and 2021, million', [f"{ONE[k] / 1e6:.1f}" for k in ('all_meals_2020', 'all_meals_2021')], ['58.4', '29.2'])
    ok('interest, percent of all spending of 9,682,950 thousand', f'{100 * i / 9682950:.1f}', '5.5')
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
