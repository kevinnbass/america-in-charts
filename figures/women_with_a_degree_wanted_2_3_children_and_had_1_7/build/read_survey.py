#!/usr/bin/env python3
"""read_survey.py FILE.dta OUT KIND : reads the official Stata file of the General Social Survey (gss7224_r3a.dta, format 118) with the standard library alone and writes the people that one page needs.
KIND: mormon_women (women aged 40 to 59 whose church is the Latter-day Saints, OTHER 60 or 64, surveys to 2022), women_40_to_59, wanted (women aged 45 and older of 2024 who answered the follow-up), pets (everybody asked about pets in 2018, and in the follow-up of 2025, which stands in the file under 2024)."""
import gzip, struct, sys
KINDS = dict(mormon_women=('year age childs attend other wtssps', lambda v: v['sex'] == 2 and v['age'] is not None and 40 <= v['age'] <= 59 and v['other'] in (60, 64) and v['year'] <= 2022 and None not in (v['childs'], v['attend'])),
             women_40_to_59=('year age childs attend marital wtssps', lambda v: v['sex'] == 2 and v['age'] is not None and 40 <= v['age'] <= 59 and None not in (v['childs'], v['attend'])),
             wanted=('year age childs degree chldpref_next wtssnrps_next', lambda v: v['year'] == 2024 and v['sex'] == 2 and v['age'] is not None and v['age'] >= 45 and v['wtssnrps_next'] is not None and v['chldpref_next'] is not None),
             pets=('year numpets dog petfam adults wtssall wtssnrps_next', lambda v: v['year'] in (2018, 2024) and v['numpets'] is not None))
OUT, KEEP = KINDS[sys.argv[3]]; WANT = OUT.split() + (['sex'] if 'sex' not in OUT else [])
SIZE = {65526: 8, 65527: 4, 65528: 4, 65529: 2, 65530: 1, 32768: 8}; CODE = {65526: 'd', 65527: 'f', 65528: 'i', 65529: 'h', 65530: 'b'}
TOP = {'d': 8.98e307, 'f': 1.7e38, 'i': 2147483620, 'h': 32740, 'b': 100}                 # anything above is one of Stata's missing values
f = open(sys.argv[1], 'rb'); head = f.read(400)
def after(tag): return head.index(tag) + len(tag)
assert b'<release>118</release>' in head and b'LSF' in head
K = struct.unpack_from('<H', head, after(b'<K>'))[0]; N = struct.unpack_from('<Q', head, after(b'<N>'))[0]; MAP = struct.unpack_from('<14Q', head, after(b'<map>'))
f.seek(MAP[2] + len(b'<variable_types>')); types = struct.unpack(f'<{K}H', f.read(2 * K))
f.seek(MAP[3] + len(b'<varnames>')); raw = f.read(129 * K); names = [raw[129 * i:129 * i + 129].split(b'\0')[0].decode() for i in range(K)]
start = [0]
for t in types: start.append(start[-1] + SIZE.get(t, t))
pick = [(w, start[names.index(w)], struct.Struct('<' + CODE[types[names.index(w)]]), TOP[CODE[types[names.index(w)]]]) for w in WANT]
f.seek(MAP[9] + len(b'<data>')); people = []
for _ in range(N):
    r = f.read(start[-1]); v = {}
    for w, at, c, top in pick: x = c.unpack_from(r, at)[0]; v[w] = None if x > top else x
    if KEEP(v): people.append(v)
assert f.read(7) == b'</data>'
body = '\t'.join(OUT.split()) + '\n' + ''.join('\t'.join('' if v[w] is None else repr(v[w]) if isinstance(v[w], float) else str(v[w]) for w in OUT.split()) + '\n' for v in people)
if sys.argv[2].endswith('.gz'):
    with gzip.GzipFile(sys.argv[2], 'wb', mtime=0) as o: o.write(body.encode())
else:
    with open(sys.argv[2], 'w') as o: o.write(body)
print(N, 'people in the file,', len(people), 'rows written')
