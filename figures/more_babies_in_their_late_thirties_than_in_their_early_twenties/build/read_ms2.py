"""reads women's median age at first marriage out of the Census Bureau's table MS-2 (old Excel file), standard library only"""
import struct
def brides(path):
    d = open(path, 'rb').read(); ss = 1 << struct.unpack('<H', d[30:32])[0]; nf, dirs = struct.unpack('<II', d[44:52]); fat = []
    for s in struct.unpack('<109I', d[76:512])[:nf]: fat += struct.unpack(f'<{ss//4}I', d[(s+1)*ss:(s+2)*ss])
    def chain(s):
        o = b''
        while s < 0xFFFFFFF0: o += d[(s+1)*ss:(s+2)*ss]; s = fat[s]
        return o
    D = chain(dirs)
    for i in range(0, len(D), 128):
        e = D[i:i+128]; n = struct.unpack('<H', e[64:66])[0]
        if e[:max(n-2, 0)].decode('utf-16le') in ('Workbook', 'Book'): w = chain(struct.unpack('<I', e[116:120])[0])
    def rk(v):
        f = float(struct.unpack('<i', struct.pack('<I', v))[0] >> 2) if v & 2 else struct.unpack('<d', b'\0\0\0\0' + struct.pack('<I', v & 0xFFFFFFFC))[0]
        return f/100 if v & 1 else f
    p, C, text = 0, {}, set()
    while p+4 <= len(w):
        t, l = struct.unpack('<HH', w[p:p+4]); b = w[p+4:p+4+l]; p += 4+l
        if t == 0x203: r, c, _, v = struct.unpack('<HHHd', b); C[r, c] = v
        elif t == 0x27E: r, c, _, v = struct.unpack('<HHHI', b); C[r, c] = rk(v)
        elif t == 0xBD:
            r, c = struct.unpack('<HH', b[:4])
            for k in range((l-6)//6): C[r, c+k] = rk(struct.unpack('<I', b[6+6*k:10+6*k])[0])
        elif t == 0xFD: r, c = struct.unpack('<HH', b[:4]); text.add((r, c))
        elif t == 0 and l == 0: break
    out = {int(C[r, 0]): round(C[r, 2], 1) for r, c in C if c == 0}
    # the two newest years carry a footnote letter, so their label is text: the rows right above 2024 are 2025 and 2026
    r24 = next(r for r, c in C if c == 0 and C[r, 0] == 2024)
    assert (r24-1, 0) in text and (r24-2, 0) in text
    out['2025'], out['2026'] = round(C[r24-1, 2], 1), round(C[r24-2, 2], 1); return out
