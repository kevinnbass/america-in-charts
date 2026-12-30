#!/usr/bin/env python3
"""Cuts the first-year classes of the 50 colleges out of the older IPEDS files (1980 to 2021) so that the page stays small.
  python3 -I cut_rows.py FOLDER_WITH_THE_ZIP_FILES   writes sources/rows_1980_2021.tsv
The zip files are named, with address and sha256, in ../sources.tsv. Counts are copied, nothing is changed.
First-year = first-time, degree-seeking undergraduates, full-time plus part-time."""
import csv, io, os, sys, zipfile
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from common import colleges, KEYS
FILES = {1980: 'EF1980_A', 1984: 'EF1984', 1986: 'EF1986_A', 1988: 'EF1988_A', 1990: 'EF90_A', 1991: 'EF1991_A', 1992: 'EF1992_A',
         1993: 'EF1993_A', 1994: 'EF1994_ANR', **{y: f'EF{y % 100}_ANR' for y in range(1995, 2000)}, **{y: f'EF{y}A' for y in range(2000, 2022)}}

def rows(path, year, ids):
    z = zipfile.ZipFile(path)
    names = [n for n in z.namelist() if n.lower().endswith('.csv')]
    name = ([n for n in names if '_rv' in n.lower()] or names)[0]          # _rv is the final version
    out = {}
    with z.open(name) as f:
        rd = csv.reader(io.TextIOWrapper(f, 'latin1'))
        ix = {h.strip().strip('"').lower(): i for i, h in enumerate(next(rd))}
        want = ('24', '44') if year >= 2002 else ('2', '16') if year <= 1984 else ('1', '15')
        col = ix['efalevel'] if year >= 2002 else ix['line']
        for r in rd:
            u = int(r[ix['unitid']])
            if u not in ids or r[col].strip().lstrip('0') not in want:
                continue
            g = lambda k: int(float(r[ix[k]] or 0)) if k in ix and r[ix[k]].strip() not in ('', '.') else 0
            p = lambda a: g(f'efrace{a:02d}') + g(f'efrace{a + 1:02d}')
            if year < 2008:                                               # men and women in columns next to each other
                v = [p(15), p(3), p(7), p(9), p(11), p(13)]
            elif year < 2010:                                             # old and new race categories, added up by NCES
                v = [g(k) for k in ('eftotlt', 'dvefbkt', 'dvefapt', 'dvefhst', 'dvefwht', 'efunknt')]
            else:
                v = [g(k) for k in ('eftotlt', 'efbkaat', 'efasiat', 'efhispt', 'efwhitt', 'efunknt')]
            out[u] = [a + b for a, b in zip(out.get(u, [0] * 6), v)]
    return out

if __name__ == '__main__':
    ids = {c['id'] for c in colleges()}
    with open(os.path.join(HERE, 'sources', 'rows_1980_2021.tsv'), 'w') as f:
        f.write('year\tunitid\t' + '\t'.join(KEYS) + '\n')
        for y, n in sorted(FILES.items()):
            for u, v in sorted(rows(os.path.join(sys.argv[1], n + '.zip'), y, ids).items()):
                f.write('\t'.join(map(str, [y, u] + v)) + '\n')
    print('written')
