#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, NEW, THEN, BOTH, ahead
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, SOFT, GREY = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#f6e4dc', '#8f897d'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s, h): s.i = Image.new('RGB', (W, h), PAPER); s.d = ImageDraw.Draw(s.i); s.h = h
    def t(s, x, y, txt, size, col=INK, wt=400, a='la', k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col, anchor=a); b = s.d.textbbox((x, y), txt, font=f, anchor=a); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= s.h, ('runs out', txt, b); return b
    def head(s, title, sub):
        y = 110; z = 290
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in title) > R - L: z -= 2
        for l in title: s.t(L, y, l, z, INK, 650, k='n'); y += int(z * 1.05)
        y += 40
        for l in sub: s.t(L, y, l, 88, INK2); y += 112
        return y
    def foot(s, y, src):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 40
        for l in src: s.t(L, y, l, 70, MUTE); y += 90
        s.i = s.i.crop((0, 0, W, y + 40)); s.h = y + 40
    def save(s, n): assert s.h <= 1.25 * W, s.h; s.i.save(f'{ROOT}/{n}', optimize=True)
def strip(c, data, keys, x0, base, step, lo, hi, names=()):
    """one dot a country: columns of equal steps of the ratio women to men (log scale), no column crosses the line where both are even"""
    col = {}; at = {}; r = step * .44
    for k in sorted(keys, key=lambda k: (k in names, k)):
        v = math.log2(data[k][1] / data[k][2]) if data[k][1] else lo; i = math.floor(min(max(v, lo), hi) / UNIT); col.setdefault(i, []).append(k)
    for i, ks in col.items():
        for j, k in enumerate(ks):
            x = x0 + (i + .5) * step; y = base - (j + .5) * step; at[k] = (x, y, len(ks)); w = data[k][1] > data[k][2]
            c.d.ellipse([x - r, y - r, x + r, y + r], fill=ACCT if k in names and w else INK if k in names else ACC if w else GREY)
    return at, max(map(len, col.values()))
UNIT = .1
def card1():
    c = Card(3750); c.head(['The world drove straight past', 'equality in college'], ['Each dot is a country. Who has more students in college,', 'in the newest count of each (2022 to 2026)?'])
    x0, base, step = 880, 2740, 84
    c.d.rectangle([x0, 1000, R, base], fill=SOFT)
    strip(c, NEW, NEW, x0, base, step, -1.0, 2.3)
    c.d.rectangle([x0 - 4, 1000, x0 + 4, base + 40], fill=INK); c.d.rectangle([L, base, R, base + 4], fill=GREY)
    w = ahead(NEW, NEW); m = len(NEW) - w
    c.t(x0 - 70, 1320, str(m), 300, INK2, 700, 'rs'); c.t(x0 - 70, 1430, 'countries:', 88, INK2, 600, 'rs'); c.t(x0 - 70, 1538, 'more men', 88, INK2, 600, 'rs')
    c.t(R - 70, 1400, str(w), 420, ACCT, 700, 'rs'); c.t(R - 70, 1525, 'countries:', 104, ACCT, 600, 'rs'); c.t(R - 70, 1650, 'more women', 104, ACCT, 600, 'rs')
    c.t(x0, base + 60, 'even', 84, INK, 700, 'ma')
    for v, s in ((1, ('2 women', 'for every man')), (2, ('4 women', 'for every man'))):
        x = x0 + v / UNIT * step; c.d.rectangle([x - 2, base, x + 2, base + 40], fill=GREY)
        if x < R: 
            for j, l in enumerate(s): c.t(x, base + 60 + 92 * j, l, 78, MUTE, 400, 'ma')
    c.foot(3010, ['College: two-year programs up to doctorates. 145 of 193 UN member states have a', 'count for these years. Source: UNESCO, release of December 7, 2026.']); c.save('CARD.png')
def card2():
    c = Card(3750); c.head(['Around 1971, women were', 'ahead in 6 of 81 countries'], ['The same 81 countries twice. Each dot is a country,', 'by who has more students in college.'])
    x0, step = 1790, 54
    for base, d, yr, col in ((1670, THEN, 'Around 1971', INK), (2560, NEW, 'Newest count', ACCT)):
        top = base - 760; c.d.rectangle([x0, top, R, base], fill=SOFT); strip(c, d, BOTH, x0, base, step, -3.0, 1.95)
        c.d.rectangle([x0 - 4, top, x0 + 4, base + 25], fill=INK); c.d.rectangle([L, base, R, base + 4], fill=GREY)
        w = ahead(d, BOTH); c.t(L, top + 90, yr, 104, INK, 700, 'ls'); e = c.t(L, top + 290, str(len(BOTH) - w), 210, INK2, 700, 'ls'); c.t(e[2] + 35, top + 290, 'more men', 92, INK2, 600, 'ls')
        c.t(R - 50, top + 260, str(w), 270, ACCT, 700, 'rs'); c.t(R - 50, top + 365, 'more women', 84, ACCT, 600, 'rs')
    b = 2560
    for v, s in ((-2, '4 men'), (-1, '2 men'), (0, 'even'), (1, '2 women')):
        x = x0 + v / UNIT * step; c.d.rectangle([x - 2, b, x + 2, b + 30], fill=GREY); c.t(x, b + 50, s, 78, INK if v == 0 else MUTE, 700 if v == 0 else 400, 'ma')
        if v: c.t(x, b + 138, 'to 1 woman' if v < 0 else 'to 1 man', 62, MUTE, 400, 'ma')
    c.foot(2815, ['Around 1971: the year 1971, or 1970 or 1972 where 1971 is missing. Newest count: 2022', 'to 2026. Far left: more than 7 men to 1 woman. Source: UNESCO, December 7, 2026.']); c.save('CARD_2.png')
card1(); card2()
