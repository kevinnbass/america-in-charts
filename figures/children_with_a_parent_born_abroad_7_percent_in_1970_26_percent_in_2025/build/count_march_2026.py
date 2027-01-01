"""python3 build/count_march_2026.py asecpub26csv.zip : counts children in the Census Bureau's public file of the March 2026 survey (address in sources.tsv)
the way the census of 1970 did: born in another country themselves, or with a mother or father who was. Weight MARSUPWT.
Prints age group, children asked, children in thousands, and the share in percent."""
import csv, io, sys, zipfile
US = {'57', '60', '66', '69', '73', '78', '96'}  # the United States, Puerto Rico and the island areas
z = zipfile.ZipFile(sys.argv[1]); G = [(0, 14, 'under 15'), (0, 17, 'under 18'), (0, 19, 'under 20')]; d = {g[2]: [0, 0.0, 0.0] for g in G}
with io.TextIOWrapper(z.open('pppub26.csv'), newline='') as f:
    r = csv.reader(f); h = {k.upper(): i for i, k in enumerate(next(r))}; a, w, m, v, c = (h[k] for k in ('A_AGE', 'MARSUPWT', 'PEMNTVTY', 'PEFNTVTY', 'PRCITSHP'))
    for x in r:
        age = int(x[a])
        if age < 20:
            yes = x[c] in ('4', '5') or x[m] not in US or x[v] not in US
            for lo, hi, k in G:
                if lo <= age <= hi: e = d[k]; e[0] += 1; e[1] += float(x[w]); e[2] += yes * float(x[w])
print('age\tchildren_asked\tchildren_thousands\tpercent')
for k, e in d.items(): print(f'{k}\t{e[0]}\t{e[1] / 1e5:.0f}\t{100 * e[2] / e[1]:.2f}')
