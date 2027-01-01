#!/usr/bin/env python3
"""Teachers per district official: makes the tables from sources/ and checks the numbers of the page and the cards.
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables and with the numbers in words; exit 1 on any difference"""
import csv, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/sources/{n}', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t'))
def staff(n): return {int(q['fall']): {k: float(v.replace(',', '')) for k, v in q.items() if k != 'fall'} for q in tsv(n)}
NEW, OLD = staff('digest_2023_table_213_10.tsv'), staff('digest_2012_table_92.tsv')
PUPILS = {int(q['fall']): int(q['public_school_pupils']) for q in tsv('digest_2025_table_203_20_enrollment.tsv')}
T, O, C, D, P = 'teachers', 'officials_and_administrators', 'instruction_coordinators', 'district_administrative_total', 'principals_and_assistant_principals'
def row(y): return NEW.get(y) or OLD[y]
def edition(y): return '2023 edition, table 213.10' if y in NEW else '2012 edition, table 92'
def ratio(y, below=O): return row(y)[T] / row(y)[below]
YEARS = list(range(2000, 2023)); EARLIER = [1980, 1995, 1996, 1997, 1998, 1999]
def growth(k): a, b = ((PUPILS[2000], PUPILS[2022]) if k == 'pupils' else (row(2000)[k], row(2022)[k])); return a, b, 100 * (b / a - 1)
def note(y): return 'only roughly comparable, kinds of staff were sorted differently' if y == 1980 else 'some states estimated' if y >= 2020 else ''
def tables():
    h = ['fall', 'teachers', 'district_officials_and_administrators', 'teachers_per_official', 'from', 'note']
    line = lambda y: [y, f'{row(y)[T]:.0f}', f'{row(y)[O]:.0f}', f'{ratio(y):.2f}', edition(y), note(y)]
    t = {'1_teachers_per_district_official_2000_2022.tsv': [h] + [line(y) for y in YEARS],
         '2_earlier_years.tsv': [h] + [line(y) for y in EARLIER],
         '3_what_grew_2000_2022.tsv': [['what', 'fall_2000', 'fall_2022', 'change_percent']] + [[k, f'{a:.0f}', f'{b:.0f}', f'{c:+.1f}'] for k in ('pupils', T, P, O, C, D) for a, b, c in [growth(k)]]}
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in t.items()}
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    ok('every fall from 2000 to 2022 is there', [y for y in YEARS if y not in NEW and y not in OLD], []); ok('the only fall taken from the older edition', [y for y in YEARS if y not in NEW], [2001])
    ok('teachers per official, 2000 and 2022', [f'{ratio(y):.2f}' for y in (2000, 2022)], ['50.86', '36.43']); ok('change in percent', f'{100 * (ratio(2022) / ratio(2000) - 1):.1f}', '-28.4')
    ok('falls in which it rose', [y for y in YEARS[1:] if ratio(y) > ratio(y - 1)], [2002, 2004, 2005, 2006, 2011, 2015, 2018])
    ok('the highest fall', (max(YEARS, key=ratio), f'{ratio(2006):.2f}'), (2006, '58.94')); ok('2010', f'{ratio(2010):.2f}', '47.98'); ok('1980', f'{ratio(1980):.2f}', '37.51')
    ok('1995 to 1999', [f'{ratio(y):.1f}' for y in EARLIER[1:]], ['52.7', '55.0', '54.5', '53.4', '52.5'])
    ok('growth of pupils, teachers, principals, officials, coordinators', [f'{growth(k)[2]:.1f}' for k in ('pupils', T, P, O, C)], ['5.1', '9.8', '38.8', '53.2', '155.4'])
    ok('teachers per official or coordinator, 2000 and 2022', [f'{ratio(y, D):.1f}' for y in (2000, 2022)], ['30.2', '17.1'])
    ok('pupils per official and per teacher, as the office prints them', all(f'{PUPILS[y] / row(y)[k]:.1f}' == f'{row(y)[p]:.1f}' for y in PUPILS for k, p in ((O, 'printed_pupils_per_official'), (T, 'printed_pupils_per_teacher'))))
    ok('falls in which the two editions differ', [y for y in NEW if y in OLD and NEW[y] != OLD[y]], [2007])
    us = tsv('digest_2023_table_213_20_fall_2022.tsv')[0]; ok('the table by state has the same national totals for 2022', all(float(us[k]) == row(2022)[k] for k in (T, O, C, P)))
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
