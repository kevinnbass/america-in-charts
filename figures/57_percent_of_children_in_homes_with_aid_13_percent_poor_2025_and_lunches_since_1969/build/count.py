#!/usr/bin/env python3
"""School lunches and children in homes with aid: makes the tables from sources/ (Python 3 alone).
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables, the page and the official workbooks; exit 1 on any difference"""
import csv, hashlib, os, re, sys, zipfile
import xml.etree.ElementTree as E
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); S = ROOT + '/sources/'
def tsv(p):
    with open(p, encoding='utf-8', newline='') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
LUNCH = {int(r['fiscal_year']): r for r in tsv(S + 'usda_lunch_rows_1969_2026.tsv')}; KIDS = {int(r['year']): r for r in tsv(S + 'census_children_rows_1998_2025.tsv')}
def book(name):
    """rows of the first sheet of an official workbook, {row: {column: text}}"""
    n = '{http://schemas.openxmlformats.org/spreadsheetml/2006/main}'
    with zipfile.ZipFile(S + name) as z:
        t = [''.join(x.text or '' for x in s.iter(n + 't')) for s in E.fromstring(z.read('xl/sharedStrings.xml')).iter(n + 'si')]; out = {}
        for c in E.fromstring(z.read('xl/worksheets/sheet1.xml')).iter(n + 'c'):
            v = c.find(n + 'v')
            if v is not None: a = re.match(r'([A-Z]+)(\d+)', c.get('r')); out.setdefault(int(a[2]), {})[a[1]] = t[int(v.text)] if c.get('t') == 's' else v.text
    return out
def under18(name): return next(r for _, r in sorted(book(name).items()) if 'Under 18 years' in r.get('A', ''))
def poor():
    """percent of children in poverty by year; where the bureau prints a year twice, the upper row"""
    out = {}
    for _, r in sorted(book('census_hstpov3.xlsx').items()):
        m = re.match(r'(\d{4})\b', r.get('A', ''))
        if m and int(m[1]) not in out: out[int(m[1])] = float(r['E'])
    return out
POOR = poor(); ALL, BELOW = under18('census_pov08_2025_all_incomes.xlsx'), under18('census_pov08_2025_below_poverty.xlsx')
def lunch(y): return float(LUNCH[y]['percent_free_or_reduced'])
def aid(y): return float(KIDS[y]['in_home_with_aid_percent'])
def bare(y): return float(KIDS[y]['without_school_lunch_percent'])
def not_poor(): a, b = int(float(ALL['C'])), int(float(BELOW['C'])); return a, b, a - b, round(100 * (a - b) / a, 1)
def tables():
    T = {'1_school_lunches_1969_2026.tsv': [['fiscal_year', 'percent_free_or_reduced', 'full_price_millions_a_day', 'lunches_served_millions']] + [[y, lunch(y), LUNCH[y]['full_price_millions_a_day'], LUNCH[y]['lunches_served_millions'].replace(',', '')] for y in LUNCH],
         '2_children_in_homes_with_aid_1998_2025.tsv': [['year', 'in_a_home_with_aid_percent', 'without_school_lunch_percent', 'food_stamps_in_the_home_percent', 'medicaid_for_somebody_in_the_home_percent', 'poor_percent']] + [[y, aid(y), bare(y), KIDS[y]['food_stamps_percent'], KIDS[y]['medicaid_somebody_in_home_percent'], POOR[y]] for y in KIDS],
         '3_children_in_homes_with_aid_poor_and_not_poor_2025.tsv': [['in_homes_with_aid_thousands', 'of_them_poor_thousands', 'of_them_not_poor_thousands', 'not_poor_percent'], list(not_poor())]}
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in T.items()}
def page_rows(): return [f'| {y} | {aid(y)}% | {bare(y)}% | {POOR[y]}% |' for y in KIDS] + [f'| {y} | {lunch(y)}% |' for y in LUNCH]
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for r in tsv(ROOT + '/sources.tsv'):
        if r['file_here'].endswith(('.pdf', '.xlsx')):
            with open(S + r['file_here'], 'rb') as f: ok(r['file_here'] + ' is the official file', hashlib.sha256(f.read()).hexdigest() == r['sha256_of_the_official_file'])
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    with open(ROOT + '/README.md', encoding='utf-8') as f: page = f.read()
    ok('year rows on the page', [l for l in page.splitlines() if re.match(r'\| \d{4} \|', l)] == page_rows())
    ok('58 fiscal years, no gap', list(LUNCH) == list(range(1969, 2027))); ok('28 survey years, no gap', list(KIDS) == list(range(1998, 2026)))
    ok('percent agrees with children a day, within 1.1 points, without the two years of the footnote on waivers', all(abs(100 * sum(float(r[k]) for k in ('free_millions_a_day', 'reduced_price_millions_a_day') if r[k] != '1]') / float(r['total_millions_a_day']) - lunch(y)) < 1.1 for y, r in LUNCH.items() if y not in (2021, 2022)))
    ok('lunches 1969, 2010, 2014, 2026', [lunch(y) for y in (1969, 2010, 2014, 2026)], [15.1, 65.3, 71.6, 72.8])
    ok('full price, millions a day', [LUNCH[y]['full_price_millions_a_day'] for y in (1969, 2026)], ['16.5', '8.0'])
    ok('the row of 2025 is the official workbook', [float(ALL[c]) for c in 'BCDEF'] == [float(KIDS[2025][k]) for k in ('children_thousands', 'in_home_with_aid_thousands', 'in_home_with_aid_percent', 'without_school_lunch_thousands', 'without_school_lunch_percent')])
    ok('shares agree with the numbers, within 0.1', all(abs(100 * int(r['in_home_with_aid_thousands']) / int(r['children_thousands']) - aid(y)) <= .1 and abs(100 * int(r['without_school_lunch_thousands']) / int(r['children_thousands']) - bare(y)) <= .1 for y, r in KIDS.items()))
    ok('1998 and 2025: aid, aid without lunch, poor', [[f(y) for f in (aid, bare, POOR.get)] for y in (1998, 2025)], [[36.9, 26.1, 18.9], [56.5, 39.0, 13.4]])
    ok('poor children, both workbooks', [float(BELOW['B']), round(100 * float(BELOW['B']) / float(ALL['B']), 1)], [9607.0, 13.4])
    ok('in homes with aid: all, poor, not poor, percent', list(not_poor()), [40520, 8975, 31545, 77.9])
    ok('whole percent, from the numbers', [round(100 * int(KIDS[y]['in_home_with_aid_thousands']) / int(KIDS[y]['children_thousands'])) for y in (1998, 2025)], [37, 57])
    ok('highest years', [max(KIDS, key=aid), max(KIDS, key=bare), max(LUNCH, key=lunch)], [2021, 2014, 2021])
    w = {r['key']: r['passage'] for r in tsv(S + 'passages.tsv')}; ok('passages', [x in w[k] for k, x in (('formula_2020', '50.0 percent'), ('formula_rebate', '108.6'), ('births_2025', '0.387297'), ('summer_amount', '$40'), ('lunch_limit', '185 percent'), ('whole_school_first', 'July 1, 2011, 3 States'))], [True] * 6)
    ok('the page carries them', all(x in page for x in ('38.7%', '50.0%', '108.6%', '77.9%', '31,545,000')))
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(ROOT + '/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
