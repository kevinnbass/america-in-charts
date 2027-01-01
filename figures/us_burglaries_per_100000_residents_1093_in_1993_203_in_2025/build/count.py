#!/usr/bin/env python3
"""U.S. burglaries known to police, 1993 to 2025: takes the numbers out of the official workbook in sources/.
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables, the README, LIMITS.md and ALT.txt; exit 1 on any difference"""
import os, re, sys, zipfile
import xml.etree.ElementTree as ET
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BOOK = f'{ROOT}/sources/bjs_fbi_crime_in_the_united_states_1993_2025.xlsx'
def sheet(z, n):
    """every filled cell of one sheet, by its place (A5, AC37)"""
    text = [''.join(t.text or '' for t in s.iter() if t.tag.endswith('}t')) for s in ET.fromstring(z.read('xl/sharedStrings.xml'))]
    names = [s.get('name') for s in ET.fromstring(z.read('xl/workbook.xml')).iter() if s.tag.endswith('}sheet')]; out = {}
    for c in ET.fromstring(z.read(f'xl/worksheets/sheet{names.index(n) + 1}.xml')).iter():
        if c.tag.endswith('}c'):
            v = c.find('{*}v')
            if v is not None and v.text: out[c.get('r')] = text[int(v.text)] if c.get('t') == 's' else v.text
    return out
with zipfile.ZipFile(BOOK) as z: A, CI = sheet(z, '25tbl01'), sheet(z, '25tbl01_ci')
word = lambda t: ' '.join(t.split())
assert [word(A[c + '4']) for c in ('A', 'AA', 'AC', 'AK')] == ['Year', 'Burglary', 'Burglary rate', 'Motor vehicle theft rate'] and A['B4'].startswith('Population'), 'columns'
assert word(CI['AC4']) == 'Lower bound burglary rate' and word(CI['AD4']) == 'Upper bound burglary rate', 'columns of the bounds'
YEARS = list(range(1993, 2026)); ROW = {y: y - 1988 for y in YEARS}
for y in YEARS: assert A[f'A{ROW[y]}'][:4] == CI[f'A{ROW[y]}'][:4] == str(y), y
POP = {y: int(float(A[f'B{ROW[y]}'])) for y in YEARS}; NUM = {y: float(A[f'AA{ROW[y]}']) for y in YEARS}
RATE = {y: NUM[y] / POP[y] * 100000 for y in YEARS}; PRINTED = {y: float(A[f'AC{ROW[y]}']) for y in YEARS}
LOW, HIGH = ({y: float(CI[f'{c}{ROW[y]}']) for y in YEARS} for c in ('AC', 'AD')); CAR = {y: float(A[f'AK{ROW[y]}']) for y in YEARS}
UP = [y for y in YEARS[1:] if RATE[y] > RATE[y - 1]]
fall = lambda d, a, b=2025: 100 * (1 - d[b] / d[a])
def tables():
    T = {'1_burglaries_known_to_police_every_year.tsv': [['year', 'burglaries_per_100000_residents', 'lower_bound', 'upper_bound', 'burglaries_estimated', 'residents']] + [[y, f'{RATE[y]:.1f}', f'{LOW[y]:.1f}', f'{HIGH[y]:.1f}', f'{NUM[y]:.0f}', POP[y]] for y in YEARS],
         '2_fall_to_2025_by_first_year.tsv': [['first_year', 'rate_in_first_year', 'rate_in_2025', 'fall_of_the_rate_percent', 'fall_of_the_number_percent']] + [[y, f'{RATE[y]:.1f}', f'{RATE[2025]:.1f}', f'{fall(RATE, y):.1f}', f'{fall(NUM, y):.1f}'] for y in YEARS[:-1]]}
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in T.items()}
def lines(): return [f'| {y} | {RATE[y]:,.1f} | {LOW[y]:,.1f} to {HIGH[y]:,.1f} | {NUM[y]:,.0f} | {POP[y]:,} |' for y in YEARS]
def check():
    bad = []; read = lambda n: open(f'{ROOT}/{n}', encoding='utf-8').read()
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, '' if got == want else f'{got} wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items(): ok('table ' + n, read('tables/' + n) == x)
    ok('burglaries divided by residents give the printed rate, every year', max(abs(RATE[y] - PRINTED[y]) for y in YEARS) < 1e-8)
    ok('no year carries the mark for a poor estimate', any('!' in str(A.get(f'{c}{ROW[y]}', '')) for y in YEARS for c in ('AB', 'AD')), False)
    R, M, T = read('README.md'), read('LIMITS.md'), read('ALT.txt')
    ok('table in the README, every line', [l for l in R.splitlines() if re.match(r'\| \d{4} \|', l)] == lines())
    s = lambda d, y: f'{d[y]:.1f}'
    say = [(R, f'1993 there were {RATE[1993]:,.0f} burglaries known to police for every 100,000 residents. In 2025 there were {RATE[2025]:.0f}'), (R, f'down {fall(RATE, 1993):.0f}%'),
           (R, f'from {NUM[1993]:,.0f} to {NUM[2025]:,.0f}, down {fall(NUM, 1993):.0f}%'), (R, f'from {POP[1993] / 1e6:.0f} million to {POP[2025] / 1e6:.0f} million'),
           (R, f'rose in {len(UP)} of the {len(YEARS) - 1} years: ' + ', '.join(map(str, UP[:-1])) + f' and {UP[-1]}'), (R, f'{fall(RATE, 1993, 2019):.0f}% below 1993 by 2019'),
           (R, f'From 2010 the rate is down {fall(RATE, 2010):.0f}%, from 2019 {fall(RATE, 2019):.0f}%'), (R, f'from {s(RATE, 2021)} in 2021 to {s(RATE, 2022)} in 2022'),
           (M, f'{s(LOW, 2021)} to {s(HIGH, 2021)} for 2021 and {s(LOW, 2022)} to {s(HIGH, 2022)} for 2022'), (M, f'{s(LOW, 1997)} to {s(HIGH, 1997)}'), (M, f'from {s(CAR, 2019)} per 100,000 in 2019 to {s(CAR, 2023)} in 2023, then fell to {s(CAR, 2025)} in 2025'),
           (T, f'{RATE[1993]:,.0f} in 1993'), (T, f'{RATE[2025]:.0f} in 2025'), (T, f'{s(RATE, 2021)} in 2021 to {s(RATE, 2022)} in 2022'), (T, f'{NUM[1993]:,.0f} in 1993'), (T, f'{NUM[2025]:,.0f} in 2025')]
    for doc, x in say: ok(x, x in doc)
    with open(f'{ROOT}/sources/other_official_numbers.tsv', encoding='utf-8') as f: o = [l.rstrip('\n').split('\t') for l in f][1:]
    ok('other official numbers', [q[2] for q in o], ['65', '90', '232.2', '197.6', '9.7', '7.6'])
    for x in (f'{o[0][2]}% of residents in 2021 and {o[1][2]}% in 2025', f'from {o[2][2]} to {o[3][2]} per 100,000', f'from {o[4][2]} to {o[5][2]} per 1,000 households'): ok(x, x in R)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
