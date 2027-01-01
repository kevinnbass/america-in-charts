"""python3 build/read_march_2026_file.py asecpub26csv.zip : counts the people who live alone in the Census Bureau's public file of the March 2026 survey
(one person in the household; weight MARSUPWT); prints age group, sex, people in thousands living alone, all people of that group, people asked who live alone."""
import csv, io, sys, zipfile
z = zipfile.ZipFile(sys.argv[1]); one = {}
with io.TextIOWrapper(z.open('hhpub26.csv'), newline='') as f:
    r = csv.reader(f); h = {k.upper(): i for i, k in enumerate(next(r))}
    for x in r: one[x[h['H_SEQ']]] = (x[h['H_HHTYPE']], x[h['H_NUMPER']] if x[h['HRHTYPE']] not in ('09', '10', '9') else 'group quarters')
G = [(0, 14, 'under 15'), (15, 17, '15 to 17'), (18, 24, '18 to 24'), (25, 34, '25 to 34'), (35, 64, '35 to 64'), (65, 74, '65 to 74'), (75, 199, '75 and over')]; d = {}; m = {}
with io.TextIOWrapper(z.open('pppub26.csv'), newline='') as f:
    r = csv.reader(f); h = {k.upper(): i for i, k in enumerate(next(r))}; s, a, w, x_, mar = (h[k] for k in ('PH_SEQ', 'A_AGE', 'MARSUPWT', 'A_SEX', 'A_MARITL'))
    for x in r:
        t, n = one[x[s]]; age = int(x[a]); g = next(k for lo, hi, k in G if lo <= age <= hi); e = d.setdefault((g, x[x_]), [0, 0, 0]); v = float(x[w]); e[1] += v
        if t == '1' and n == '1': e[0] += v; e[2] += 1; q = m.setdefault((age >= 65, x[mar]), [0, 0]); q[0] += v; q[1] += 1
u = 1e5 if sum(e[1] for e in d.values()) > 1e9 else 1e3
print('age\tsex\talone_thousands\tall_people_thousands\tasked_who_live_alone')
for lo, hi, k in G:
    for sx, nm in (('1', 'men'), ('2', 'women')):
        if (k, sx) in d: e = d[(k, sx)]; print(f'{k}\t{nm}\t{e[0] / u:.1f}\t{e[1] / u:.1f}\t{e[2]}')
if '--marital' in sys.argv:
    for k in sorted(m): print('65 and over' if k[0] else 'under 65', 'A_MARITL', k[1], round(m[k][0] / u, 1), m[k][1], file=sys.stderr)
