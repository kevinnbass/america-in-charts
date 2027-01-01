#!/usr/bin/env python3
"""Takes the answers of this page out of the public General Social Survey file (Stata format).
  python3 build/read_survey_file.py GSS_FILE.dta > sources/survey_answers_2002_2012_2022.tsv
Needs numpy. One line a person who answered one of the eight questions; 0 = not asked, don't know or no answer."""
import sys, numpy as np
f = sys.argv[1]; a = np.memmap(f, dtype='u1', mode='r'); h = a[:2000].tobytes()
K = int.from_bytes(h[h.index(b'<K>') + 3:][:2], 'little'); N = int.from_bytes(h[h.index(b'<N>') + 3:][:8], 'little'); m = [int(x) for x in np.frombuffer(h[h.index(b'<map>') + 5:][:112], '<u8')]
types = np.frombuffer(a[m[2] + 16:m[2] + 16 + 2 * K].tobytes(), '<u2'); raw = a[m[3] + 10:m[3] + 10 + 129 * K].tobytes(); names = [raw[129 * i:129 * i + 129].split(b'\0')[0].decode() for i in range(K)]
T = {65526: '<f8', 65527: '<f4', 65528: '<i4', 65529: '<i2', 65530: 'i1'}
d = np.memmap(f, dtype=np.dtype([(n, T.get(int(t), 'V%d' % t)) for n, t in zip(names, types)]), mode='r', offset=m[9] + 6, shape=(N,))
Q = ['eddone', 'ftwork', 'supfam', 'finind', 'ownhh', 'getmar', 'havchld', 'kidsocst']; C = {n: np.array(d[n]) for n in ['year', 'vstrat', 'vpsu', 'wtssps'] + Q}
for q in Q: C[q] = np.where((C[q] >= 1) & (C[q] <= 5), C[q], 0)
print('\t'.join(C))
for i in np.flatnonzero(sum(C[q] for q in Q)): print(*[int(C[k][i]) for k in ('year', 'vstrat', 'vpsu')], repr(float(C['wtssps'][i])), *[int(C[q][i]) for q in Q], sep='\t')
