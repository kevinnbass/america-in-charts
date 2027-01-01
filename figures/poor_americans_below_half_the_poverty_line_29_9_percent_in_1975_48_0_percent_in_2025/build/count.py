#!/usr/bin/env python3
"""Share of poor Americans with income below half the poverty line, 1975 to 2025. Needs Python 3 only.
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again from sources/, compares with the tables, the table in README.md and the numbers in the text; exit 1 on any difference"""
import os, re, sys, zipfile
import xml.etree.ElementTree as ET
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def sheet(name):
    """{cell: value} of the first sheet of an Excel file"""
    with zipfile.ZipFile(f'{ROOT}/sources/{name}.xlsx') as z:
        words = [''.join(t.text or '' for t in s.iter() if t.tag.endswith('}t')) for s in ET.fromstring(z.read('xl/sharedStrings.xml'))]
        cells = {}
        for c in ET.fromstring(z.read('xl/worksheets/sheet1.xml')).iter():
            if c.tag.endswith('}c'):
                v = next((e.text for e in c if e.tag.endswith('}v')), None)
                if v is not None: cells[c.get('r')] = words[int(v)] if c.get('t') == 's' else v
    return cells
T3, T5, T6 = sheet('census_table_3_poverty_by_age'), sheet('census_table_5_ratio_of_income_to_poverty_level'), sheet('census_table_6_degrees_of_poverty')
R1, R14, R16 = (sheet(f'census_report_2025_table_{n}') for n in (1, 14, 16))
NOTE = {'2013 (6)': 'older income questions', '2013 (5)': 'new income questions', '2017': 'older processing', '2017 (4)': 'new processing'}
def rows():
    """one line for each year, two for 2013 and 2017; people in thousands"""
    out = []
    for i in range(58, 5, -1):
        a = T6[f'A{i}']
        assert a == T3[f'A{i + 3}'] == T5[f'A{i}'], a
        deep, poor, everyone = int(T6[f'C{i}']), int(T3[f'B{i + 3}']), int(T6[f'B{i}'])
        out.append(dict(year=int(a[:4]), note=NOTE.get(a, ''), deep=deep, poor=poor, all=everyone, share=100 * deep / poor, deep_all=float(T6[f'D{i}']), rate=100 * poor / everyone, rate5=float(T5[f'D{i}']),
                        old_poor=int(T3[f'P{i + 3}'])))
    return out
def series(): return {r['year']: r for r in rows() if not r['note'].startswith('older')}
def split(y):
    """percent of everyone: below half the line, from half up to the line, both together"""
    r = series()[y]; return 100 * r['deep'] / r['all'], 100 * (r['poor'] - r['deep']) / r['all'], 100 * r['poor'] / r['all']
def same_age():
    """2025 with people aged 65 and over as large a part of the poor as in 1975"""
    s = series(); w = s[1975]['old_poor'] / s[1975]['poor']; r = s[2025]; x = int(R14['C11'])
    return 100 * (w * x / r['old_poor'] + (1 - w) * (r['deep'] - x) / (r['poor'] - r['old_poor']))
def spm(): a, b = float(R16['B21']), float(R16['D21']); return a, a + b, 100 * a / (a + b)
def tables():
    t1 = [['income_year', 'method', 'poor_thousands', 'below_half_the_line_thousands', 'below_half_percent_of_the_poor', 'below_half_percent_of_everyone', 'poverty_rate_percent']]
    t1 += [[r['year'], r['note'], r['poor'], r['deep'], f"{r['share']:.2f}", f"{r['deep_all']:.1f}", f"{r['rate']:.1f}"] for r in rows()]
    t2 = [['income_year', 'below_half_the_line_percent_of_everyone', 'half_up_to_the_line_percent_of_everyone', 'poverty_rate_percent', 'below_half_thousands', 'half_up_to_the_line_thousands', 'everyone_thousands']]
    for y in (1975, 2025): r = series()[y]; t2.append([y] + [f'{v:.2f}' for v in split(y)] + [r['deep'], r['poor'] - r['deep'], r['all']])
    t3 = [['what', 'value'], ['2025 with the 1975 part of people aged 65 and over, percent', f'{same_age():.2f}'], ['supplemental measure 2025, below half the line, percent of everyone', f'{spm()[0]:.1f}'],
          ['supplemental measure 2025, below the line, percent of everyone', f'{spm()[1]:.1f}'], ['supplemental measure 2025, below half, percent of the poor, about', f'{spm()[2]:.0f}']]
    return {n: '\n'.join('\t'.join(map(str, r)) for r in t) + '\n' for n, t in (('1_below_half_the_line_every_year.tsv', t1), ('2_everyone_1975_and_2025.tsv', t2), ('3_cross_checks.tsv', t3))}
