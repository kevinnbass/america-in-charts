#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, series
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, SOFT = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#f1dcd2'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s, h): s.i = Image.new('RGB', (W, h), PAPER); s.d = ImageDraw.Draw(s.i); s.h = h
    def t(s, x, y, txt, size, col=INK, wt=400, a='la', k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col, anchor=a); b = s.d.textbbox((x, y), txt, font=f, anchor=a); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= s.h, ('runs out', txt, b); return b
    def head(s, kick, title, sub):
        s.t(L, 95, kick.upper(), 72, MUTE, 600); s.d.rectangle([L, 205, R, 208], fill=LINE); y = 255; z = 236
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in title) > R - L: z -= 2
        for l in title: s.t(L, y, l, z, INK, 650, k='n'); y += int(z * 1.05)
        y += 30
        for l in sub: s.t(L, y, l, 90, INK2); y += 115
        return y
    def foot(s, y, src):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 40
        for l in src: s.t(L, y, l, 70, MUTE); y += 90
        s.i = s.i.crop((0, 0, W, y + 40)); s.h = y + 40
    def save(s, n): assert s.h <= 1.25 * W, s.h; s.i.save(f'{ROOT}/{n}', optimize=True)
S = series(); D = {r[0]: r for r in S}
x0, x1, y0, y1 = 250, 2790, 3030, 1120
X = lambda y: x0 + (y - 1941) * (x1 - x0) / 85
def grid(c, Y):
    for p in (0, 1, 2, 3): c.d.rectangle([x0, Y(p) - 2, x1, Y(p) + 1], fill=LINE if p else MUTE); c.t(L, Y(p) - 18, f'{p} million' if p == 3 else str(p), 78, MUTE, 400, 'ls')
def card1():
    c = Card(3750); c.head('United States, 1941 to 2026', ['Births beat deaths by 2.7 million', "in 1957. Now it's 536,000."], ['Births minus deaths, each year'])
    Y = lambda p: y0 - p * (y0 - y1) / 3; grid(c, Y); pts = [(X(r[0]), Y(r[4] / 1e6)) for r in S]
    c.d.polygon([(x0, y0)] + pts + [(x1, y0)], fill=SOFT)
    for p in (1, 2): c.d.rectangle([x0, Y(p) - 1, x1, Y(p)], fill=LINE)
    c.d.line(pts, fill=ACC, width=24, joint='curve')
    for y in (1957, 2026): x, z = X(y), Y(D[y][4] / 1e6); c.d.ellipse([x - 36, z - 36, x + 36, z + 36], fill=ACCT)
    b = c.t(X(1957) + 75, Y(2.731) - 15, '2.7 million', 190, INK, 700, 'ls'); c.t(b[2] + 40, Y(2.731) - 15, 'in 1957', 90, INK2, 600, 'ls')
    c.t(X(2016), Y(.6), '536,000', 190, ACCT, 700, 'rs'); c.t(X(2016), Y(.6) + 110, 'in 2026, with twice', 84, INK2, 600, 'rs'); c.t(X(2016), Y(.6) + 210, 'as many people', 84, INK2, 600, 'rs')
    for y in (1941, 1957, 1980, 2000, 2026): b = y in (1957, 2026); c.t(X(y), y0 + 35, str(y), 84, INK if b else MUTE, 700 if b else 400, 'ma')
    c.foot(3200, ['Years end June 30; 1988 to 1999 are calendar years. No number for 2000 and 2010.', 'Source: U.S. Census Bureau, population estimates, newest release December 17, 2026.']); c.save('CARD.png')
def card2():
    c = Card(3750); c.head('United States, 1941 to 2026', ['From 2021 to 2025, immigration', 'made most of the growth'], ['What America gained each year: births minus deaths,', 'and people moving in minus people moving out'])
    Y = lambda p: 2960 - p * (2960 - 1250) / 3; grid(c, Y)
    for k, col, w in ((5, INK2, 17), (4, ACC, 24)): c.d.line([(X(r[0]), Y(r[k] / 1e6)) for r in S], fill=col, width=w, joint='curve')
    for k, col in ((5, INK), (4, ACCT)):
        for y in ((1957, 2026) if k == 4 else (2024, 2026)): x, z = X(y), Y(D[y][k] / 1e6); c.d.ellipse([x - 32, z - 32, x + 32, z + 32], fill=col)
    c.t(X(1957) + 75, Y(2.731) - 10, 'Births minus deaths', 104, ACCT, 700, 'ls'); c.t(X(1964) + 20, Y(2.731) + 105, '2.7 million in 1957', 90, ACCT, 600, 'ls')
    c.t(X(1944), Y(.58), 'Net immigration', 104, INK2, 700, 'ls')
    c.t(X(2024) - 60, Y(2.734) + 15, '2.7 million', 104, INK, 700, 'rs'); c.t(X(2024) - 60, Y(2.734) + 120, 'in 2024', 90, INK2, 600, 'rs')
    c.t(X(2018), Y(.05), '-28,000 in 2026', 84, INK, 600, 'rs')
    for y in (1941, 1957, 1980, 2000, 2026): b = y in (1957, 2026); c.t(X(y), 2960 + 70, str(y), 84, INK if b else MUTE, 700 if b else 400, 'ma')
    c.foot(3200, ['Years end June 30; 1988 to 1999 are calendar years. No number for 2000 and 2010.', 'Immigration was measured in different ways over the years.', 'Source: U.S. Census Bureau, newest release December 17, 2026.']); c.save('CARD_2.png')
card1(); card2()
