#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, share, married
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
def area(s, name, kick, title, sub, foot, top, grid, unit, big, marks, years):
    """marks: year, text anchor, x and y of the big number's foot in chart units; the grid is cut where a number stands, the line never"""
    c = Card(3750); c.head(kick, title, sub); a, b = min(s), max(s); x0, x1, y0, y1 = 330, 2770, 2990, 1080
    X = lambda y: x0 + (y - a) * (x1 - x0) / (b - a); Y = lambda p: y0 - p * (y0 - y1) / top
    for p in grid: c.d.rectangle([x0, Y(p) - 2, x1, Y(p) + 1], fill=LINE); c.t(x0 - 55, Y(p), unit(p), 78, MUTE, 400, 'rm')
    pts = [(X(y), Y(p)) for y, p in s.items()]
    for y, an, mx, my in marks:
        x, z = X(mx), Y(my); w = c.d.textlength(big(s[y]), font=font('i', 250, 700)); l = x if an == 'ls' else x - w
        for p in grid:
            if z - 300 < Y(p) < z + 30: c.d.rectangle([l - 30, Y(p) - 10, l + w + 30, Y(p) + 10], fill=PAPER)
    c.d.polygon([(x0, y0)] + pts + [(x1, y0)], fill=SOFT); c.d.line(pts, fill=ACC, width=24, joint='curve')
    for y, an, mx, my in marks:
        x, z = X(y), Y(s[y]); c.d.ellipse([x - 36, z - 36, x + 36, z + 36], fill=ACCT); new = y == b
        c.t(X(mx), Y(my) - 100, big(s[y]), 250, ACCT if new else INK, 700, an); c.t(X(mx), Y(my), f'in {y}', 92, INK2, 600, an)
    for y in years: k = y in [m[0] for m in marks]; c.t(X(y), y0 + 35, str(y), 84, INK if k else MUTE, 700 if k else 400, 'ma')
    c.foot(3165, foot); c.save(name)
pc = lambda p: f'{p}%'
area(share(), 'CARD.png', 'United States, 1940 to 2025', ['Babies born to unmarried', 'mothers: 5% in 1960, 38% in 2025'], ['Share of all babies born in the year'], ['Every year. Highest: 41% in 2009. Birth certificates.', 'Source: National Center for Health Statistics; Congressional Research Service.'],
     50, (0, 10, 20, 30, 40), pc, lambda v: f'{v:.0f}%', [(1960, 'ms', 1960, 10.5), (2025, 'rs', 2026, 45)], (1940, 1960, 1980, 2000, 2025))
m = {y: v[0] / 1e6 for y, v in married().items()}
area(m, 'CARD_2.png', 'United States, 1960 to 2025', ['Babies with a married mother:', '4.0 million, then 2.2 million'], ['Babies born to a married mother in the year, in millions'], ['Every year. Lowest: 2.15 million in 2020. Birth certificates.', 'Source: National Center for Health Statistics; our subtraction.'],
     5, (0, 1, 2, 3, 4), lambda p: str(p), lambda v: f'{v:.1f} million', [(1960, 'ls', 1962, 4.45), (2025, 'rs', 2026, 2.9)], (1960, 1980, 2000, 2025))
