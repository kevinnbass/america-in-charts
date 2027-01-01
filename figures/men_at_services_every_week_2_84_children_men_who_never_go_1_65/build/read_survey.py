#!/usr/bin/env python3
"""read_survey.py FILE.dta OUTFILE.tsv.gz : reads the official Stata file of the General Social Survey (gss7224_r3a.dta, format 118) with the
standard library alone and writes one row for every person aged 40 to 59 whose sex, number of children and attendance are on file.
psus_in_stratum counts the sampling units of the whole survey in that stratum, for the margins of error."""
import gzip, struct, sys
WANT = 'year sex age childs attend marital attend12 wtssps wtssnrps vstrat vpsu'.split()
SIZE = {65526: 8, 65527: 4, 65528: 4, 65529: 2, 65530: 1, 32768: 8}; CODE = {65526: 'd', 65527: 'f', 65528: 'i', 65529: 'h', 65530: 'b'}
TOP = {'d': 8.98e307, 'f': 1.7e38, 'i': 2147483620, 'h': 32740, 'b': 100}                 # anything above is one of Stata's missing values
f = open(sys.argv[1], 'rb'); head = f.read(400)
def after(tag): return head.index(tag) + len(tag)
assert b'<release>118</release>' in head and b'LSF' in head
K = struct.unpack_from('<H', head, after(b'<K>'))[0]; N = struct.unpack_from('<Q', head, after(b'<N>'))[0]; MAP = struct.unpack_from('<14Q', head, after(b'<map>'))
f.seek(MAP[2] + len(b'<variable_types>')); types = struct.unpack(f'<{K}H', f.read(2 * K))
f.seek(MAP[3] + len(b'<varnames>')); raw = f.read(129 * K); names = [raw[129 * i:129 * i + 129].split(b'\0')[0].decode() for i in range(K)]
width = [SIZE.get(t, t) for t in types]; start = [0]
for w in width: start.append(start[-1] + w)
pick = [(start[names.index(v)], CODE[types[names.index(v)]]) for v in WANT]
f.seek(MAP[9] + len(b'<data>')); units = {}; people = []; answers = [0] * 9
for _ in range(N):
    r = f.read(start[-1]); v = []
    for at, c in pick: x = struct.unpack_from('<' + c, r, at)[0]; v.append(None if x > TOP[c] else x)
    if v[9] is not None: units.setdefault(v[9], set()).add(v[10])
    if v[0] == 2024 and v[4] is not None: answers[v[4]] += 1
    if v[2] is not None and 40 <= v[2] <= 59 and None not in (v[1], v[3], v[4]): people.append(v)
assert f.read(7) == b'</data>'
assert answers == [1028, 356, 371, 353, 152, 208, 194, 446, 168], answers            # attendance in 2024, as NORC prints it in the codebook, page 199
with gzip.GzipFile(sys.argv[2], 'wb', mtime=0) as o:
    o.write(('\t'.join(WANT) + '\tpsus_in_stratum\n').encode())
    for v in people: o.write(('\t'.join('' if x is None else repr(x) if isinstance(x, float) else str(x) for x in v) + f'\t{len(units[v[9]]) if v[9] is not None else ""}\n').encode())
print(N, 'people in the file,', len(people), 'rows written')
