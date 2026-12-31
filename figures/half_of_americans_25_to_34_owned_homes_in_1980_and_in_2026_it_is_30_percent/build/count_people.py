#!/usr/bin/env python3
"""count_people.py ASEC_FOLDER BASIC_FOLDER OUT.tsv
People by age, by whose home they live in and by their place in it, from the Census Bureau's March survey files, 1994 to 2026.
One line a year, age, tenure (1 owned by somebody in the household, 2 rented, 3 no rent), place (householder, spouse, partner, child, other). weight = people, records = person records."""
import csv, glob, io, os, sys, zipfile
import numpy as np
def lines(z, name):
    """fixed-width file -> array of bytes, one row a record"""
    b = np.frombuffer(z.read(name), np.uint8); nl = np.flatnonzero(b == 10); w = nl[0] + 1
    if len(b) % w == 0 and np.all(b[w - 1::w] == 10): return b.reshape(-1, w)
    ends = np.append(nl, len(b)) if b[-1] != 10 else nl; st = np.append(0, ends[:-1] + 1); L = int((ends - st).max()); out = np.full((len(st), L), 32, np.uint8)
    for i, (s, e) in enumerate(zip(st, ends)): out[i, :e - s] = b[s:e]
    return out
def num(a, pos, n):
    x = a[:, pos - 1:pos - 1 + n].astype(np.int64); d = np.where((x >= 48) & (x <= 57), x - 48, 0); v = np.zeros(len(a), np.int64)
    for k in range(n): v = v * 10 + d[:, k]
    return np.where((x == 45).any(1), -v, v)
ROLE = ('householder', 'spouse', 'partner', 'child', 'other')
def role_old(rrp, perrp=None):
    r = np.full(len(rrp), 4); r[(rrp == 1) | (rrp == 2)] = 0; r[(rrp == 3) | (rrp == 4)] = 1; r[rrp == 5] = 3
    if perrp is not None: r[(perrp == 13) | (perrp == 14)] = 2
    return r
def tally(y, age, ten, role, w, out, src):
    age = np.minimum(age, 80); key = age * 100 + ten * 10 + role; W = np.bincount(key, w, 9000); N = np.bincount(key, minlength=9000)
    for k in np.flatnonzero(N): out.append([y, src, k // 100, k // 10 % 10, ROLE[k % 10], f'{W[k]:.1f}', N[k]])
def main(asec, basic, dst):
    out = []
    for y in range(1994, 1998):                                      # the basic March file: relation codes 1,2 householder, 3 spouse, 4 child, 11 partner or roommate
        with zipfile.ZipFile(f'{basic}/mar{y % 100}.zip') as z: a = lines(z, z.namelist()[0])
        pt = num(a, 161, 2); a = a[(pt >= 1) & (pt <= 3)]; p = num(a, 118, 2); r = np.full(len(p), 4); r[(p == 1) | (p == 2)] = 0; r[p == 3] = 1; r[p == 4] = 3
        tally(y, num(a, 122, 2), num(a, 29, 2), r, num(a, 613, 10) / 1e4, out, 'basic'); print(y, len(a), num(a, 613, 10).sum() / 1e4, flush=True)
    for y in range(1998, 2027):
        f = glob.glob(f'{asec}/{y}_*.zip')[0]; z = zipfile.ZipFile(f)
        if y <= 2018:
            a = lines(z, max(z.infolist(), key=lambda i: i.file_size).filename); t = a[:, 0]; h, q = a[t == 49], a[t == 51]; new = y >= 2011
            ten = np.zeros(100000, np.int64); ten[num(h, 2, 5)] = num(h, 35, 1)
            tn = ten[num(q, 2, 5)]; age = num(q, 19 if new else 15, 2); rr = num(q, 15 if new else 13, 2); pr = num(q, 17 if new else 742, 2); w = num(q, 155 if new else 66, 8) / 100
        else:
            def cols(part, want):
                n = [x for x in z.namelist() if part in x][0]; fh = z.open(n); hd = fh.readline().decode().strip().split(','); ix = [hd.index(c) for c in want]
                return np.loadtxt(fh, delimiter=',', usecols=ix, dtype=np.float64)
            h = cols('hhpub', ['H_SEQ', 'H_TENURE']); q = cols('pppub', ['PH_SEQ', 'A_AGE', 'A_EXPRRP', 'PERRP', 'MARSUPWT'])
            ten = np.zeros(200000, np.int64); ten[h[:, 0].astype(int)] = h[:, 1].astype(int); tn = ten[q[:, 0].astype(int)]; age = q[:, 1].astype(int); rr = q[:, 2].astype(int); w = q[:, 4]
            if w.sum() > 1e9: w = w / 100
            pr = q[:, 3].astype(int); pr = np.where(np.isin(pr, (43, 44, 46, 47)), 13, 0)
        tally(y, age, tn, role_old(rr, pr), w, out, 'asec'); print(y, len(w), round(w.sum()), flush=True)
    with open(dst, 'w') as fh:
        fh.write('year\tfile\tage\ttenure\tplace\tpeople\trecords\n'); fh.writelines('\t'.join(map(str, r)) + '\n' for r in out)
if __name__ == "__main__": main(*sys.argv[1:])
