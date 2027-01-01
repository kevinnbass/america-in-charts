#!/usr/bin/env python3
"""Women 25 to 29 who had never given birth: makes the tables from the saved federal files and tests every number that is used.
  python3 build/count.py            writes tables/*.tsv, then tests
  python3 build/count.py --check    writes nothing; fails (exit 1) when a number or a table has changed
Python 3, standard library only. Reads only sources/."""
import csv, html, os, re, sys, zipfile
import xml.etree.ElementTree as E
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S, T = os.path.join(ROOT, 'sources'), os.path.join(ROOT, 'tables')
M = '{http://schemas.openxmlformats.org/spreadsheetml/2006/main}'
def sheet(name):
    """rows of the first sheet as {column letter: text or number}"""
    z = zipfile.ZipFile(f'{S}/{name}'); ss = [''.join(t.text or '' for t in s.iter(M + 't')) for s in E.fromstring(z.read('xl/sharedStrings.xml'))]; out = []
    for r in E.fromstring(z.read('xl/worksheets/sheet1.xml')).iter(M + 'row'):
        d = {}
        for c in r:
            v = c.find(M + 'v')
            if v is not None: d[re.sub(r'\d', '', c.get('r'))] = ss[int(v.text)] if c.get('t') == 's' else float(v.text)
        out.append(d)
    return out
def year(x):
    m = re.match(r'\s*((?:18|19|20)\d\d)', str(x)); return int(m[1]) if m else None
AGES = {'H': '25 to 29', 'I': '30 to 34', 'J': '35 to 39', 'K': '40 to 44', 'L': '45 to 50'}
def h1():
    """share who never gave birth, and number of women, by year and age"""
    part, a = '', {}
    for d in sheet('census_h1.xlsx'):
        t = str(d.get('A', ''))
        if t.startswith(('PERCENT CHILDLESS', 'BIRTHS IN', 'NUMBER OF WOMEN')): part = t[:6]
        elif part and year(t) and len(d) > 3: a[part, year(t)] = {n: d[c] for c, n in AGES.items() if isinstance(d.get(c), float)}
    return {y: v for (p, y), v in a.items() if p == 'PERCEN'}, {y: v for (p, y), v in a.items() if p == 'NUMBER'}
def income():
    """median income of households whose head is 25 to 34; the first row of a year is the newest method"""
    on, a = False, {}
    for d in sheet('census_h10_income_by_age.xlsx'):
        t = str(d.get('A', ''))
        if re.match(r'\d\d to \d\d Years|65 Years', t): on = t.startswith('25 to 34')
        elif on and year(t) and isinstance(d.get('C'), float): a.setdefault(year(t), d['C'])
    return a
def price():
    a = {}
    for d in sheet('census_new_house_prices.xlsx'):
        y = year(d.get('A', '')) if 'A' in d else None
        if y and isinstance(d.get('B'), float) and len(str(d['A']).split('.')[0].strip()) == 4: a.setdefault(y, d['B'])
    return a
def tuition():
    """public four-year colleges: tuition and required fees, in 2023-24 dollars"""
    on, a = False, {}
    for tr in re.findall(r'<tr.*?</tr>', open(f'{S}/nces_digest_330_10.html', encoding='utf-8', errors='replace').read(), re.S):
        c = [re.sub(r'\s+', ' ', html.unescape(re.sub('<[^>]+>', ' ', x))).strip() for x in re.findall(r'<t[dh].*?</t[dh]>', tr, re.S)]; c = [x for x in c if x]
        if c and c[0].endswith('institutions') and len(c) == 1: on = c[0].startswith('Public')
        elif on and c and re.match(r'\d{4}-\d\d', c[0]) and len(c) == 25: a[c[0][:7]] = (int(re.sub(r'\D', '', c[5])), int(re.sub(r'\D', '', c[17])))
    return a
def marriage():
    a = {}
    for r in csv.reader(open(f'{S}/census_ms2.csv', encoding='utf-8', errors='replace')):
        if len(r) > 2 and year(r[0]) and re.match(r'\d\d\.\d$', r[2]): a.setdefault(year(r[0]), (float(r[1]), float(r[2])))
    return a
