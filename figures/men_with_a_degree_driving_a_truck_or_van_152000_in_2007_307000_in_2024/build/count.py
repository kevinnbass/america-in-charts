#!/usr/bin/env python3
"""Men with a degree who drive a truck or van: makes the tables from sources/ and checks the numbers of the page and the cards.
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables and with the numbers in words; exit 1 on any difference"""
import csv, os, sys, math
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/sources/{n}', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t'))
E = {(int(q['year']), q['group']): [int(q['estimate'])] + [int(q[f'r{i}']) for i in range(1, 81)] for q in tsv('employed_graduates_by_year.tsv')}
N = {(int(q['year']), q['group']): int(q['people_in_the_sample']) for q in tsv('employed_graduates_by_year.tsv')}
YEARS = sorted({y for y, _ in E})
T, TN, EL, ME, DE, MA = ('men_degree_' + x for x in ('truck_or_van_drivers', 'truck_or_van_drivers_born_american', 'electrical_engineers', 'mechanical_engineers', 'dentists', 'all_jobs'))
ND, SE, LA, WA = 'men_no_degree_truck_or_van_drivers', 'women_degree_secretaries', 'women_degree_lawyers_judges', 'women_degree_all_jobs'
def n(y, g): return E[y, g][0]
def margin(v): return 1.645 * math.sqrt(4 / 80 * sum((x - v[0]) ** 2 for x in v[1:]))   # 90 percent, the Census Bureau's own method
def moe(y, g): return margin(E[y, g])
def z(y, a, b): d = [p - q for p, q in zip(E[y, a], E[y, b])]; return d[0] / (margin(d) / 1.645)
def per1000(y, a, b): return 1000 * n(y, a) / n(y, b)
def share(y): return 100 * n(y, T) / (n(y, T) + n(y, ND))
def median(year, group):
    r = sorted((int(q['dollars_as_in_the_file']) * int(q['price_factor_millionths']) / 1e6, int(q['men'])) for q in PAY if int(q['year']) == year and q['group'] == group); half = sum(w for _, w in r) / 2; s = 0
    for p, w in r:
        s += w
        if s >= half: return round(p)
PAY = tsv('pay_of_full_time_men.tsv'); W, O, A = 'drivers_with_degree', 'drivers_without_degree', 'all_men_with_degree'
def sample(y, g): return sum(int(q['people_in_the_sample']) for q in PAY if int(q['year']) == y and q['group'] == g)
def tables():
    t = {'1_men_with_a_degree_by_job.tsv': [['year', 'truck_or_van_drivers', 'margin_90_percent', 'born_american', 'margin_90_percent', 'electrical_engineers', 'margin_90_percent', 'mechanical_engineers', 'margin_90_percent', 'dentists', 'margin_90_percent', 'people_in_the_sample_drivers']] + [[y] + [x for g in (T, TN, EL, ME, DE) for x in (n(y, g), f'{moe(y, g):.0f}')] + [N[y, T]] for y in YEARS],
         '2_shares.tsv': [['year', 'men_with_a_degree_at_work', 'of_1000_drive_a_truck_or_van', 'all_men_who_drive_a_truck_or_van', 'percent_of_them_with_a_degree', 'women_with_a_degree_at_work', 'of_1000_are_secretaries', 'secretaries', 'lawyers_or_judges']] + [[y, n(y, MA), f'{per1000(y, T, MA):.1f}', n(y, T) + n(y, ND), f'{share(y):.1f}', n(y, WA), f'{per1000(y, SE, WA):.1f}', n(y, SE), n(y, LA)] for y in YEARS],
         '3_typical_pay_full_time_men.tsv': [['year', 'group', 'median_dollars', 'people_in_the_sample']] + [[y, g, median(y, g), sample(y, g)] for y in (2022, 2023, 2024) for g in ((W, O, A) if y == 2024 else (W, O))]}
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in t.items()}
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for k, x in tables().items():
        with open(f'{ROOT}/tables/{k}', encoding='utf-8') as f: ok('table ' + k, f.read() == x)
    ok('the years', YEARS, [y for y in range(2007, 2025) if y != 2020])
    ok('drivers, 2007 and 2024', (n(2007, T), n(2024, T)), (151721, 307145)); ok('times as many', f'{n(2024, T) / n(2007, T):.2f}', '2.02')
    ok('margins', [f'{moe(y, T):.0f}' for y in (2007, 2024)], ['7782', '13040'])
    ok('born American, 2007 and 2024', (n(2007, TN), n(2024, TN)), (112230, 197109)); ok('growth of that in percent', f'{100 * (n(2024, TN) / n(2007, TN) - 1):.0f}', '76')
    ok('all men with a degree at work grew by percent', f'{100 * (n(2024, MA) / n(2007, MA) - 1):.0f}', '43'); ok('men without a degree in the job, percent', f'{100 * (n(2024, ND) / n(2007, ND) - 1):.0f}', '10')
    ok('electrical engineers, dentists, mechanical engineers 2024', (n(2024, EL), n(2024, DE), n(2024, ME)), (218167, 118123, 284918))
    ok('drivers per dentist, 2007 and 2024', [f'{n(y, T) / n(y, DE):.1f}' for y in (2007, 2024)], ['1.2', '2.6'])
    ok('distance in standard errors, 2024: electrical, dentists, mechanical', [f'{z(2024, T, g):.1f}' for g in (EL, DE, ME)], ['8.5', '20.6', '2.1'])
    ok('years in which mechanical engineers were more', [y for y in YEARS if n(y, ME) > n(y, T)], [2007, 2008, 2010, 2022])
    ok('of 1,000 men with a degree, drivers', [f'{per1000(y, T, MA):.1f}' for y in (2007, 2024)], ['6.8', '9.6']); ok('of 1,000 women with a degree, secretaries', [f'{per1000(y, SE, WA):.1f}' for y in (2007, 2024)], ['28.1', '19.1'])
    ok('drivers with a degree, percent', [f'{share(y):.1f}' for y in (2007, 2024)], ['4.8', '8.6'])
    ok('women 2024: secretaries, lawyers or judges', (n(2024, SE), n(2024, LA)), (657265, 521795))
    ok('typical pay with and without a degree', [(median(y, W), median(y, O)) for y in (2022, 2023, 2024)], [(52116, 52116), (54034, 54034), (55839, 55839)]); ok('typical pay, all men with a degree', median(2024, A), 101525)
    pub = {int(q['year']): (int(q['men']), int(q['margin_90_percent'])) for q in tsv('published_tables_all_male_drivers.tsv')}; ok('all male drivers of 2024 lie within the margin of the printed table', abs(n(2024, T) + n(2024, ND) - pub[2024][0]) <= pub[2024][1])
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for k, x in tables().items():
        with open(f'{ROOT}/tables/{k}', 'w', encoding='utf-8') as f: f.write(x)
