#!/usr/bin/env python3
"""count_acs.py csv_hus.zip csv_pus.zip OUT.tsv : the same count from the American Community Survey of 2024, with 80 replicate weights for ages 25 to 34 and 65 and older."""
import sys, zipfile, csv, io
import numpy as np
ROLE = ('householder', 'spouse', 'partner', 'child', 'other', 'group quarters')
T = {}
def rows(zf, want):
    z = zipfile.ZipFile(zf)
    for n in z.namelist():
        if not n.lower().endswith('.csv'): continue
        fh = z.open(n); hd = fh.readline().decode().strip().split(','); ix = [hd.index(c) for c in want]; m = max(ix) + 1
        for l in fh: s = l.decode().rstrip().split(',', m); yield [s[i] for i in ix]
for s, t in rows(sys.argv[1], ['SERIALNO', 'TEN']):
    if t: T[s] = {'1': 1, '2': 1, '3': 2, '4': 3}[t]
R = {20: 0, 21: 1, 23: 1, 22: 2, 24: 2, 25: 3, 26: 3, 27: 3, 37: 5, 38: 5}
rep = [f'PWGTP{i}' for i in range(1, 81)]; age, ten, role, W = [], [], [], []; small = []
z = zipfile.ZipFile(sys.argv[2])
for n in z.namelist():
    if not n.lower().endswith('.csv'): continue
    fh = z.open(n); hd = fh.readline().decode().strip().split(','); a, r, p, s = (hd.index(c) for c in ('AGEP', 'RELSHIPP', 'PWGTP', 'SERIALNO')); w0 = hd.index('PWGTP1'); assert hd[w0:w0 + 80] == rep
    for l in fh:
        x = l.decode().rstrip('\r\n').split(',')
        ag = int(x[a]); ro = R.get(int(x[r]), 4); te = 0 if ro == 5 else T.get(x[s], 0); age.append(ag); ten.append(te); role.append(ro); W.append(int(x[p]))
        if (25 <= ag <= 34 or ag >= 65) and ro != 5: small.append([ag >= 65, te == 1 and ro in (0, 1)] + x[w0:w0 + 80])
age, ten, role, W = map(np.array, (age, ten, role, W)); print('people', W.sum(), len(W))
key = np.minimum(age, 80) * 100 + ten * 10 + role; S = np.bincount(key, W, 9000); N = np.bincount(key, minlength=9000)
open(sys.argv[3], 'w').write('year\tfile\tage\ttenure\tplace\tpeople\trecords\n' + ''.join(f'2024\tacs\t{k // 100}\t{k // 10 % 10}\t{ROLE[k % 10]}\t{S[k]:.1f}\t{N[k]}\n' for k in np.flatnonzero(N)))
m = np.array(small, dtype=np.float64)
for old in (0, 1):
    q = m[m[:, 0] == old]; e = 100 * (q[:, 2:] * q[:, 1:2]).sum(0) / q[:, 2:].sum(0); k = (np.minimum(age, 99) >= 65) if old else (age >= 25) & (age <= 34); k &= role != 5
    v = 100 * W[k & (ten == 1) & (role <= 1)].sum() / W[k].sum(); print('65 and older' if old else '25 to 34', 'own', round(v, 3), 'standard error', round(float(np.sqrt(4 / 80 * ((e - v) ** 2).sum())), 4), 'records', k.sum())
