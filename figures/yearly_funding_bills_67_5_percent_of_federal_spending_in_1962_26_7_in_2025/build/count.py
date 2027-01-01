#!/usr/bin/env python3
"""Federal spending out of yearly funding bills, 1962 to 2025: makes the tables from the official workbooks in sources/ (Python 3 alone).
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables, the page and the numbers of the cards; exit 1 on any difference"""
import csv, hashlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import book
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); YEARS = list(range(1962, 2026))
B = {n: book.read(f'{ROOT}/sources/hist{n}.xlsx') for n in ('03z1', '08z2', '08z3', '15z1')}
ROW = {n: {str(v).strip(): int(k[1:]) for k, v in B[n].items() if re.fullmatch(r'A\d+', k)} for n in ('08z2', '08z3', '15z1')}
COL = {str(v).strip(): re.match('[A-Z]+', k)[0] for k, v in B['03z1'].items() if re.fullmatch(r'[A-Z]+2', k)}
def cell(n, col, y):
    v = B[n].get(f'{col}{ROW[n][str(y)]}'); return v if isinstance(v, float) else None
def num(n, col, y): return round(cell(n, col, y) or 0, 1)
def yearly(y): return num('08z3', 'C', y)
def health(y): return num('15z1', 'L', y)
KINDS = {'defense_yearly_bills': 'D', 'other_yearly_bills': 'E', 'social_security': 'I', 'medicare': 'J', 'medicaid': 'K', 'net_interest': 'O'}
def kinds(y):
    """shares of all federal spending by kind, percent (table 8.3); the last group is what is left, after receipts that are taken off"""
    k = {a: num('08z3', c, y) for a, c in KINDS.items()}; k['all_other_laws'] = round(sum(num('08z3', c, y) for c in 'LMN'), 1); return k
def func(row, y): return int(B['03z1'][COL[str(y)] + str(row)])
def defense(y): return func(4, y)
def interest(y): return func(22, y)
def tables():
    T = {'1_yearly_bills_and_health_programs_1962_2025.tsv': [['fiscal_year', 'yearly_funding_bills_percent', 'of_which_defense', 'of_which_other', 'other_laws_and_net_interest_percent', 'federal_health_programs_percent']] + [[y, yearly(y), num('08z3', 'D', y), num('08z3', 'E', y), num('08z3', 'F', y), health(y)] for y in YEARS],
         '2_where_the_money_went_1962_2025.tsv': [['fiscal_year'] + list(KINDS) + ['all_other_laws']] + [[y] + list(kinds(y).values()) for y in YEARS],
         '3_net_interest_and_national_defense_1962_2025.tsv': [['fiscal_year', 'net_interest_millions', 'national_defense_millions', 'interest_higher']] + [[y, interest(y), defense(y), 'yes' if interest(y) > defense(y) else 'no'] for y in YEARS],
         '4_yearly_bills_in_2017_dollars_1962_2025.tsv': [['fiscal_year', 'yearly_funding_bills_billions_of_fiscal_2017_dollars', 'all_spending_billions_of_fiscal_2017_dollars']] + [[y, num('08z2', 'C', y), num('08z2', 'B', y)] for y in YEARS]}
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in T.items()}
def page_rows():
    names = ['Defense, in the yearly bills', 'Everything else in the yearly bills', 'Social Security', 'Medicare', 'Medicaid', 'Net interest', 'All other laws, after receipts that are taken off']
    a, b = kinds(1962), kinds(2025)
    return [f'| {y} | {yearly(y)}% | {num("08z3", "F", y)}% | {health(y)}% |' for y in YEARS] + [f'| {n} | {a[k]}% | {b[k]}% |' for n, k in zip(names, a)]
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    with open(f'{ROOT}/sources.tsv', encoding='utf-8') as f: pins = {r['file_here']: r['sha256_of_the_file_here'] for r in csv.DictReader(f, delimiter='\t')}
    for n in sorted(os.listdir(f'{ROOT}/sources')):
        with open(f'{ROOT}/sources/{n}', 'rb') as f: ok('unchanged: ' + n, hashlib.sha256(f.read()).hexdigest() == pins.get(n))
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    with open(f'{ROOT}/README.md', encoding='utf-8') as f: page = f.read().splitlines()
    ok('rows of the two tables on the page', [l for l in page if re.match(r'\| .*\d%', l)] == page_rows())
    ok('yearly bills, 1962 and 2025', [yearly(y) for y in (1962, 2025)], [67.5, 26.7]); ok('other laws and interest', [num('08z3', 'F', y) for y in (1962, 2025)], [32.5, 73.3])
    ok('health programs, 1962 and 2025', [health(y) for y in (1962, 2025)], [2.1, 31.2])
    ok('the two halves make 100 percent, within 0.1', all(abs(yearly(y) + num('08z3', 'F', y) - 100) < .11 for y in YEARS))
    ok('the seven kinds make 100 percent, within 0.3', all(abs(sum(kinds(y).values()) - 100) < .31 for y in YEARS))
    ok('first year under half', next(y for y in YEARS if yearly(y) < 50), 1975); ok('lowest year', min(YEARS, key=yearly), 2021)
    ok('years in which the yearly bills rose', sum(yearly(y) > yearly(y - 1) for y in YEARS[1:]), 19); ok('years in which health fell', sum(health(y) < health(y - 1) for y in YEARS[1:]), 11)
    ok('first year health above the yearly bills', next(y for y in YEARS if health(y) > yearly(y)), 2016); ok('and above ever since', all(health(y) > yearly(y) for y in range(2016, 2026)))
    a, b = kinds(1962), kinds(2025); ok('defense, points lost of all points lost', [round(a['defense_yearly_bills'] - b['defense_yearly_bills'], 1), round(yearly(1962) - yearly(2025), 1)], [36.5, 40.8])
    ok('Social Security, Medicare, Medicaid and interest, percent of what ran outside the yearly bills in 2025', round(100 * sum(b[k] for k in ('social_security', 'medicare', 'medicaid', 'net_interest')) / num('08z3', 'F', 2025)), 82)
    ok('Medicare and Medicaid, percent of the health programs in 2025', round(100 * sum(num('15z1', c, 2025) for c in 'DEF') / num('15z1', 'B', 2025)), 76)
    ok('first year with Medicare', next(y for y in YEARS if cell('15z1', 'D', y)), 1966); ok('first year with defense health', next(y for y in YEARS if cell('15z1', 'C', y)), 1980)
    ok('years in which net interest was higher than defense', [y for y in YEARS if interest(y) > defense(y)], [2024, 2025]); ok('2024, millions', [interest(2024), defense(2024)], [879879, 873523])
    ok('yearly bills, billions of fiscal 2017 dollars', [num('08z2', 'C', y) for y in (1962, 2025)], [616.1, 1462.0]); ok('the year of those dollars', 'FY 2017' in B['08z2']['A1'])
    ok('the row after 2025 is an estimate', all(ROW[n]['2026 estimate'] == ROW[n]['2025'] + 1 for n in ROW))
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
