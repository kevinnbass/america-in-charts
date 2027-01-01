"""Reads the Census Bureau's .xls workbook (BIFF8 in an OLE file) with Python alone: {sheet: {cell: number or text}}."""
import struct
def stream(b):
    assert b[:8] == bytes.fromhex('d0cf11e0a1b11ae1'), 'not an .xls file'
    size = 1 << struct.unpack_from('<H', b, 30)[0]; sec = lambda n: b[(n + 1) * size:(n + 2) * size]
    fat = [x for n in struct.unpack_from('<109I', b, 76) if n < 0xfffffffa for x in struct.unpack(f'<{size // 4}I', sec(n))]
    def chain(n):
        o = []
        while n < 0xfffffffa: o.append(sec(n)); n = fat[n]
        return b''.join(o)
    d = chain(struct.unpack_from('<I', b, 48)[0])
    for i in range(0, len(d), 128):
        name = d[i:i + max(0, struct.unpack_from('<H', d, i + 64)[0] - 2)].decode('utf-16le')
        if name in ('Workbook', 'Book'): return chain(struct.unpack_from('<I', d, i + 116)[0])[:struct.unpack_from('<I', d, i + 120)[0]]
def records(s, p=0):
    while p + 4 <= len(s):
        k, n = struct.unpack_from('<HH', s, p); yield p, k, s[p + 4:p + 4 + n]; p += 4 + n
def texts(parts):
    """shared strings; a string may run on into the next record, which then repeats the flag of its letters"""
    i, p, out = 0, 8, []
    def take(n):
        nonlocal i, p; r = b''
        while n:
            if p == len(parts[i]): i += 1; p = 0
            g = parts[i][p:p + n]; r += g; p += len(g); n -= len(g)
        return r
    for _ in range(struct.unpack_from('<I', parts[0], 4)[0]):
        n, = struct.unpack('<H', take(2)); f = take(1)[0]; runs = struct.unpack('<H', take(2))[0] if f & 8 else 0; ext = struct.unpack('<I', take(4))[0] if f & 4 else 0; t = ''; wide = f & 1
        while n:
            if p == len(parts[i]): i += 1; p = 1; wide = parts[i][0] & 1
            m = min(n, (len(parts[i]) - p) >> wide); t += take(m << wide).decode('utf-16le' if wide else 'latin-1'); n -= m
        take(4 * runs + ext); out.append(t)
    return out
def rk(v):
    x = float(v >> 2 if v < 1 << 31 else (v >> 2) - (1 << 30)) if v & 2 else struct.unpack('<d', struct.pack('<Q', (v & 0xfffffffc) << 32))[0]; return x / 100 if v & 1 else x
def read(path):
    with open(path, 'rb') as f: s = stream(f.read())
    sheets, sst, last, seen = [], [], None, 0
    for p, k, d in records(s):
        if k == 0x85: sheets.append((d[8:8 + d[6] * 2].decode('utf-16le') if d[7] & 1 else d[8:8 + d[6]].decode('latin-1'), struct.unpack_from('<I', d)[0]))
        if k == 0xfc or (k == 0x3c and last == 0xfc): sst.append(d); k = 0xfc
        last = k
        if k == 0x0a: break
    T, out = texts(sst), {}
    for name, start in sheets:
        c = out[name] = {}
        def put(r, q, v): c[(chr(65 + q) if q < 26 else chr(64 + q // 26) + chr(65 + q % 26)) + str(r + 1)] = v
        for p, k, d in records(s, start):
            if k == 0x0a: break
            if k in (0xfd, 0x27e, 0x203, 0x06, 0xbd): r, q = struct.unpack_from('<HH', d)
            if k == 0xfd: put(r, q, T[struct.unpack_from('<I', d, 6)[0]])
            if k == 0x27e: put(r, q, rk(struct.unpack_from('<I', d, 6)[0]))
            if k in (0x203, 0x06) and d[12:14] != b'\xff\xff': put(r, q, struct.unpack_from('<d', d, 6)[0])
            if k == 0xbd:
                for j in range((len(d) - 6) // 6): put(r, q + j, rk(struct.unpack_from('<I', d, 6 + 6 * j)[0]))
    return out
