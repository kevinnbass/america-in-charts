#!/usr/bin/env python3
"""count_census.py 80PUMS_B.ZIP FOLDER_1990_B OUT.tsv : the same count from the one-in-a-hundred files of the 1980 and 1990 censuses.
1980: household record position 29 (1 owned, 2 rented, 3 no rent), person record 2-3 relation (00 householder, 01 spouse, 02 child), 8-9 age, every person stands for 100.
1990: household 44 (1, 2 owned, 3 rented, 4 no rent), person 9-10 relation (00, 01, 02, 03 stepchild, 10 partner), 15-16 age, 18-21 weight."""
import glob, sys, zipfile
import numpy as np
from count_people import num, lines, tally
def recs(z, n):
    a = lines(z, n); return a[(a[:, 0] == 72) | (a[:, 0] == 80)]
def go(y, zs, spec, out):
    A = [[], [], [], []]
    for zf in zs:
        z = zipfile.ZipFile(zf)
        for n in z.namelist():
            if 'XPR' in n.upper() or 'XEQ' in n.upper(): continue
            a = recs(z, n); isH = a[:, 0] == 72; last = np.maximum.accumulate(np.where(isH, np.arange(len(a)), 0)); t = num(a, spec['ten'], 1)[last]; p = a[:, 0] == 80; q = a[p]
            A[0].append(num(q, spec['age'], 2)); A[1].append(t[p]); rel = num(q, spec['rel'], 2); A[2].append(rel); A[3].append(num(q, 18, 4) if y == 1990 else np.full(len(q), 100))
    age, t, rel, w = map(np.concatenate, A); r = np.full(len(rel), 4); r[rel == 0] = 0; r[rel == 1] = 1; r[np.isin(rel, spec['kid'])] = 3; r[np.isin(rel, spec['par'])] = 2
    gq = rel >= spec['gq']; r[gq] = 5; t = spec['map'][t]; t[gq] = 0
    print(y, 'people', w.sum(), 'in group quarters', w[gq].sum(), 'householders', w[r == 0].sum(), 'owners', w[(r == 0) & (t == 1)].sum(), 'own share', round(100 * w[(r == 0) & (t == 1)].sum() / w[r == 0].sum(), 2))
    tally(y, age, t, r, w.astype(float), out, 'census')
import count_people; count_people.ROLE = ('householder', 'spouse', 'partner', 'child', 'other', 'group quarters')
out = []
go(1980, [sys.argv[1]], dict(ten=29, age=8, rel=2, kid=(2,), par=(), gq=int(sys.argv[4]) if len(sys.argv) > 4 else 10, map=np.array([0, 1, 2, 3, 0, 0, 0, 0, 0, 0])), out)
go(1990, sorted(glob.glob(sys.argv[2] + '/*.zip')), dict(ten=44, age=15, rel=9, kid=(2, 3), par=(10,), gq=12, map=np.array([0, 1, 1, 2, 3, 0, 0, 0, 0, 0])), out)
open(sys.argv[3], 'w').write('year\tfile\tage\ttenure\tplace\tpeople\trecords\n' + ''.join('\t'.join(map(str, r)) + '\n' for r in out))
