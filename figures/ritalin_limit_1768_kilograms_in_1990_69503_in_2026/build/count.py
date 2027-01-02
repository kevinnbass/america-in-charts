#!/usr/bin/env python3
"""The yearly limit on Ritalin's ingredient, and boys and girls with an ADHD diagnosis (Python 3 alone).
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables and the page; exit 1 on any difference"""
import csv, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def read(n):
    with open(f'{ROOT}/sources/{n}', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
ROWS = read('quota_lines.tsv')
def limits():
    """{year: (kilograms, 'notice' or 'chart')}: the last limit of the year; where only the DEA's chart has it, the chart"""
    o = {}
    for r in ROWS:
        if r['which_limit'] == 'first limit of the year': continue
        g = int(r['grams'].replace(',', '')); chart = r['which_limit'] == 'read off the chart'
        if r['year'] not in ('1990',) and not chart: assert r['grams'] in r['line_as_printed'], r
        assert int(r['year']) not in o; o[int(r['year'])] = ((g + 500) // 1000, 'chart' if chart else 'notice')
    return o
LIM = limits(); YEARS = list(range(1990, 2027)); assert sorted(LIM) == YEARS
def survey():
    return {(r['sex'], r['years']): float(r['percent']) for r in read('survey_rows.tsv')}
SV = survey(); PERIODS = sorted({y for s, y in SV if '-' in y}); SINGLE = sorted({y for s, y in SV if '-' not in y})
def tables():
    T = {'1_limit_by_year_kilograms.tsv': [['year', 'limit_kilograms', 'from']] + [[y, LIM[y][0], LIM[y][1]] for y in YEARS],
         '2_adhd_diagnosis_boys_girls_percent.tsv': [['years', 'boys', 'girls']] + [[y, SV['Male', y], SV['Female', y]] for y in PERIODS + SINGLE]}
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in T.items()}
def page_rows():
    a = [f'| {y} | {"about " if LIM[y][1] == "chart" else ""}{LIM[y][0]:,} |' for y in YEARS]
    return a + [f'| {y} | {SV["Male", y]:.1f}% | {SV["Female", y]:.1f}% |' for y in PERIODS + SINGLE]
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    with open(f'{ROOT}/README.md', encoding='utf-8') as f: page = f.read().splitlines()
    ok('rows of the two tables on the page', [l for l in page if re.match(r'\| (19|20)\d\d', l)] == page_rows())
    ok('the two ends, kilograms', [LIM[1990][0], LIM[2026][0]], [1768, 69503])
    ok('the highest limit and its years', [max(v[0] for v in LIM.values()), [y for y in YEARS if LIM[y][0] == 96750]], [96750, [2013, 2014, 2015]])
    ok('lowest since 2013', min((LIM[y][0], y) for y in range(2013, 2027)), (41800, 2022))
    ok('years read off the chart', [y for y in YEARS if LIM[y][1] == 'chart'], [1991, 1992, 1993, 1994, 1999])
    ok('2026 is so many times 1990', round(LIM[2026][0] / LIM[1990][0]), 39)
    ok('boys and girls, 1997-1999, 2016-2018, 2024', [[SV[s, y] for y in ('1997-1999', '2016-2018', '2024')] for s in ('Male', 'Female')], [[9.6, 14.6, 15.6], [3.2, 6.9, 8.2]])
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
