"""Count people carried off from Africa by flag of the ship, by decade, from the scholars' own workbook.
Run: python -I build/count.py   (needs openpyxl). Reads build/source/est2010.xlsx, writes tables/."""
import csv, os, sys, openpyxl
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
F = ['Britain', 'France', 'Netherlands', 'United States', 'Denmark and Baltic', 'Spain and Uruguay', 'Portugal and Brazil']
ws = openpyxl.load_workbook(os.path.join(H, 'build/source/est2010.xlsx'), data_only=True)['Summary_volume']
Y, five = {}, {}
for r in ws.iter_rows(values_only=True):
    v = [r[1 + 2 * i] or 0 for i in range(7)] if r[0] is not None and not isinstance(r[1], str) else None
    if isinstance(r[0], (int, float)) and 1501 <= r[0] <= 1866: Y.setdefault(int(r[0]), v + [r[15] or 0])
    elif isinstance(r[0], str) and r[0][:4].isdigit() and '-' in r[0]:
        a = int(r[0][:4]); b = r[0].split('-')[1]          # '1501-05', '1601-5'; the 50- and 60-year rows are left out
        if (int(b) - a) % 10 ** len(b) == 4: five.setdefault(a, []).append(v)
assert len(Y) == 366
S = lambda a, b, i: sum(Y[y][i] for y in range(a, b + 1))
with open(H + '/tables/by_decade_1701_1866.csv', 'w', newline='') as f:
    w = csv.writer(f); w.writerow(['from', 'to'] + F + ['all'])
    for a in range(1701, 1867, 10):
        b = min(a + 9, 1866); w.writerow([a, b] + [round(S(a, b, i)) for i in range(8)])
with open(H + '/tables/by_year_1701_1866.csv', 'w', newline='') as f:
    w = csv.writer(f); w.writerow(['year'] + F + ['all'])
    for y in range(1701, 1867): w.writerow([y] + [round(x) for x in Y[y]])
out = []
P = lambda *a: out.append(' '.join(map(str, a)))
P('1701-1800 by flag:', {n: round(S(1701, 1800, i)) for i, n in enumerate(F)})
P('1808-1866 all flags:', round(S(1808, 1866, 7)), ' British:', round(S(1808, 1866, 0)), ' all but British:', round(S(1808, 1866, 7) - S(1808, 1866, 0)))
P('British by year 1805-1815:', {y: round(Y[y][0]) for y in range(1805, 1816)})
P('Portugal and Brazil 1841-1850:', round(S(1841, 1850, 6)), ' 1851-1860:', round(S(1851, 1860, 6)))
P('Portugal and Brazil by year 1848-1857:', {y: round(Y[y][6]) for y in range(1848, 1858)})
# second way: the seven flags added up must give the workbook's own total column, and its own five-year rows must give the same sums
d = max(abs(sum(Y[y][:7]) - Y[y][7]) for y in Y); P('second way 1: flags minus total column, largest yearly gap:', round(d, 3))
def F5(a, b, i): return sum(five[k][0][i] for k in five if a <= k <= b)
for a, b, i, n in [(1701, 1800, 0, 'British'), (1701, 1800, 6, 'Portugal and Brazil'), (1841, 1850, 6, 'Portugal and Brazil'), (1851, 1860, 6, 'Portugal and Brazil')]:
    P('second way 2: five-year rows', a, b, n, round(F5(a, b, i)), 'against yearly', round(S(a, b, i)))
# third: the live estimates page prints 25-year sums (saved Dec. 30, 2026)
web = {1701: (410597, 474447), 1726: (554042, 536696), 1751: (832047, 528693), 1776: (748612, 673167), 1801: (283959, 1160601), 1826: (0, 1299969), 1851: (0, 9309)}
for a, (g, p) in web.items():
    b = min(a + 24, 1866); P('second way 3: website', a, b, 'British', g, 'against', round(S(a, b, 0)), ' Portugal/Brazil', p, 'against', round(S(a, b, 6)))
open(H + '/tables/checks.txt', 'w').write('\n'.join(out) + '\n'); print('\n'.join(out))
