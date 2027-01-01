#!/usr/bin/env python3
"""count.py           makes tables/5_same_house_in_a_mans_pay_1975_2025.tsv again from build/src and compares it, byte for byte; then counts
                   every number of CARD__v2.png a second way, and looks for them in ALT__v2.txt and README.md. The last line says PASS or FAIL.
count.py --write   writes the table
Needs Python 3 only. No network."""
import csv, re, sys, zipfile
from fractions import Fraction as F
from pathlib import Path
sys.dont_write_bytecode = True; ROOT = Path(__file__).resolve().parents[2]; SRC = ROOT / 'build/src'; sys.path.insert(0, str(ROOT / 'build'))
from xlsx_read import sheets
def year(x):
    m = re.match(r'\s*(\d{4})\b', str(int(x)) if isinstance(x, float) else (x or '')); return int(m[1]) if m else None
# ---- the table, from the three saved files
q = {}
for r in csv.reader(open(SRC / 'hpi_at_us_and_census.csv')):
    if r[0] == 'USA': q.setdefault(int(r[1]), []).append(float(r[3]))
hpi = {y: sum(v) / 4 for y, v in q.items() if len(v) == 4}                     # the agency's index, mean of the four quarters
pay, real = {}, {}                                                             # Table P-38, men: dollars of the year, dollars of 2025. A year printed twice: the newer method stands first
for r in list(sheets(str(SRC / 'p38ar.xlsx')).values())[0]:
    if r and year(r[0]) and len(r) > 3 and isinstance(r[2], float): pay.setdefault(year(r[0]), int(r[2])); real.setdefault(year(r[0]), int(r[3]))
kind = {year(r[0]): r[1] for r in sheets(str(SRC / 'price_sold_cust.xlsx'))['Price Index'] if r and year(r[0]) and isinstance(r[1], float)}
b = 1975; out = ['\t'.join(['year', 'index_of_the_same_houses_mean_of_four_quarters', 'median_pay_man_full_time', 'price_times_1975', 'pay_times_1975', 'same_house_in_pay_1975_is_1', 'new_house_of_one_kind_in_pay_1975_is_1',
    'median_pay_man_full_time_in_2025_dollars', 'pay_times_1975_after_inflation', 'price_times_1975_after_inflation'])]
for y in sorted(set(hpi) & set(pay)):
    p, m = hpi[y] / hpi[b], pay[y] / pay[b]
    out.append('\t'.join([str(y), str(round(hpi[y], 4)), str(pay[y]), *(f'{v:.6f}' for v in (p, m, p / m, kind[y] / kind[b] / m)), str(real[y]), f'{real[y] / real[b]:.6f}', f'{p * (real[y] / pay[y]) / (real[b] / pay[b]):.6f}']))
made = '\n'.join(out) + '\n'; table = ROOT / 'tables/5_same_house_in_a_mans_pay_1975_2025.tsv'
if sys.argv[1:] == ['--write']: table.write_text(made); print('written', len(out) - 1, 'years'); sys.exit()
if sys.argv[1:]: sys.exit(__doc__)
bad = 0
def ok(what, good, note=''):
    global bad; bad += not good; print('ok  ' if good else 'DIFF', what, note)
ok('table 5 made again', table.read_text() == made, f'{len(out) - 1} years')
# ---- the second way: exact fractions out of the files' raw text, and the older table 4
index = {}
for l in (SRC / 'hpi_at_us_and_census.csv').read_text().split():
    if l.startswith('USA,'): _, y, _, v = l.split(','); index.setdefault(int(y), []).append(F(v))
z = zipfile.ZipFile(SRC / 'p38ar.xlsx'); strings = [re.sub('<[^>]+>', '', s) for s in re.findall(r'<si>(.*?)</si>', z.read('xl/sharedStrings.xml').decode(), re.S)]; men = {}
for row in re.findall(r'<row .*?</row>', z.read('xl/worksheets/sheet1.xml').decode(), re.S):
    c = {k: strings[int(v)] if 't="s"' in a else v for k, a, v in re.findall(r'<c r="([A-Z]+)\d+"([^>]*)><v>([^<]*)</v>', row)}
    if re.match(r'(19|20)\d\d', c.get('A', '')) and re.fullmatch(r'[\d.]+', c.get('C', '')): men.setdefault(int(c['A'][:4]), (F(c['C']), F(c['D'])))
same = {y: sum(index[y]) * men[b][0] / (sum(index[b]) * men[y][0]) for y in range(1975, 2026)}
T = {int(r['year']): r for r in csv.DictReader(made.splitlines(), delimiter='\t')}; old = {int(r['year']): r for r in csv.DictReader(open(ROOT / 'tables/4_other_measures.tsv'), delimiter='\t')}
def differ(plant=0): return [y for y in same if abs(float(same[y]) + (plant if y == 2000 else 0) - float(old[y]['same_houses_against_mans_pay_1975_is_1'])) > .0051]
ok('51 years against table 4', len(same) == 51 and not differ()); ok('a wrong year put in on purpose is found', differ(.1) == [2000])
ok('51 years against table 5', all(abs(float(same[y]) - float(T[y]['same_house_in_pay_1975_is_1'])) < 1e-6 for y in same))
CARD = {1975: '1.0', 1980: '1.2', 1985: '1.1', 1990: '1.3', 1995: '1.3', 2000: '1.3', 2005: '1.8', 2010: '1.4', 2015: '1.5', 2020: '1.6', 2025: '2.0'}      # as printed
for y, s in CARD.items(): ok(f'bar {y}', f'{float(same[y]):.1f}' == s, f'{s} against {float(same[y]):.3f}')
price = sum(index[2025]) / sum(index[b]); wage = men[2025][0] / men[b][0]; wage_r = men[2025][1] / men[b][1]; price_r = price * wage_r / wage
new = F(old[2025]['years_same_quality_house_one_man']) / F(old[1975]['years_same_quality_house_one_man'])
for what, s, v in (('price, before inflation', '11.5', price), ('pay, before inflation', '5.7', wage), ('price, after inflation', '2.3', price_r), ('pay, after inflation', '1.1', wage_r), ('new houses of one kind', '1.6', new)): ok(what, f'{float(v):.1f}' == s, f'{s} against {float(v):.3f}')
ok('2022 and 2025', f'{float(same[2022]):.2f} {float(same[2025]):.2f}' == '2.04 2.03')
alt = (ROOT / 'ALT__v2.txt').read_text(); page = (ROOT / 'README.md').read_text(); limits = (ROOT / 'LIMITS.md').read_text()
ok('the eleven bars stand in ALT__v2.txt', all(f'{y} {s}' in alt for y, s in CARD.items())); ok('the foot stands in ALT__v2.txt', all(s in alt for s in ('price times 2.3', 'his pay times 1.1', 'gives 1.6, not 2.0')))
ok('README.md', all(s in page for s in ('**2.0 times**', '11.5 times', '5.7 times', '2.3 times', '1.1 times', '1.6 times'))); ok('LIMITS.md', all(s in limits for s in ('2.04', '2.03', '1.6')))
print('PASS' if not bad else f'FAIL: {bad} differ'); sys.exit(bool(bad))
