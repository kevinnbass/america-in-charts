"""Reads the cells of an old Excel file (.xls) with nothing but Python: book(path) gives {sheet: {(row, column): value}}, both counted from 1."""
import struct
def stream(raw):
    """the workbook inside the file's container"""
    assert raw[:8] == bytes.fromhex('d0cf11e0a1b11ae1'), 'not an .xls file'
    size = 1 << struct.unpack_from('<H', raw, 30)[0]; cut, first_mini = struct.unpack_from('<II', raw, 56)[0:2]
    at = lambda n: raw[(n + 1) * size:(n + 2) * size]
    fat = [x for n in struct.unpack_from('<109I', raw, 76) if n < 0xfffffff0 for x in struct.unpack(f'<{size // 4}I', at(n))]
    def chain(n):
        b = []
        while n < 0xfffffff0: b.append(at(n)); n = fat[n]
        return b''.join(b)
    d = chain(struct.unpack_from('<I', raw, 48)[0])
    for i in range(0, len(d), 128):
        name = d[i:i + max(0, struct.unpack_from('<H', d, i + 64)[0] - 2)].decode('utf-16-le')
        if name in ('Workbook', 'Book'):
            start, n = struct.unpack_from('<II', d, i + 116); assert n >= cut, 'too small'; return chain(start)[:n]
    raise ValueError('no workbook inside')
def records(s, p=0):
    while p + 4 <= len(s):
        k, n = struct.unpack_from('<HH', s, p); yield p, k, s[p + 4:p + 4 + n]; p += 4 + n
def strings(parts):
    """the shared list of texts; a text may run over from one record into the next"""
    out, k, p = [], 0, 8; total = struct.unpack_from('<I', parts[0], 4)[0]
    while len(out) < total:
        if p >= len(parts[k]): k, p = k + 1, 0
        n, f = struct.unpack_from('<HB', parts[k], p); p += 3; runs = ext = 0
        if f & 8: runs = struct.unpack_from('<H', parts[k], p)[0]; p += 2
        if f & 4: ext = struct.unpack_from('<I', parts[k], p)[0]; p += 4
        t, wide = '', f & 1
        while n:
            if p >= len(parts[k]): k += 1; wide = parts[k][0] & 1; p = 1
            take = min(n, (len(parts[k]) - p) // (2 if wide else 1)); b = parts[k][p:p + take * (2 if wide else 1)]
            t += b.decode('utf-16-le' if wide else 'latin-1'); p += len(b); n -= take
        skip = runs * 4 + ext
        while skip > len(parts[k]) - p: skip -= len(parts[k]) - p; k, p = k + 1, 0
        p += skip; out.append(t)
    return out
def rk(v):
    x = float(struct.unpack('<i', struct.pack('<I', v))[0] >> 2) if v & 2 else struct.unpack('<d', struct.pack('<Q', (v & 0xfffffffc) << 32))[0]
    return x / 100 if v & 1 else x
def book(path):
    with open(path, 'rb') as f: s = stream(f.read())
    sheets, sst, last = [], [], None
    for p, k, b in records(s):
        if k == 0x85: sheets.append((struct.unpack_from('<I', b)[0], b[8:8 + b[6] * (1 + (b[7] & 1))].decode('utf-16-le' if b[7] & 1 else 'latin-1')))
        if k == 0xfc or (k == 0x3c and last == 0xfc): sst.append(b); k = 0xfc
        last = k
        if k == 0x0a: break
    T, out = strings(sst), {}
    for start, name in sheets:
        c = out[name] = {}
        for p, k, b in records(s, start):
            if k == 0x0a: break
            if k in (0xfd, 0x203, 0x27e, 0xbd, 0x06): r, q = struct.unpack_from('<HH', b); r += 1; q += 1
            if k == 0xfd: c[r, q] = T[struct.unpack_from('<I', b, 6)[0]]
            elif k == 0x203: c[r, q] = struct.unpack_from('<d', b, 6)[0]
            elif k == 0x27e: c[r, q] = rk(struct.unpack_from('<I', b, 6)[0])
            elif k == 0xbd:
                for i in range((len(b) - 6) // 6): c[r, q + i] = rk(struct.unpack_from('<I', b, 6 + 6 * i)[0])
            elif k == 0x06 and b[12:14] != b'\xff\xff': c[r, q] = struct.unpack_from('<d', b, 6)[0]
    return out
