#!/usr/bin/env python3
"""Takes the camera answers out of the official 2021-22 file.
  python3 build/read_survey.py ZIP OUTFILE
ZIP is the public-use package of the School Survey on Crime and Safety 2021-22 (address in sources.tsv).
One line per school: camera answer (C0146, 1 yes, 2 no), filled in by the office (IC0146, 0 no, 7 yes), weight (FINALWGT), size (FR_SIZE), level (FR_LVELX)."""
import gzip, struct, sys, zipfile
WANT = ['C0146', 'IC0146', 'FINALWGT', 'FR_SIZE', 'FR_LVELX']
def rows(path):
    b = zipfile.ZipFile(path).read('pu_ssocs22_Stata.dta')
    k = struct.unpack_from('<H', b, b.index(b'<K>') + 3)[0]; n = struct.unpack_from('<Q', b, b.index(b'<N>') + 3)[0]; at = struct.unpack_from('<14Q', b, b.index(b'<map>') + 5)
    kinds = struct.unpack_from(f'<{k}H', b, at[2] + len('<variable_types>')); first = at[3] + len('<varnames>')
    names = [b[first + 129 * j:first + 129 * j + 129].split(b'\0')[0].decode() for j in range(k)]
    size = {65526: ('d', 8), 65527: ('f', 4), 65528: ('i', 4), 65529: ('h', 2), 65530: ('b', 1)}; place, p = {}, 0
    for name, t in zip(names, kinds): place[name] = (p, size.get(t, ('', 0))[0]); p += size[t][1] if t in size else t
    data = at[9] + len('<data>')
    for r in range(n): yield [struct.unpack_from('<' + place[v][1], b, data + r * p + place[v][0])[0] for v in WANT]
if __name__ == '__main__':
    if len(sys.argv) != 3: sys.exit(__doc__)
    text = '\n'.join('\t'.join(map(str, r)) for r in [WANT] + list(rows(sys.argv[1]))) + '\n'
    with open(sys.argv[2], 'wb') as f: f.write(gzip.compress(text.encode(), mtime=0))
