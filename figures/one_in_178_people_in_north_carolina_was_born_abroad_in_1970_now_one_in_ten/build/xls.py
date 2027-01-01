"""Reads the cells of an old Excel workbook (.xls, BIFF8) with the standard library only: rows('file.xls') -> list of lists of str and float."""
import struct
def _stream(b):
    u = lambda f, o: struct.unpack_from('<' + f, b, o)
    assert b[:8] == bytes.fromhex('d0cf11e0a1b11ae1'); ss = 1 << u('H', 30)[0]; sec = lambda n: b[(n + 1) * ss:(n + 2) * ss]
    fat = [x for s in u('109I', 76) if s < 0xFFFFFFFC for x in struct.unpack(f'<{ss // 4}I', sec(s))]
    def chain(s, t, get):
        o = []
        while s < 0xFFFFFFFC: o.append(get(s)); s = t[s]
        return b''.join(o)
    d = chain(u('I', 48)[0], fat, sec); cut = u('I', 56)[0]; e = [d[i:i + 128] for i in range(0, len(d), 128)]
    ent = {x[:struct.unpack_from('<H', x, 64)[0] - 2].decode('utf-16le'): struct.unpack_from('<II', x, 116) for x in e if struct.unpack_from('<H', x, 64)[0] > 1}
    s, n = ent.get('Workbook') or ent['Book']
    if n >= cut: return chain(s, fat, sec)[:n]
    mini = chain(ent['Root Entry'][0], fat, sec); m = chain(u('I', 60)[0], fat, sec); return chain(s, struct.unpack(f'<{len(m) // 4}I', m), lambda k: mini[k * 64:k * 64 + 64])[:n]
def _rk(v): x = float(struct.unpack('<i', struct.pack('<I', v & 0xFFFFFFFC))[0] >> 2) if v & 2 else struct.unpack('<d', b'\0\0\0\0' + struct.pack('<I', v & 0xFFFFFFFC))[0]; return x / 100 if v & 1 else x
def _sst(parts):
    """shared strings; a string can run on into the next CONTINUE record, which then begins with a new width byte"""
    out, k, p = [], 0, 8; total = struct.unpack_from('<I', parts[0], 4)[0]
    for _ in range(total):
        if p >= len(parts[k]): k, p = k + 1, 0
        n, fl = struct.unpack_from('<HB', parts[k], p); p += 3; rich = ext = 0
        if fl & 8: rich = struct.unpack_from('<H', parts[k], p)[0]; p += 2
        if fl & 4: ext = struct.unpack_from('<I', parts[k], p)[0]; p += 4
        s, wide = '', fl & 1
        while n:
            if p >= len(parts[k]): k, p = k + 1, 1; wide = parts[k][0] & 1
            m = min(n, (len(parts[k]) - p) // (2 if wide else 1)); q = parts[k][p:p + m * (2 if wide else 1)]; s += q.decode('utf-16le' if wide else 'latin1'); p += len(q); n -= m
        skip = rich * 4 + ext
        while skip:
            if p >= len(parts[k]): k, p = k + 1, 0
            m = min(skip, len(parts[k]) - p); p += m; skip -= m
        out.append(s)
    return out
def rows(path):
    b = _stream(open(path, 'rb').read()); rec, p = [], 0
    while p + 4 <= len(b):
        t, n = struct.unpack_from('<HH', b, p); rec.append((t, b[p + 4:p + 4 + n])); p += 4 + n
        if t == 0 and n == 0: break
    sst, c = [], {}
    for i, (t, d) in enumerate(rec):
        if t == 0xFC:
            j = i + 1
            while rec[j][0] == 0x3C: j += 1
            sst = _sst([x[1] for x in rec[i:j]])
    for t, d in rec:
        if t in (0xFD, 0x203, 0x27E, 0xBD, 0x204):
            r, k = struct.unpack_from('<HH', d)
            if t == 0xFD: c[r, k] = sst[struct.unpack_from('<I', d, 6)[0]]
            elif t == 0x203: c[r, k] = struct.unpack_from('<d', d, 6)[0]
            elif t == 0x27E: c[r, k] = _rk(struct.unpack_from('<I', d, 6)[0])
            elif t == 0xBD:
                for q in range((len(d) - 6) // 6): c[r, k + q] = _rk(struct.unpack_from('<I', d, 4 + q * 6 + 2)[0])
    return [[c.get((r, k), '') for k in range(max((k for q, k in c if q == r), default=-1) + 1)] for r in range(max(r for r, _ in c) + 1)]