def readme_table():
    L = ['| Income of | Poor people, million | Below half the line, million | **Share of the poor** | Share of everyone below half | Poverty rate |', '|---|---:|---:|---:|---:|---:|']
    for r in rows(): L.append(f"| {r['year']}{', ' + r['note'] if r['note'] else ''} | {r['poor'] / 1000:.2f} | {r['deep'] / 1000:.2f} | **{r['share']:.1f}%** | {r['deep_all']:.1f}% | {r['rate']:.1f}% |")
    return '\n'.join(L)
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    with open(f'{ROOT}/README.md', encoding='utf-8') as f: ok('the table in README.md', readme_table() in f.read())
    s = series(); p = lambda y: f"{s[y]['share']:.1f}"
    ok('headings of the columns', [T6['C4'], T3['A4'], T3['B5'], T5['D5']], ['Below 0.50', 'All Races', 'Poverty population, all ages', '1.00'])
    ok('every year from 1975 to 2025', sorted(s) == list(range(1975, 2026))); ok('no number before 1975', all(T6[f'C{i}'] == 'N' for i in range(59, 75)))
    ok('1975 and 2025', [p(1975), p(2025)], ['29.9', '48.0'])
    ok('people, thousands', [s[y][k] for y in (1975, 2025) for k in ('deep', 'poor')], [7733, 25880, 16550, 34510])
    ok('the report of 2025 has the same counts', [int(R14['C7']), int(R1['H8'])], [16550, 34510])
    ok('below half in Table 6 and our division agree within 0.1 point', all(abs(100 * r['deep'] / r['all'] - r['deep_all']) < .1 for r in rows())); ok('years in which the poverty rate in Table 5 is not that of the counts (it has the two rates the other way round)', [(r['year'], r['rate5'], f"{r['rate']:.1f}") for r in rows() if abs(r['rate'] - r['rate5']) > .1], [(1985, 13.6, '14.0'), (1986, 14.0, '13.6')])
    ok('lowest and highest year', [min(s, key=lambda y: s[y]['share']), max(s, key=lambda y: s[y]['share'])], [1976, 2020]); ok('their shares', [f"{s[y]['share']:.2f}" for y in (1976, 2020)], ['28.09', '48.04'])
    d = [s[y]['share'] - s[y - 1]['share'] for y in range(1976, 2026)]; ok('years up and down', [sum(x > 0 for x in d), sum(x < 0 for x in d)], [28, 22])
    ok('other years in the text', [p(y) for y in (1990, 2010, 2019, 2024)], ['38.4', '44.3', '45.1', '46.8'])
    ok('everyone: below half, half up to the line, both', [[f'{v:.1f}' for v in split(y)] for y in (1975, 2025)], [['3.7', '8.6', '12.3'], ['4.9', '5.3', '10.2']])
    ok('everyone below half, highest year', [max(s, key=lambda y: s[y]['deep_all']), s[2010]['deep_all']], [2010, 6.7])
    ok('half up to the line, thousands', [s[y]['poor'] - s[y]['deep'] for y in (1975, 2025)], [18147, 17960]); ok('same part of older people', f'{same_age():.1f}', '48.5')
    ok('supplemental measure', [f'{v:.1f}' for v in spm()[:2]] + [f'{spm()[2]:.0f}'], ['4.2', '13.1', '32']); ok('margin of error of the 16.55 million', int(R14['D7']), 593)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
