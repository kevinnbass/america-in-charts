#!/usr/bin/env python3
"""Draws CARD.png from sources/ (Python 3 and Pillow): a map of every county."""
import math, os, struct, sys, zipfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *
from count import A, B, C, older
def shapes(name):
    """number and rings of every area in one of the Census Bureau's outline files"""
    z = zipfile.ZipFile(f'{ROOT}/sources/{name}'); get = lambda e: z.read(next(n for n in z.namelist() if n.endswith(e))); d = get('.dbf'); n, hl, rl = struct.unpack('<IHH', d[4:12]); at = 1; place = {}
    for i in range((hl - 33) // 32): c = d[32 + 32 * i:64 + 32 * i]; place[c[:11].split(b'\0')[0].decode()] = (at, c[16]); at += c[16]
    a, w = place['GEOID']; ids = [d[hl + rl * i + a:hl + rl * i + a + w].decode().strip() for i in range(n)]; s = get('.shp'); p = 100; out = []
    while p < len(s):
        size = struct.unpack('>I', s[p + 4:p + 8])[0] * 2; r = s[p + 8:p + 8 + size]; p += 8 + size; parts, points = struct.unpack('<II', r[36:44]); cut = list(struct.unpack(f'<{parts}I', r[44:44 + 4 * parts])) + [points]; xy = struct.unpack(f'<{2 * points}d', r[44 + 4 * parts:44 + 4 * parts + 16 * points])
        out.append([[(xy[2 * j], xy[2 * j + 1]) for j in range(cut[i], cut[i + 1])] for i in range(parts)])
    return dict(zip(ids, out))
def albers(lon0, lat0, a, b):
    r = math.radians; n = (math.sin(r(a)) + math.sin(r(b))) / 2; c = math.cos(r(a)) ** 2 + 2 * n * math.sin(r(a)); q = lambda p: math.sqrt(c - 2 * n * math.sin(r(p))) / n
    def f(lon, lat):
        lon = lon - 360 if lon > 0 else lon; t = n * r(lon - lon0); return q(lat) * math.sin(t), q(lat0) - q(lat) * math.cos(t)
    return f
US, AK, HI = albers(-96, 37.5, 29.5, 45.5), albers(-154, 50, 55, 65), albers(-157, 13, 8, 18)
c = Card(['Most American counties now have', '*more old people* than children'], ['Counties with more people aged 65 and older than children under 18'])
y = c.y + 50; a, b = (sum(older(d, f) for f in C[d]) for d in (A, B))
c.t(L, y, f'{a:,}', 250, ACC, 650, 'la', 'n'); c.t(L, y + 285, 'counties in 2020', 84, INK2, 600); c.t(1500, y, f'{b:,}', 250, RUST, 650, 'la', 'n'); c.t(1500, y + 285, 'of 3,144 counties in 2025', 84, INK2, 600)
k = 3150; top = y + 480; mid = (1500, top + 800)
def at(f): 
    s = f[:2]
    if s == '02': return lambda p: (lambda q: (470 + q[0] * k * .36, top + 1735 - q[1] * k * .36))(AK(*p))
    if s == '15': return lambda p: (lambda q: (1010 + q[0] * k * 1.0, top + 1990 - q[1] * k * 1.0))(HI(*p))
    return lambda p: (lambda q: (mid[0] + 20 + q[0] * k * 1.1, mid[1] - q[1] * k * 1.1))(US(*p))
from PIL import Image, ImageDraw
z = 2; big = Image.new('RGB', (W * z, c.H * z), PAPER); g = ImageDraw.Draw(big)
for f, rings in shapes('cb_2024_us_county_20m.zip').items():
    if f[:2] == '72': continue
    col = RUST if older(B, f) and older(A, f) else ACC if older(B, f) else '#e4dfd2'; t = at(f)
    for r in rings: q = [tuple(v * z for v in t(p)) for p in r]; g.polygon(q, fill=col); g.line(q, fill=PAPER, width=2)
for f, rings in shapes('cb_2024_us_state_20m.zip').items():
    if f[:2] == '72': continue
    t = at(f)
    for r in rings: g.line([tuple(v * z for v in t(p)) for p in r], fill='#faf9f5', width=8)
big = big.resize((W, c.H), Image.Resampling.LANCZOS); hi = top - 60; c.i.paste(big.crop((0, int(hi), W, int(top + 1780))), (0, int(hi)))
y = top + 1690; x = 1005
for col, txt in ((RUST, 'since 2020 or before'), (ACC, 'new by 2025'), ('#e4dfd2', 'more children, or as many')): c.d.rectangle([x, y, x + 70, y + 70], fill=col); c.t(x + 85, y + 35, txt, 56, INK2, 600, 'lm'); x += 85 + c.w(txt, 56, 600) + 36
c.save(y + 150, ['April 1, 2020 and July 1, 2025. The country as a whole still has more children: 72.0 million, and 64.6 million people aged 65 and older.', 'Source: U.S. Census Bureau, county estimates by age, 2026, our count.'])
