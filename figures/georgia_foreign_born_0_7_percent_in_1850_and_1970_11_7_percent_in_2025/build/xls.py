"""Reads the numbers and texts of an old Excel file (.xls, BIFF8) with Python alone."""
import struct
def stream(path):
    d = open(path, 'rb').read(); assert d[:8] == b'\xd0\xcf\x11\xe0\xa1\xb1\x1a\xe1'; S = 1 << struct.unpack_from('<H', d, 30)[0]
    sec = lambda i: d[S * (i + 1):S * (i + 2)]; ids = lambda b: list(struct.unpack(f'<{len(b) // 4}I', b))
    difat = [x for x in struct.unpack_from('<109I', d, 76) if x < 0xfffffffa]; assert struct.unpack_from('<I', d, 72)[0] == 0
    fat = [x for i in difat for x in ids(sec(i))]
    def chain(i):
        b = b''
        while i < 0xfffffffa: b += sec(i); i = fat[i]
        return b
    root = chain(struct.unpack_from('<I', d, 48)[0])
    for k in range(0, len(root), 128):
        e = root[k:k + 128]; n = e[:max(0, struct.unpack_from('<H', e, 64)[0] - 2)].decode('utf-16le')
        if n in ('Workbook', 'Book'): size = struct.unpack_from('<I', e, 120)[0]; assert size >= 4096; return chain(struct.unpack_from('<I', e, 116)[0])[:size]
def rk(v):
    x = float(v >> 2) if v & 2 else struct.unpack('<d', struct.pack('<Q', (v & 0xfffffffc) << 32))[0]; return x / 100 if v & 1 else x
def texts(parts):
    """the shared strings, which may run on into CONTINUE records"""
    n = struct.unpack_from('<I', parts[0], 4)[0]; out = []; pi, p = 0, 8
    for _ in range(n):
        if p >= len(parts[pi]): pi, p = pi + 1, 0
        c, fl = struct.unpack_from('<HB', parts[pi], p); p += 3; rich = ext = 0
        if fl & 8: rich = struct.unpack_from('<H', parts[pi], p)[0]; p += 2
        if fl & 4: ext = struct.unpack_from('<I', parts[pi], p)[0]; p += 4
        s = ''; wide = fl & 1
        while True:
            w = 2 if wide else 1; take = min(c - len(s), (len(parts[pi]) - p) // w); s += parts[pi][p:p + take * w].decode('utf-16le' if wide else 'latin1'); p += take * w
            if len(s) >= c: break
            pi += 1; wide = parts[pi][0] & 1; p = 1
        skip = rich * 4 + ext
        while skip:
            k = min(skip, len(parts[pi]) - p); p += k; skip -= k
            if skip: pi, p = pi + 1, 0
        out.append(s)
    return out
def sheet(path):
    """{(row, column): number or text}, both counted from 0; one sheet only"""
    b = stream(path); p = 0; rec = []
    while p + 4 <= len(b):
        k, n = struct.unpack_from('<HH', b, p); rec.append((k, b[p + 4:p + 4 + n])); p += 4 + n
    i = [k for k, _ in rec].index(0xfc); j = i + 1
    while rec[j][0] == 0x3c: j += 1
    T = texts([x for _, x in rec[i:j]]); C = {}
    for k, x in rec:
        if k == 0x203: C[struct.unpack_from('<HH', x)] = struct.unpack_from('<d', x, 6)[0]
        elif k == 0x27e: C[struct.unpack_from('<HH', x)] = rk(struct.unpack_from('<I', x, 6)[0])
        elif k == 0xfd: C[struct.unpack_from('<HH', x)] = T[struct.unpack_from('<I', x, 6)[0]]
        elif k == 0xbd:
            r, c = struct.unpack_from('<HH', x)
            for q in range((len(x) - 6) // 6): C[r, c + q] = rk(struct.unpack_from('<I', x, 6 + 6 * q)[0])
    return C
