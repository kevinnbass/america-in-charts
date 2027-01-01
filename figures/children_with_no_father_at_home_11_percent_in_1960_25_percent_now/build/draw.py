#!/usr/bin/env python3
"""Draws CARD.png (every year, 1960 to 2026) and CARD_2.png (100 children then and now). Needs Pillow."""
import os, sys
sys.dont_write_bytecode = True; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, ch1, share
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s, h): s.i = Image.new('RGB', (W, h), PAPER); s.d = ImageDraw.Draw(s.i); s.h = h
    def t(s, x, y, txt, size, col=INK, wt=400, a='la', k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col, anchor=a); b = s.d.textbbox((x, y), txt, font=f, anchor=a); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= s.h, ('text runs out', txt, b); return b
    def head(s, kick, title, sub):
        s.t(L, 95, kick.upper(), 72, MUTE, 600); s.d.rectangle([L, 205, R, 208], fill=LINE); y = 250; z = 236
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in title) > R - L: z -= 2
        for l in title: s.t(L, y, l, z, INK, 650, k='n'); y += int(z * 1.05)
        s.t(L, y + 25, sub, 92, INK2); return y + 150
    def foot(s, y, lines):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 40
        for l in lines: s.t(L, y, l, 72, MUTE); y += 92
        s.i = s.i.crop((0, 0, W, y + 40)); assert s.i.size[1] <= 1.25 * W
    def save(s, n): s.i.save(os.path.join(ROOT, n), optimize=True); print(n, s.i.size)
v = {y: share(r) for y, r in ch1().items()}; a, b = v[1960], v[2026]
def card1():
    c = Card(3750); top = c.head('American children under 18', ['No father at home: 11% of', f'children in 1960, {b:.0f}% now'], 'Children who live without a father in the home, 1960 to 2026')
    X0, X1, Y0, Y1 = 330, 2330, 2960, top + 200; X = lambda y: X0 + (y - 1960) * (X1 - X0) / 66; Y = lambda p: Y0 - p * (Y0 - Y1) / 30
    ys = sorted(v); c.d.polygon([(X(y), Y(v[y])) for y in ys] + [(X1, Y0), (X0, Y0)], fill='#f3e4da')
    for p in (0, 10, 20, 30): c.d.rectangle([X0, Y(p) - 2, X1, Y(p) + 1], fill=LINE); c.t(X0 - 62, Y(p), f'{p}%', 76, MUTE, a='rm')
    for y in (1960, 1980, 1996, 2010, 2026): e = y in (1960, 2026); c.t(X(y), Y0 + 40, str(y), 84 if e else 76, INK if e else MUTE, 700 if e else 400, 'ma')
    for y, z in zip(ys, ys[1:]):
        if z - y == 1: c.d.line([(X(y), Y(v[y])), (X(z), Y(v[z]))], fill=ACC, width=28); c.d.ellipse([X(z) - 13, Y(v[z]) - 13, X(z) + 13, Y(v[z]) + 13], fill=ACC)
        else:
            for j in range(6): q, r = j / 6, (j + .55) / 6; c.d.line([(X(y + (z - y) * q), Y(v[y] + (v[z] - v[y]) * q)), (X(y + (z - y) * r), Y(v[y] + (v[z] - v[y]) * r))], fill=ACC, width=24)
    for y in (1960, 1996, 2026): z = 38 if y != 1996 else 26; c.d.ellipse([X(y) - z, Y(v[y]) - z, X(y) + z, Y(v[y]) + z], fill=ACC)
    c.t(X(1960) + 50, Y(a) + 265, f'{a:.0f}%', 230, ACCT, 700, 'ls'); c.t(X(1960) + 56, Y(a) + 395, '1 in 9', 100, ACCT, 600, 'ls')
    c.t(1270, Y(a) + 235, 'In 2026: nearly 18 million', 82, INK2, 600, 'ls'); c.t(1270, Y(a) + 345, 'children. Nearly 9 million', 82, INK2, 600, 'ls'); c.t(1270, Y(a) + 455, 'of them are boys.', 82, INK2, 600, 'ls')
    c.t(X(1996), Y(30) - 32, f'{v[1996]:.0f}% in 1996', 80, INK2, 600, 'ms')
    c.t(X1 + 70, Y(b), f'{b:.0f}%', 230, ACCT, 700, 'lm'); c.t(X1 + 76, Y(b) + 145, '1 in 4', 100, ACCT, 600, 'la')
    c.foot(3160, ['Stepfathers and adoptive fathers count as fathers. Dashed: no count, 1961 to 1967.', 'Source: U.S. Census Bureau, table CH-1, November 2026, and survey file 2026 (boys).']); c.save('CARD.png')
def card2():
    c = Card(3750); top = c.head('American children under 18', ['Of 100 children, 11 had no', f'father at home. Now {b:.0f}.'], '100 squares are 100 children. Red: no father in the home')
    S, G = 116, 14; PW = 10 * S + 9 * G
    for x0, y in ((L, 1960), (R - PW, 2026)):
        n = round(v[y]); c.t(x0, top + 30, str(y), 150, INK, 700); y0 = top + 235
        for k in range(100): q, r = k % 10, k // 10; x, yy = x0 + q * (S + G), y0 + r * (S + G); c.d.rectangle([x, yy, x + S, yy + S], fill=ACC if k < n else '#dcd6c8')
        y1 = y0 + PW + 45; z = c.t(x0, y1, str(n), 250, ACCT, 700); c.t(z[2] + 40, y1 + 72, 'with no father', 88, ACCT, 600); c.t(z[2] + 40, y1 + 172, 'at home', 88, ACCT, 600)
    c.foot(y1 + 350, ['Stepfathers and adoptive fathers count as fathers.', 'Source: U.S. Census Bureau, table CH-1, November 2026.']); c.save('CARD_2.png')
card1(); card2()
