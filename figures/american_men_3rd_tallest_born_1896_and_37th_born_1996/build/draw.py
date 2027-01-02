#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, MEN, US, YEARS, rank, feet
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s, h): s.i = Image.new('RGB', (W, h), PAPER); s.d = ImageDraw.Draw(s.i); s.h = h
    def t(s, x, y, txt, size, col=INK, wt=400, a='la', k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col, anchor=a); b = s.d.textbbox((x, y), txt, font=f, anchor=a); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= s.h, ('runs out', txt, b); return b
    def head(s, kick, title, sub=()):
        s.t(L, 95, kick.upper(), 72, MUTE, 600); s.d.rectangle([L, 205, R, 208], fill=LINE); y = 255; z = 236
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in title) > R - L: z -= 2
        for l in title: s.t(L, y, l, z, INK, 650, k='n'); y += int(z * 1.05)
        y += 30
        for l in sub: s.t(L, y, l, 84, INK2); y += 108
        return y
    def foot(s, y, src):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 40
        for l in src: s.t(L, y, l, 70, MUTE); y += 90
        s.i = s.i.crop((0, 0, W, y + 40)); s.h = y + 40
    def save(s, n): assert s.h <= 1.25 * W, s.h; s.i.save(f'{ROOT}/{n}', optimize=True)
def dot(c, x, y, r, col): c.d.ellipse([x - r, y - r, x + r, y + r], fill=col)
def label(c, x, y, big, words, size, col, a='ls'):
    f = c.d.textbbox((x, y), big, font=font('i', size, 700), anchor=a); g = c.d.textbbox((x, y + 118), words, font=font('i', 92, 600), anchor=a)
    c.d.rectangle([min(f[0], g[0]) - 14, f[1] - 14, max(f[2], g[2]) + 14, g[3] + 10], fill=PAPER); c.t(x, y, big, size, col, 700, a); c.t(x, y + 118, words, 92, INK2, 600, a)
def years(c, X, y):
    for v in (1896, 1921, 1946, 1971, 1996): e = v in (1896, 1996); c.t(X(v), y, str(v), 84, INK if e else MUTE, 700 if e else 400, 'ma')
def card():
    c = Card(3750); c.head('American men among 200 countries', ['American men went from third', 'tallest in the world to 37th'], ['Rank by average height, by year of birth'])
    x0, x1, y0, y1 = 330, 2750, 1080, 2930; X = lambda v: x0 + (v - 1896) * (x1 - x0) / 100; Y = lambda r: y0 + (r - 1) * (y1 - y0) / 39
    for r in (1, 10, 20, 30, 40): c.d.rectangle([x0, Y(r) - 2, x1, Y(r) + 1], fill=LINE); c.t(x0 - 40, Y(r), str(r), 78, MUTE, 400, 'rm')
    pts = [(X(v), Y(rank(MEN, v))) for v in YEARS]; c.d.line(pts, fill=ACC, width=26, joint='curve')
    for p in pts: dot(c, *p, 13, ACC)
    for p in (pts[0], pts[-1]): dot(c, *p, 40, ACCT)
    label(c, X(1896) + 10, Y(11.8), '3rd', 'born in 1896', 250, INK); label(c, X(1974), Y(36.6), '37th', 'born in 1996', 330, ACCT, 'rs'); years(c, X, 2990)
    c.foot(3160, ['A statistical estimate. Countries near each other differ by millimeters.', 'Source: NCD Risk Factor Collaboration, eLife, 2016.']); c.save('CARD.png')
def card_2():
    c = Card(3750); c.head('Average height of men, by year of birth', ['Americans started taller than the', 'Dutch and ended 2 inches shorter'], ['Men born from 1896 to 1996'])
    x0, x1, y0, y1 = 930, 2100, 2930, 1080; lo, hi = 66, 72; X = lambda v: x0 + (v - 1896) * (x1 - x0) / 100; Y = lambda cm: y0 - (cm / 2.54 - lo) * (y0 - y1) / (hi - lo)
    for i in range(lo, hi + 1): y = Y(i * 2.54); c.d.rectangle([x0, y - 2, x1, y + 1], fill=LINE); c.t(L, y, f"{i // 12} ft{f' {i % 12}' if i % 12 else ''}", 78, MUTE, 400, 'lm')
    for n, col, mark in (('Netherlands', INK2, INK), (US, ACC, ACCT)):
        pts = [(X(v), Y(MEN[n][v])) for v in YEARS]; c.d.line(pts, fill=col, width=26, joint='curve'); dot(c, *pts[0], 36, mark); dot(c, *pts[-1], 36, mark)
        label(c, x1 + 70, pts[-1][1] + 20, feet(MEN[n][1996]), 'Dutch men' if n != US else 'American men', 128, mark)
    for n, col in ((US, ACCT), ('Netherlands', INK)): c.t(x0 - 60, Y(MEN[n][1896]), feet(MEN[n][1896]), 92, col, 700, 'rm')
    years(c, X, 2990); c.foot(3160, ['A statistical estimate. The scale starts at 5 ft 6 in, not at zero.', 'Source: NCD Risk Factor Collaboration, eLife, 2016.']); c.save('CARD_2.png')
card(); card_2()
