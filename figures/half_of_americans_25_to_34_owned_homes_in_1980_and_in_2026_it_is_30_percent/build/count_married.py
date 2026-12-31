#!/usr/bin/env python3
"""count_married.py 80PUMS_B.ZIP ASEC_FOLDER OUT.tsv
Ages 25 to 34 in households, married or not (now married, not separated), and how many own (householder or spouse in an owned home): census of 1980, March surveys of 2000 and 2026.
Also the standard errors of the 2026 shares from the survey's own 160 replicate weights."""
import sys, zipfile, glob
import numpy as np
sys.dont_write_bytecode = True
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count_people import num, lines
out = []
def put(y, src, age, mar, own, w):
    k = (age >= 25) & (age <= 34)
    for m, n in ((True, 'married'), (False, 'not married')):
        q = k & (mar == m); out.append([y, src, n, f'{w[q].sum():.0f}', f'{w[q & own].sum():.0f}', q.sum()])
z = zipfile.ZipFile(sys.argv[1]); A = []
for n in z.namelist():
    if 'XPR' in n.upper(): continue
    a = lines(z, n); a = a[(a[:, 0] == 72) | (a[:, 0] == 80)]; isH = a[:, 0] == 72; last = np.maximum.accumulate(np.where(isH, np.arange(len(a)), 0)); p = a[:, 0] == 80; q = a[p]
    rel = num(q, 2, 2); A.append(np.stack([num(q, 8, 2), num(q, 11, 1), rel, num(a, 29, 1)[last][p]])[:, rel < 10])
A = np.concatenate(A, 1); put(1980, 'census', A[0], A[1] == 0, (A[3] == 1) & (A[2] <= 1), np.full(A.shape[1], 100.))
z = zipfile.ZipFile(glob.glob(sys.argv[2] + '/2000_*.zip')[0]); a = lines(z, z.namelist()[0]); h, q = a[a[:, 0] == 49], a[a[:, 0] == 51]; t = np.zeros(100000, int); t[num(h, 2, 5)] = num(h, 35, 1); r = num(q, 13, 2)
put(2000, 'asec', num(q, 15, 2), num(q, 17, 1) <= 3, (t[num(q, 2, 5)] == 1) & (r >= 1) & (r <= 4), num(q, 66, 8) / 100)
z = zipfile.ZipFile(glob.glob(sys.argv[2] + '/2026_*.zip')[0])
def cols(part, want):
    n = [x for x in z.namelist() if part in x][0]; fh = z.open(n); hd = fh.readline().decode().strip().split(','); ix = [hd.index(c) for c in want(hd)]; return np.loadtxt(fh, delimiter=',', usecols=ix)
h = cols('hhpub', lambda d: ['H_SEQ', 'H_TENURE']); q = cols('pppub', lambda d: ['PH_SEQ', 'PPPOS', 'A_AGE', 'A_EXPRRP', 'A_MARITL', 'MARSUPWT']); t = np.zeros(200000, int); t[h[:, 0].astype(int)] = h[:, 1]
own = (t[q[:, 0].astype(int)] == 1) & (q[:, 3] >= 1) & (q[:, 3] <= 4); w = q[:, 5] / (100 if q[:, 5].sum() > 1e9 else 1); put(2026, 'asec', q[:, 2], q[:, 4] <= 3, own, w)
rw = cols('repwgt', lambda d: ['h_seq', 'PPPOS'] + [c for c in d if c.startswith('pwwgt')]); pos = {(int(a), int(b)): i for i, (a, b) in enumerate(rw[:, :2])}; R = rw[[pos[int(a), int(b)] for a, b in q[:, :2]], 2:]
for lo, hi in ((25, 34), (30, 34), (65, 99)):
    k = (q[:, 2] >= lo) & (q[:, 2] <= hi); e = 100 * (R[k] * own[k, None]).sum(0) / R[k].sum(0); print(lo, hi, 'own 2026', round(100 * (w[k] * own[k]).sum() / w[k].sum(), 3), 'full weight in the replicate file', round(e[0], 3), 'standard error', round(float(np.sqrt(4 / 160 * ((e[1:] - e[0]) ** 2).sum())), 3), R.shape)
open(sys.argv[3], 'w').write('year\tfile\tmarried\tpeople_25_to_34\towners\trecords\n' + ''.join('\t'.join(map(str, r)) + '\n' for r in out))
