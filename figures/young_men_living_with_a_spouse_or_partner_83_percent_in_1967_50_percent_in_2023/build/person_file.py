#!/usr/bin/env python3
"""One row of sources/person_files_men_25_to_34.tsv, counted from the Census Bureau's own file (Python 3 alone, about ten seconds).
  python3 build/person_file.py asecpub26csv.zip 2026
Men aged 25 to 34. Spouse in the home: A_MARITL 1 or 2. Unmarried partner in the home: no such spouse and PECOHAB above 0.
Standard error: the 160 replicate weights, square root of 4/160 times the sum of the squared differences."""
import sys, zipfile
def split(line): return line.decode().replace('"', '').strip().split(',')
def count(path, year):
    z = zipfile.ZipFile(path); y = str(year)[2:]; men = {}
    with z.open(f'pppub{y}.csv') as f:
        h = [x.upper() for x in split(f.readline())]; at = [h.index(k) for k in ('PH_SEQ', 'PPPOS', 'A_AGE', 'A_SEX', 'A_MARITL', 'PECOHAB')]
        for l in f:
            r = split(l); home, person, age, sex, married, partner = (int(r[i]) for i in at)
            if sex == 1 and 25 <= age <= 34: s = married in (1, 2); men[home, person] = s, not s and partner > 0
    with z.open(f'asec_csv_repwgt_{year}.csv') as f:
        h = [x.upper() for x in split(f.readline())]; a, b = h.index('H_SEQ'), h.index('PPPOS'); w = [i for i, x in enumerate(h) if x.startswith('PWWGT')]; m = max(a, b) + 1
        assert h[w[0]] == 'PWWGT0' and len(w) == 161; total, part, n = [0] * 161, [[0] * 161 for _ in range(3)], 0
        for l in f:
            q = l.decode().replace('"', '').split(',', m); who = men.get((int(q[a]), int(q[b])))
            if who is None: continue
            r = split(l); n += 1; s, p = who
            for j, i in enumerate(w):
                v = float(r[i]); total[j] += v
                for k, yes in enumerate((s, p, s or p)): part[k][j] += v * yes
    assert n == len(men); out = [year, n]
    for x in part: q = [100 * u / t for u, t in zip(x, total)]; out += [f'{q[0]:.3f}', f'{(4 / 160 * sum((v - q[0]) ** 2 for v in q[1:])) ** .5:.3f}']
    return out
if __name__ == '__main__': print('\t'.join(map(str, count(sys.argv[1], int(sys.argv[2])))))