def tables():
    p, n = h1(); ys = sorted(p); t = {}; f = lambda d, k: f'{d[k]:.1f}' if k in d else ''
    t['1_never_given_birth_by_age.tsv'] = [['year', *[f'women_{a.replace(" ", "_")}_percent' for a in AGES.values()], 'women_25_to_29_thousands']] + [[y, *[f(p[y], a) for a in AGES.values()], f'{n[y]["25 to 29"]:.0f}'] for y in ys]
    i, h = income(), price()
    t['2_new_house_in_years_of_young_household_income.tsv'] = [['year', 'median_price_new_house', 'median_income_household_head_25_to_34', 'years_of_income']] + [[y, f'{h[y]:.0f}', f'{i[y]:.0f}', f'{h[y] / i[y]:.2f}'] for y in sorted(i) if y in h]
    t['3_tuition_public_four_year_college.tsv'] = [['school_year', 'tuition_and_fees_dollars_of_the_year', 'tuition_and_fees_2023_24_dollars']] + [[k, *v] for k, v in sorted(tuition().items())]
    t['4_median_age_at_first_marriage.tsv'] = [['year', 'men', 'women']] + [[y, *v] for y, v in sorted(marriage().items()) if y >= 1947]
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in t.items()}
def test():
    bad = 0
    def ok(what, got, want):
        nonlocal bad; good = got == want; bad += not good; print('OK ' if good else 'BAD', what, got, '' if good else f'expected {want}')
    p, n = h1(); ys = sorted(p); a = '25 to 29'
    ok('women 25 to 29, never given birth, 1976 and 2024', (p[1976][a], p[2024][a]), (30.8, 63.0))
    ok('women 30 to 34', (p[1976]['30 to 34'], p[2024]['30 to 34']), (15.6, 40.3)); ok('women 35 to 39', (p[1976]['35 to 39'], p[2024]['35 to 39']), (10.5, 23.2)); ok('women 40 to 44', (p[1976]['40 to 44'], p[2024]['40 to 44']), (10.2, 18.8))
    ok('women 45 to 50, first asked in 2012', (min(y for y in ys if '45 to 50' in p[y]), p[2012]['45 to 50'], p[2024]['45 to 50']), (2012, 16.8, 14.9))
    ok('number of surveys', len(ys), 28); ok('under half in every survey to 2014, over half in every one since 2016', max(p[y][a] for y in ys if y <= 2014) < 50 < min(p[y][a] for y in ys if y >= 2016), True)
    ok('2024 is the highest of all, 1976 the lowest', (max(ys, key=lambda y: p[y][a]), min(ys, key=lambda y: p[y][a])), (2024, 1976))
    ok('since the processing change of 2012', (p[2012][a], p[2024][a]), (49.4, 63.0))
    # second way, 2024: the count of mothers in the detailed table
    r = next(d for d in sheet('census_2024_table_2.xlsx') if str(d.get('A', '')).startswith('25 to 29')); ok('second way, 2024: women less mothers, over women', round(100 * (r['B'] - r['E']) / r['B'], 1), 63.0)
    # second way, 1976: married and single women put together from the report printed in 1977; 1970 the same way from the census
    q = {int(d['year']): d for d in csv.DictReader(open(f'{S}/report_1976_rows.tsv', encoding='utf-8'), delimiter='\t')}
    g = lambda d: (float(d['ever_married_thousands']) * float(d['ever_married_childless_percent']) + float(d['single_thousands']) * float(d['single_childless_percent'])) / float(d['women_25_to_29_thousands'])
    ok('second way, 1976: within 0.2 points of the table', abs(g(q[1976]) - p[1976][a]) < .2, True); ok('1970 from the census', round(g(q[1970]), 1), 23.7)
    i, h = income(), price(); ok('new house, price 1976 and 2025', (h[1976], h[2025]), (44200, 417400)); ok('young household, income 1976 and 2025', (i[1976], i[2025]), (14000, 94880)); ok('years of income', (round(h[1976] / i[1976], 1), round(h[2025] / i[2025], 1)), (3.2, 4.4))
    c = tuition(); ok('tuition, 2023-24 dollars', (c['1976-77'][1], c['2023-24'][1]), (3252, 9872)); ok('tuition tripled', 3 <= 9872 / 3252 < 3.1, True)
    m = marriage(); ok('women, median age at first marriage 1976 and 2026', (m[1976][1], m[2026][1]), (21.3, 28.6))
    return bad
if __name__ == '__main__':
    t = tables(); bad = 0
    if '--check' in sys.argv:
        for n, x in t.items():
            same = open(f'{T}/{n}', encoding='utf-8').read() == x; bad += not same; print('OK ' if same else 'BAD', 'table', n)
    else:
        os.makedirs(T, exist_ok=True)
        for n, x in t.items(): open(f'{T}/{n}', 'w', encoding='utf-8').write(x)
    bad += test(); print('ALL OK' if not bad else f'{bad} BAD'); sys.exit(1 if bad else 0)
