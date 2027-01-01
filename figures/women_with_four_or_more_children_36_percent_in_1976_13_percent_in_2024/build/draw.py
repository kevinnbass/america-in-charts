#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, h2, births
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
def dot(c, x, y, r, col): c.d.ellipse([x - r, y - r, x + r, y + r], fill=col)
def card1():
    s = {y: v['big'] for y, v in h2().items()}; c = Card(3750); c.head('United States, 1976 to 2024', ['America lost its big families'], ['Share of women aged 40 to 44 who have had', 'four or more children'])
    x0, x1, y0, y1 = 280, 2770, 2900, 1000; X = lambda y: x0 + (y - 1976) * (x1 - x0) / 48; Y = lambda p: y0 - p * (y0 - y1) / 42
    for p in (0, 10, 20, 30, 40): c.d.rectangle([x0, Y(p) - 2, x1, Y(p) + 1], fill=LINE); c.t(x0 - 30, Y(p), f'{p}%', 78, MUTE, 400, 'rm')
    pts = [(X(y), Y(p)) for y, p in s.items()]; c.d.polygon([(x0, y0)] + pts + [(x1, y0)], fill=SOFT); c.d.line(pts, fill=ACC, width=22, joint='curve')
    for x, y in pts[1:-1]: dot(c, x, y, 20, ACC)
    for y in (1976, 2024): dot(c, X(y), Y(s[y]), 38, ACCT)
    for y in (1976, 1990, 2000, 2010, 2024): b = y in (1976, 2024); c.t(X(y), y0 + 35, str(y), 84, INK if b else MUTE, 700 if b else 400, 'ma')
    c.t(X(1981) + 60, Y(33.5), f'{s[1976]:.0f}%', 260, INK, 700, 'ls'); c.t(X(1981) + 70, Y(33.5) + 105, 'in 1976', 92, INK2, 600, 'ls')
    c.d.rectangle([x1 - 560, Y(20) - 8, x1 + 5, Y(20) + 8], fill=PAPER); c.t(x1, Y(18.2), f'{s[2024]:.0f}%', 260, ACCT, 700, 'rs'); c.t(x1, Y(18.2) + 105, 'in 2024', 92, INK2, 600, 'rs')
    c.foot(3075, ['Each dot is one survey.', 'Source: U.S. Census Bureau, Current Population Survey, historical table 2.']); c.save('CARD.png')
def card2():
    b = [((p + q) / 2, s, n) for p, q, s, n in births()]; old = [x for x in b if 'census' in x[2]]; new = [x for x in b if 'survey' in x[2]]; dep = [x for x in old if x[0] == 1907.5][0]; now = new[-1]
    c = Card(3750); c.head('United States, women born 1895 to 1984', ['Big families were more common', 'in the Depression than now'], ['Share of women with four or more children,', 'by the year the women were born'])
    x0, x1, y0, y1 = 280, 2770, 2980, 1130; X = lambda y: x0 + (y - 1896) * (x1 - x0) / 87; Y = lambda p: y0 - p * (y0 - y1) / 42
    for p in (0, 10, 20, 30, 40): c.d.rectangle([x0, Y(p) - 2, x1, Y(p) + 1], fill=LINE); c.t(x0 - 30, Y(p), f'{p}%', 78, MUTE, 400, 'rm')
    for g in (old, new): c.d.line([(X(y), Y(p)) for y, p, _ in g], fill=ACC, width=22, joint='curve')
    (a, pa, _), (z, pz, _) = old[-1], new[0]; n = 11
    for i in range(1, n, 2): f = lambda t: (X(a + (z - a) * t / n), Y(pa + (pz - pa) * t / n)); c.d.line([f(i), f(i + 1)], fill='#dc9a80', width=12)
    for y, p, _ in old + new: dot(c, X(y), Y(p), 20, ACC)
    for q in (dep, now): dot(c, X(q[0]), Y(q[1]), 38, ACCT)
    for y in (1900, 1920, 1940, 1960, 1980): c.t(X(y), y0 + 35, str(y), 84, MUTE, 400, 'ma')
    c.d.rectangle([x0 + 20, Y(10) - 8, x0 + 1060, Y(10) + 8], fill=PAPER); c.t(x0 + 40, Y(13), f'{dep[1]:.0f}%', 250, INK, 700, 'ls'); c.t(x0 + 50, Y(13) + 105, 'of women who were', 84, INK2, 600, 'ls'); c.t(x0 + 50, Y(13) + 205, 'young in the Depression', 84, INK2, 600, 'ls')
    c.d.rectangle([x1 - 540, Y(20) - 8, x1 + 5, Y(20) + 8], fill=PAPER)
    c.t(x1, Y(18.2), f'{now[1]:.0f}%', 250, ACCT, 700, 'rs'); c.t(x1, Y(18.2) + 105, 'in 2024', 92, INK2, 600, 'rs')
    c.foot(3155, ['Women aged 40 to 64 in 1960, 40 to 44 from 1976 on. Dashed: born in between.', 'Source: U.S. Census Bureau, census of 1960 and Current Population Survey.']); c.save('CARD_2.png')
card1(); card2()
