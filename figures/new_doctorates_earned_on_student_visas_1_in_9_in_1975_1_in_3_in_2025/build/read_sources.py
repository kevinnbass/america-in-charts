#!/usr/bin/env python3
"""read_sources.py FOLDER: writes the files in sources/ again from the official files (addresses in sources.tsv).
FOLDER holds broad_2021.xlsx to broad_2025.xlsx (table 1-6 of five yearly editions), 2025_tab002-008.xlsx, 2025_tab007-008.xlsx and report_2025.html. Python 3 only."""
import html, os, re, sys
sys.dont_write_bytecode = True; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from xlsx import book
D = sys.argv[1]; S = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'sources')
def rows(n): return next(iter(book(os.path.join(D, n)).values()))
def put(n, head, r):
    with open(os.path.join(S, n), 'w', encoding='utf-8') as f: f.write('\n'.join('\t'.join(map(str, x)) for x in [head] + r) + '\n')
def num(x): return '' if x in ('na', 'D', '-', '') else int(float(x))
KIND = {'U.S.': 0, 'Temp': 1, 'Unkn': 2}; out = []
for e in range(2021, 2026):
    R = rows(f'broad_{e}.xlsx'); h = next(r for r in R if r[0].startswith('Field')); ys = [num(x) for x in h[1:]]; f = None; G = {}; order = []
    for r in R[R.index(h) + 1:]:
        if len(r) < len(ys) + 1: continue
        k = KIND.get(r[0][:4]); v = [num(x) for x in r[1:]]
        if k is None: f = r[0]; G[f] = [v, None, None, None]; order.append(f)
        else: G[f][k + 1] = v
    for f in order:
        if f == 'All fields' or e in (2023, 2025): out += [[e, y, f] + [g[i] for g in G[f]] for i, y in enumerate(ys)]
H = ['edition', 'year', 'field', 'all_doctorates', 'us_citizens_and_permanent_residents', 'temporary_visa_holders', 'citizenship_unknown']
put('table_1_6_all_fields_five_editions.tsv', H, [r for r in out if r[2] == 'All fields']); put('table_1_6_by_field_editions_2023_and_2025.tsv', H, [r for r in out if r[2] != 'All fields'])
x = html.unescape(re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', re.sub(r'<(script|style).*?</\1>', '', open(os.path.join(D, 'report_2025.html'), encoding='utf-8', errors='replace').read(), flags=re.S))))
def chart(start, n, first, last):
    t = x[x.index(start) + len(start):].split(); r = [[int(c.replace(',', '')) for c in t[i * (n + 1):(i + 1) * (n + 1)]] for i in range(last - first + 1)]; assert [a[0] for a in r] == list(range(first, last + 1)); return r
put('report_2025_figure_1_all_doctorates_1958_2025.tsv', ['year', 'all_doctorates', 'science_and_engineering', 'other_fields'], chart('Year Total S&E fields Non-S&E fields', 3, 1958, 2025))
put('report_2025_figure_2_by_citizenship_2005_2025.tsv', ['year', 'se_citizens_and_permanent_residents', 'se_temporary_visa_holders', 'other_citizens_and_permanent_residents', 'other_temporary_visa_holders'], chart('Non-S&E U.S. citizens and permanent residents Non-S&E temporary visa holders', 4, 2005, 2025))
R = rows('2025_tab002-008.xlsx'); y = [num(c) for c in next(r for r in R if r[0].startswith('Region'))[3:] if c]; a = next(r for r in R if r[0].startswith('All temp'))[3:]
put('table_2_8_plan_to_stay_2019_2025.tsv', ['year', 'temporary_visa_holders', 'percent_who_intend_to_stay'], [[y[i], num(a[2 * i]), a[2 * i + 1]] for i in range(len(y))])
put('table_7_8_countries_2025.tsv', ['country_or_economy', 'doctorates_earned_by_temporary_visa_holders'], [[{'Chinaa': 'China, with Hong Kong'}.get(r[0], r[0]), num(r[2])] for r in rows('2025_tab007-008.xlsx') if len(r) > 2 and re.fullmatch(r'[\d.]+', r[2])])
