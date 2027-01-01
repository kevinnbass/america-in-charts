#!/usr/bin/env python3
"""Reads the cells of an old Excel workbook (.xls) with nothing but Python's own library."""
from struct import unpack, unpack_from
def stream(path, name):
    """one stream out of the compound file the workbook is stored in"""
    b = open(path, 'rb').read(); assert b[:8] == bytes.fromhex('d0cf11e0a1b11ae1'), 'not an .xls file'
    size, mini = 1 << unpack_from('<H', b, 30)[0], 1 << unpack_from('<H', b, 32)[0]
    sector = lambda i: b[512 + i * size:512 + (i + 1) * size]; words = lambda x: unpack(f'<{len(x) // 4}I', x)
    first_dir, cutoff, first_minifat = unpack_from('<I', b, 48)[0], unpack_from('<I', b, 56)[0], unpack_from('<I', b, 60)[0]
    assert unpack_from('<I', b, 72)[0] == 0, 'file larger than this reader handles'
    fat = [w for i in unpack_from('<109I', b, 76) if i < 0xfffffffa for w in words(sector(i))]
    def chain(i, table, get):
        out = []
        while i < 0xfffffffa: out.append(get(i)); i = table[i]
        return b''.join(out)
    d = chain(first_dir, fat, sector); entries = [d[i:i + 128] for i in range(0, len(d), 128)]
    title = lambda e: e[:max(0, unpack_from('<H', e, 64)[0] - 2)].decode('utf-16le')
    e = next(e for e in entries if title(e) == name); start, length = unpack_from('<I', e, 116)[0], unpack_from('<I', e, 120)[0]
    if length >= cutoff: return chain(start, fat, sector)[:length]
    small = chain(unpack_from('<I', entries[0], 116)[0], fat, sector); table = words(chain(first_minifat, fat, sector))
    return chain(start, table, lambda i: small[i * mini:(i + 1) * mini])[:length]
def packed(n):
    """a number in Excel's four-byte form"""
    v = float(n >> 2 if not n & 0x80000000 else (n >> 2) - (1 << 30)) if n & 2 else unpack('<d', b'\0\0\0\0' + (n & 0xfffffffc).to_bytes(4, 'little'))[0]
    return v / 100 if n & 1 else v
def cells(path):
    """{(row, column): value}, both counted from 1, of a workbook with one sheet"""
    b, p, rec = stream(path, 'Workbook'), 0, []
    while p + 4 <= len(b):
        k, n = unpack_from('<HH', b, p); rec.append((k, b[p + 4:p + 4 + n])); p += 4 + n
    assert sum(k == 0x85 for k, _ in rec) == 1, 'more than one sheet'
    words, out = [], {}
    for j, (k, r) in enumerate(rec):
        if k == 0xfc:
            assert rec[j + 1][0] != 0x3c, 'the list of words goes on in a second record'; q = 8
            for _ in range(unpack_from('<I', r, 4)[0]):
                n, flag = unpack_from('<HB', r, q); q += 3; runs = ext = 0
                if flag & 8: runs, q = unpack_from('<H', r, q)[0], q + 2
                if flag & 4: ext, q = unpack_from('<I', r, q)[0], q + 4
                w = n * 2 if flag & 1 else n; words.append(r[q:q + w].decode('utf-16le' if flag & 1 else 'latin-1')); q += w + 4 * runs + ext
        elif k in (0xfd, 0x203, 0x27e, 0xbd, 0x06):
            y, x = unpack_from('<HH', r)
            if k == 0xfd: out[y + 1, x + 1] = words[unpack_from('<I', r, 6)[0]]
            elif k == 0x27e: out[y + 1, x + 1] = packed(unpack_from('<I', r, 6)[0])
            elif k == 0xbd:
                for c in range((len(r) - 6) // 6): out[y + 1, x + 1 + c] = packed(unpack_from('<I', r, 6 + 6 * c)[0])
            else: out[y + 1, x + 1] = unpack_from('<d', r, 6)[0]
    return out
if __name__ == '__main__':
    import sys
    for (y, x), v in sorted(cells(sys.argv[1]).items()): print(y, x, v, sep='\t')
