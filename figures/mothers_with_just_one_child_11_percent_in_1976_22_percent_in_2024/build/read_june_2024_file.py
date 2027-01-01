"""python3 build/read_june_2024_file.py jun24pub.csv : counts women 40 to 44 by number of children ever born (PTSF1) in the Census file of the June 2024 survey; prints children, women in thousands (final weight PWSSWGT) and women asked."""
import csv, sys
with open(sys.argv[1], newline='') as f:
    r = csv.reader(f); h = {k.upper(): i for i, k in enumerate(next(r))}; d = {}
    for x in r:
        if x[h['PESEX']] == '2' and 40 <= int(x[h['PRTAGE']]) <= 44:
            e = d.setdefault(int(x[h['PTSF1']]), [0, 0]); e[0] += float(x[h['PWSSWGT']] or 0); e[1] += 1
big = max(e[0] for e in d.values()); u = 1e7 if big > 1e9 else 1e3
print('children_ever_born\twomen_thousands\twomen_asked')
for k in sorted(d): print(f'{k}\t{d[k][0] / u:.1f}\t{d[k][1]}')
