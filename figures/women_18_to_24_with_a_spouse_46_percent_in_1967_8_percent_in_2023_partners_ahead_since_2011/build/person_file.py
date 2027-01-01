#!/usr/bin/env python3
"""One row of sources/person_files_women_18_to_24.tsv, counted from the Census Bureau's own file (Python 3 alone, under a minute).
  python3 build/person_file.py asecpub26csv.zip 2026
Women aged 18 to 24. Spouse in the home: A_MARITL 1 or 2. Unmarried partner in the home: no such spouse and PECOHAB above 0.
A_SPOUSE and PECOHAB hold the line number (A_LINENO) of the spouse or partner in the same home, so the sex of that person can be read.
Standard error: the 160 replicate weights, square root of 4/160 times the sum of the squared differences."""
import sys, zipfile
NAMES = ['with_a_spouse', 'with_an_unmarried_partner', 'partner_minus_spouse', 'with_a_husband', 'with_a_male_partner', 'male_partner_minus_husband']
def split(line): return line.decode().replace('"', '').strip().split(',')
def count(path, year):
    z = zipfile.ZipFile(path); y = str(year)[2:]; sexes, women = {}, {}
    with z.open(f'pppub{y}.csv') as f:
        h = [x.upper() for x in split(f.readline())]; at = [h.index(k) for k in ('PH_SEQ', 'PPPOS', 'A_LINENO', 'A_AGE', 'A_SEX', 'A_MARITL', 'A_SPOUSE', 'PECOHAB')]
        for l in f:
            r = split(l); home, person, line, age, sex, married, spouse, partner = (int(r[i]) for i in at); sexes[home, line] = sex
            if sex == 2 and 18 <= age <= 24: women[home, person] = (home, married in (1, 2), spouse, partner)
    who = {}
    for k, (home, s, spouse, partner) in women.items():
        p = not s and partner > 0; hs, mp = s and sexes[home, spouse] == 1, p and sexes[home, partner] == 1; who[k] = (s, p, p - s, hs, mp, mp - hs)
    with z.open(f'asec_csv_repwgt_{year}.csv') as f:
        h = [x.upper() for x in split(f.readline())]; a, b = h.index('H_SEQ'), h.index('PPPOS'); w = [i for i, x in enumerate(h) if x.startswith('PWWGT')]; m = max(a, b) + 1
        assert h[w[0]] == 'PWWGT0' and len(w) == 161; total, part, n = [0] * 161, [[0] * 161 for _ in NAMES], 0
        for l in f:
            q = l.decode().replace('"', '').split(',', m); v = who.get((int(q[a]), int(q[b])))
            if v is None: continue
            r = split(l); n += 1; x = [float(r[i]) for i in w]; total = [t + u for t, u in zip(total, x)]
            for k, yes in enumerate(v):
                if yes: part[k] = [t + yes * u for t, u in zip(part[k], x)]
    assert n == len(women); out = [year, n]
    for x in part: q = [100 * u / t for u, t in zip(x, total)]; out += [f'{q[0]:.3f}', f'{(4 / 160 * sum((v - q[0]) ** 2 for v in q[1:])) ** .5:.3f}']
    return out
if __name__ == '__main__': print('\t'.join(map(str, count(sys.argv[1], int(sys.argv[2])))))
