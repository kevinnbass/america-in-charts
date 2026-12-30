#!/usr/bin/env python3
"""asec_2026.py pppub26.csv OUT.tsv : medians for 2025 from the public file of the Current Population Survey, March 2026 (not included, 260 MB;
address in sources.tsv, asecpub26csv.zip). People who worked full time all year (WEWKRS 1), weight MARSUPWT. Median the Census Bureau's way: inside an interval of $2,500."""
import csv, sys
def med(v, step=2500):
    b = {}
    for x, w in v: b[x // step] = b.get(x // step, 0) + w
    h = sum(b.values()) / 2; c = 0
    for k in sorted(b):
        if c + b[k] >= h: return round(k * step + step * (h - c) / b[k])
        c += b[k]
if __name__ == '__main__':
    r = csv.reader(open(sys.argv[1])); h = next(r); I = [h.index(k) for k in ('A_AGE', 'A_SEX', 'A_HGA', 'MARSUPWT', 'WEWKRS', 'PEARNVAL', 'PTOTVAL')]
    R = [t for x in r for t in [tuple(float(x[i]) for i in I)] if t[4] == 1 and t[0] >= 15]
    G = [('men, 15 and over', lambda x: x[1] == 1), ('women, 15 and over', lambda x: x[1] == 2)]
    m = lambda lo, hi, a=25, b=200: (lambda x: x[1] == 1 and a <= x[0] <= b and lo <= x[2] <= hi)
    G += [('men 25+, all', m(31, 46)), ('men 25+, elementary school, 8 years or fewer', m(31, 34)), ('men 25+, high school, no diploma', m(35, 38)), ('men 25+, high school diploma', m(39, 39)),
          ('men 25+, some college or 2-year degree', m(40, 42)), ('men 25+, bachelor\'s degree', m(43, 43)), ('men 25+, more than a bachelor\'s degree', m(44, 46)),
          ('men 25+, no 4-year degree', m(31, 42)), ('men 25+, 4-year degree or more', m(43, 46)), ('men 25 to 34, all', m(31, 46, 25, 34)), ('men 25 to 34, high school diploma', m(39, 39, 25, 34))]
    with open(sys.argv[2], 'w') as f:
        f.write('group\tpeople_in_sample\tthousands\tmedian_earnings_2025\tmedian_income_2025\n')
        for n, c in G:
            z = [x for x in R if c(x)]; f.write(f'{n}\t{len(z)}\t{sum(x[3] for x in z) / 1e5:.0f}\t{med([(x[5], x[3]) for x in z if x[5]])}\t{med([(x[6], x[3]) for x in z])}\n')
