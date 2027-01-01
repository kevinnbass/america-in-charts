#!/usr/bin/env python3
"""read_survey.py ZIP KEY OUTFILE : reads one March file of the Current Population Survey and writes one row for every man aged 30 to 44.
Own child = a never-married person under 18 in the same home whose line number of father or mother points to the person (biological, step or adopted).
Before 2007 the file names only one parent (A_PARENT); there the spouse of that parent counts as a parent, too, and unmarried partners are missed."""
import csv, gzip, io, sys, zipfile
Z, K, O = sys.argv[1:4]; y = int(K[:4]); z = zipfile.ZipFile(Z); p = [x for x in z.namelist() if x.lower().split('/')[-1].startswith('pppub')]; P = []
# home, line, age, sex, marital status, line of spouse, weight, parent 1, parent 2
if p:
    r = csv.reader(io.TextIOWrapper(z.open(p[0]), 'latin-1')); h = next(r); c = [h.index(x) for x in 'PH_SEQ A_LINENO A_AGE A_SEX A_MARITL A_SPOUSE MARSUPWT PEPAR1 PEPAR2'.split()]
    for x in r: P.append([int(round(float(x[j]))) for j in c])
else:
    a = [(1, 6), (8, 10), (14, 16), (19, 20), (16, 17), (17, 19), (65, 73)] if y < 2011 else [(1, 6), (10, 12), (18, 20), (23, 24), (20, 21), (21, 23), (154, 162)]
    a += [(10, 12)] if y < 2007 else [(955, 957), (957, 959)] if y < 2011 else [(51, 53), (53, 55)]
    for l in z.open(max(z.infolist(), key=lambda t: t.file_size)):
        if l[:1] == b'3': P.append([int(l[i:j]) for i, j in a])
sp = {(q[0], q[1]): q[5] for q in P}; sex = {(q[0], q[1]): q[3] for q in P}; kids = {}
for q in P:
    if q[2] < 18 and q[4] == 7:
        par = {n for n in q[7:9] if n > 0} if y >= 2007 else {n for n in (q[7], sp.get((q[0], q[7]), 0)) if n > 0}
        for n in par: kids.setdefault((q[0], n), []).append(q[2])
with gzip.GzipFile(O, 'wb', mtime=0) as f:
    f.write(b'AGE\tSPOUSE_SEX\tMARSUPWT\tOWN_CHILDREN_UNDER_18\n')
    for q in P:
        if 30 <= q[2] <= 44 and q[3] == 1: f.write(('\t'.join(map(str, (q[2], sex.get((q[0], q[5]), 0) if q[4] in (1, 2) else 0, q[6], len(kids.get((q[0], q[1]), []))))) + '\n').encode())      # SPOUSE_SEX: 2 a wife in the home, 1 a husband, 0 neither
print(K, len(P), 'people')
