#!/usr/bin/env python3
"""second_count.py: every number of the text and the card a second time, by another way than make.py:
the Fed's OWN printed shares and its general shares-detail file instead of our sums; the survey's Table 4; writes tables/3_median_by_age.tsv. Exit 1 on any miss.
A control: the same test with a wrong number has to fail."""
import csv, io, os, re, sys, zipfile
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H); sys.dont_write_bytecode = True
from xlsx_read import sheets
z = zipfile.ZipFile(os.path.join(H, 'src', 'dfa.zip')); rd = lambda n: list(csv.DictReader(io.TextIOWrapper(z.open(n), encoding='utf-8-sig')))
S = {(r['Date'], r['Category']): r for r in rd('dfa-generation-shares.csv')}; D = {(r['Date'], r['Category']): r for r in rd('dfa-generation-levels-detail.csv')}
E = 'Corporate equities and mutual fund shares'; f = float; G = ['Silent', 'BabyBoom', 'GenX', 'Millennial']; hh = lambda q, g: int(D[q, g]['Household count'])
eq = [c for c in D['2026:Q3', 'GenX'] if 'orporate equities' in c]; assert len(eq) == 1, eq
T4 = [r for r in list(sheets(os.path.join(H, 'src', 'scf2025_real.xlsx')).items()) if r[0] == 'Table 4'][0][1]
yrs = [int(c) for c in next(r for r in T4 if r and r[0] == 'Family characteristic') if isinstance(c, (int, float)) or re.fullmatch(r'\d{4}(\.0)?', str(c or ''))]
AG = ['Less than 35', '35\u201344', '45\u201354', '55\u201364', '65\u201374', '75 or more']
row = {a: next(r for r in T4 if r and str(r[0]).strip() == a) for a in AG}; med = {(a, y): f(row[a][1 + 2 * i]) for a in AG for i, y in enumerate(yrs)}
os.makedirs(os.path.join(H, 'tables'), exist_ok=True)
with open(os.path.join(H, 'tables', '3_median_by_age.tsv'), 'w') as o:
    o.write('survey\t' + '\t'.join(AG) + '\tgain_to_2025_35-44\tgain_to_2025_75_or_more\n')
    for y in yrs: o.write(f'{y}\t' + '\t'.join(f'{med[a, y]:.2f}' for a in AG) + f"\t{med[AG[1], 2025] - med[AG[1], y]:.1f}\t{med[AG[5], 2025] - med[AG[5], y]:.1f}\n")
CH = [('boomers half', f(S['2026:Q3', 'BabyBoom']['Net worth']), 51.9, .05), ('born since 1981', f(S['2026:Q3', 'Millennial']['Net worth']), 11, .5), ('Gen X', f(S['2026:Q3', 'GenX']['Net worth']), 27, .5), ('older', f(S['2026:Q3', 'Silent']['Net worth']), 10, .5),
  ('households since 1981, m', hh('2026:Q3', 'Millennial') / 1e6, 50, .5), ('boomer households, m', hh('2026:Q3', 'BabyBoom') / 1e6, 43, .5),
  ('1989 share, boomers and younger', f(S['1989:Q3', 'BabyBoom']['Net worth']) + f(S['1989:Q3', 'GenX']['Net worth']), 20, .5), ('1989 households', 100 * (hh('1989:Q3', 'BabyBoom') + hh('1989:Q3', 'GenX')) / sum(hh('1989:Q3', g) for g in G), 48, .5),
  ('2026 households', 100 * hh('2026:Q3', 'Millennial') / sum(hh('2026:Q3', g) for g in G), 38, .5), ('end of 2019', f(S['2019:Q4', 'Millennial']['Net worth']), 4, .5),
  ('75+ 1989', med[AG[5], 1989], 183, .5), ('75+ 2025', med[AG[5], 2025], 505, .5), ('35-44 1989', med[AG[1], 1989], 143, .5), ('35-44 2025', med[AG[1], 2025], 156, .5), ('gain old', med[AG[5], 2025] - med[AG[5], 1989], 322, .5), ('gain young', med[AG[1], 2025] - med[AG[1], 1989], 13, .5),
  ('75+ 2010', med[AG[5], 2010], 324, .5), ('35-44 2010', med[AG[1], 2010], 63, .5),
  ('stocks end of 2010, boomers and older', f(S['2010:Q4', 'BabyBoom'][E]) + f(S['2010:Q4', 'Silent'][E]), 88, .5), ('stocks 2010, tn', sum(f(D['2010:Q4', g][eq[0]]) for g in G) / 1e6, 13, .5), ('stocks 2026, tn', sum(f(D['2026:Q3', g][eq[0]]) for g in G) / 1e6, 65, .5)]
bad = 0
for n, got, said, tol in CH: ok = abs(got - said) <= tol; bad += not ok; print('ok  ' if ok else 'MISS', n, round(got, 2), 'said', said)
assert not abs(f(S['2026:Q3', 'Millennial']['Net worth']) - 14) <= .5, 'control'
print(len(CH), 'numbers,', bad, 'misses; control failed as it should'); sys.exit(bool(bad))
