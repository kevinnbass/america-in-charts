#!/usr/bin/env python3
"""Makes tables/butter_and_margarine.tsv and tables/numbers.tsv from sources/.
  python3 build/count.py           writes the tables, then tests
  python3 build/count.py --check   writes nothing; exit 1 when one digit has changed
Python 3, standard library only."""
import csv, os, sys
from datetime import date
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def rows():
    out = {}
    with open(f'{ROOT}/sources/usda_fats_and_oils_per_person_1909_2017.csv', encoding='latin-1', newline='') as f:
        for r in csv.reader(f):
            if r and r[0].isdigit() and 1909 <= int(r[0]) <= 2017: out[int(r[0])] = (r[2], r[3])
    return out
USE = rows()
def num(y, i): v = USE[y][i]; return None if v == 'NA' else float(v)
def passages():
    with open(f'{ROOT}/sources/passages.tsv', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
def has(key, words): return any(p['source_key'] == key and words in p['exact_words'] for p in passages())
def old():
    with open(f'{ROOT}/sources/usda_1953_table_10_butter_and_margarine.tsv', encoding='utf-8') as f: return {int(r['year']): (float(r['butter_pounds_a_person']), float(r['margarine_pounds_a_person'])) for r in csv.DictReader(f, delimiter='\t')}
GAP = [max(round(abs(v[i] - num(y, i)), 1) for y, v in old().items()) for i in (0, 1)]
ACT, REPEAL, END = date(1886, 8, 2), date(1950, 3, 16), date(1950, 7, 1)
def whole_years(a, b): return b.year - a.year - ((b.month, b.day) < (a.month, a.day))
FIRST = min(y for y in USE if num(y, 1) is not None and num(y, 1) > num(y, 0))
TIE = [y for y in USE if num(y, 1) == num(y, 0)]
LAST = max(y for y in USE if num(y, 1) is not None)
BACK = min(y for y in USE if y > FIRST and num(y, 1) is not None and num(y, 0) > num(y, 1))
TOP = max((y for y in USE if num(y, 1) is not None), key=lambda y: num(y, 1))
def table(): return 'year\tbutter_pounds_a_person\tmargarine_pounds_a_person\n' + ''.join(f'{y}\t{b}\t{m}\n' for y, (b, m) in sorted(USE.items()))
def numbers():
    return [('whole years from the act of August 2, 1886 to the repeal of March 16, 1950', whole_years(ACT, REPEAL)),
            ('whole years from the act to the last day of the tax, June 30, 1950', whole_years(ACT, END)),
            ('first year with more margarine than butter', FIRST), ('year with the same of both', TIE[0]),
            ('years from the end of the tax to that first year', FIRST - END.year),
            ('butter in 1909, pounds a person', num(1909, 0)), ('margarine in 1909, pounds a person', num(1909, 1)),
            ('butter in 1950, pounds a person', num(1950, 0)), ('margarine in 1950, pounds a person', num(1950, 1)),
            ('butter in 1958, pounds a person', num(1958, 0)), ('margarine in 1958, pounds a person', num(1958, 1)),
            ('year with the most margarine', TOP), ('margarine in that year, pounds a person', num(TOP, 1)),
            ('first year with butter ahead again', BACK), ('last year with a number for margarine', LAST),
            ('biggest difference between the table of 1953 and that of 2019, butter, pounds', GAP[0]), ('the same, margarine, pounds', GAP[1]),
            ('years in the table of 1953 with more margarine than butter', sum(b < m for b, m in old().values()))]
def nums(): return 'what\tnumber\n' + ''.join(f'{a}\t{b}\n' for a, b in numbers())
WANT = [63, 63, 1958, 1957, 8, 17.9, 1.2, 10.9, 6.1, 8.4, 8.9, 1976, 11.9, 2005, 2010, 1.6, 0.3, 0]
def check():
    bad = []
    def ok(what, got, want): print('OK ' if got == want else 'BAD', what); got == want or bad.append(what)
    for n, t in (('butter_and_margarine', table()), ('numbers', nums())):
        with open(f'{ROOT}/tables/{n}.tsv', encoding='utf-8') as f: ok(f'table {n}', f.read(), t)
    ok('numbers', [b for _, b in numbers()], WANT); ok('years 1909 to 2017, none missing', sorted(USE), list(range(1909, 2018)))
    for k, w in (('collins', 'unless it is of a pink color'), ('collins', 'a fine of $100'), ('act1886', 'forty-eight dollars'), ('act1950', 'July 1, 1950'), ('wis_now', 'not more than 3 months')): ok(f'passage {k}: {w}', has(k, w), True)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' not in sys.argv:
        for n, t in (('butter_and_margarine', table()), ('numbers', nums())):
            with open(f'{ROOT}/tables/{n}.tsv', 'w', encoding='utf-8') as f: f.write(t)
    sys.exit(check())
