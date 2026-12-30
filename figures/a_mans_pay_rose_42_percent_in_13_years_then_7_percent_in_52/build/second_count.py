#!/usr/bin/env python3
"""second_count.py: the numbers of text and card a second time, from another table, an older report or the raw survey file. Exit 1 when one differs."""
import csv, os, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H); sys.dont_write_bytecode = True
from xlsx_read import sheets
S = os.path.join(H, 'src', ''); T = os.path.join(H, '..', 'tables', ''); bad = 0
def ok(what, a, b, tol):
    global bad; good = abs(a - b) <= tol; bad += not good; print('ok  ' if good else 'DIFF', what, '|', round(a, 2), 'against', round(b, 2))
rows = lambda p: {list(r.values())[0]: r for r in csv.DictReader(open(p), delimiter='\t')}
t, sch, new = rows(T + '1_pay_1960_2025.tsv'), rows(T + '2_men_by_schooling_1973_2025.tsv'), rows(S + 'asec_2026.tsv')
# 1. the old printed reports, dollars of their time (P60-37, January 1962; P60-97, January 1975, table 61, page 133)
ok('men 1960, report of 1962', int(t['1960']['man_that_years_dollars']), 5368, 0); ok('women 1960, report of 1962', int(t['1960']['woman_that_years_dollars']), 3257, 0)
ok('men 1973, report of 1975 (the table of today rounds to 4 digits)', int(t['1973']['man_that_years_dollars']), 11186, 5)
# 2. the raw survey file of March 2026
ok('men 2025, own count', int(t['2025']['man_2025_dollars']), int(new['men, 15 and over']['median_earnings_2025']), 10); ok('women 2025, own count', int(t['2025']['woman_2025_dollars']), int(new['women, 15 and over']['median_earnings_2025']), 10)
# 3. the count by schooling: our earnings medians against Table P-24
p, sec = {}, None
for r in list(sheets(S + 'p24.xlsx').values())[0]:
    if r and r[0] and len(str(r[0])) > 4 and not any(isinstance(c, float) for c in r[1:]) and 'Educational' not in str(r[0]): sec = str(r[0]).strip()
    if r and str(r[0]).startswith('2025') and len(r) > 2: p.setdefault(sec, r[2])
for a, b in (('Total', 'men 25+, all'), ('Less than 9th grade', 'men 25+, elementary school, 8 years or fewer'), ('9th to 12th grade (no diploma)', 'men 25+, high school, no diploma'), ('High School Graduate (includes equivalency)', 'men 25+, high school diploma')):
    ok(f'2025 earnings, {a}, Table P-24', p[a], int(new[b]['median_earnings_2025']), 10)
bach = [k for k in p if k.lower().strip('.').startswith('bachelor') and 'more' not in k.lower()]; ok("2025 earnings, bachelor's degree, Table P-24", p[bach[0]], int(new["men 25+, bachelor's degree"]['median_earnings_2025']), 60)
p36 = [r for r in list(sheets(S + 'p36ar.xlsx').values())[0] if r and str(r[0])[:4] == '2025'][0]; ok('men 2025 income, Table P-36', p36[2], int(new['men, 15 and over']['median_income_2025']), 15)
# 4. the claims by hand
f = 67760 / 11190
ok('+42%', 42, 100 * (67760 / 47720 - 1), .5); ok('+7%', 7, 100 * (72380 / 67760 - 1), .5); ok('women +58%', 58, 100 * (60760 / 38380 - 1), .5); ok('women 1960 to 1973 +33%', 33, 100 * (38380 / 28960 - 1), .5)
ok('diploma 1973 in 2025 dollars', 72800, 12017 * f, 50); ok('diploma, less', 13100, 12017 * f - int(sch['High school diploma']['median_income_2025']), 50)
ok('years below 1973', 42, sum(int(r['man_2025_dollars']) < 67760 for y, r in t.items() if int(y) > 1973), 0)
ok('4 years of college 1973, percent of men working full time', 20, 100 * 9087 * .800 / (53699 * .666), .5); ok('4-year degree 2025, percent', 43, 100 * int(new['men 25+, 4-year degree or more']['thousands']) / int(new['men 25+, all']['thousands']), .6)
# output per hour, nonfarm business: 1973 to 1975 from the report of 2012 (table B-49), 1975 to 2025 from that of 2026 (table B-32); second way over 2005
ok('output per hour, times 1973', 56.3 / 55.7 * 117.734 / 46.328, 100 / 55.7 * 117.734 / 84.332, .1)
q = rows(T + '6_average_pay_with_benefits_and_output_per_hour.tsv'); v = lambda k: float(q[k]['times_1973_in_2025'])
ok('average pay with benefits, prices of output, times 1973 (second way: output times labor share)', v('Average pay with benefits, prices of output'), v('Output') * ((38.4 / 32.2) / (36.5 / 29.9) * (122.962 / 34.575) / (127.188 / 31.408)), .03)
# the PCE by hand: 1960 to 1973 inside the report of 2007; 1973 to 2025 joined at 1975, then at 1979 (reports of 2012 and 2026)
ok('PCE, 1960 to 1973 +44%', 44, 100 * (11190 / 5368 / (30.081 / 20.767) - 1), .5); ok('PCE, 1973 to 2025 +14%', 14, 100 * (72380 / 11190 / (32.198 / 26.913 * 126.923 / 26.860) - 1), .5); ok('PCE, joined at 1979', 14, 100 * (72380 / 11190 / (42.137 / 26.913 * 126.923 / 35.143) - 1), .7)
ok('years below 1973 by the PCE', 25, sum(float(r['man_against_1973_percent_by_the_PCE']) < 0 for y, r in t.items() if int(y) > 1973), 0)
ok('$385 more a week by 1973', 385, (67760 - 47720) / 52, .5); ok('$89 more a week by 2025', 89, (72380 - 67760) / 52, .5)
s7 = [100 * (72380 / int(t[str(y)]['man_2025_dollars']) - 1) for y in range(1970, 1980) if y != 1973]; ok('other years of the 1970s, least', 9, min(s7), .5); ok('other years of the 1970s, most', 17, max(s7), .5)
print('ALL OK' if not bad else f'{bad} DIFFER'); sys.exit(bool(bad))
