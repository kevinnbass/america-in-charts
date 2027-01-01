#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, YEARS, share
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, SOFT, PALE, GREY = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#f1dcd2', '#e9b9a5', '#bdb7aa'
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
        for l in sub: s.t(L, y, l, 84, INK2); y += 108
        return y
    def foot(s, y, src):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 40
        for l in src: s.t(L, y, l, 70, MUTE); y += 90
        s.i = s.i.crop((0, 0, W, y + 40)); s.h = y + 40
    def save(s, n): assert s.h <= 1.25 * W, s.h; s.i.save(f'{ROOT}/{n}', optimize=True)
def card1():
    m = {y: share('all', y) for y in YEARS}; a, z = YEARS[0], YEARS[-1]; c = Card(3750)
    c.head('United States, new single-family houses', ['HOAs cover 64% of new houses,', 'up from 46% in 2009'], ['Share of the single-family houses finished each year that are in', 'a homeowners association (HOA), where membership is mandatory'])
    x0, x1, y0, y1 = 280, 2750, 2960, 1180; X = lambda y: x0 + (y - a) * (x1 - x0) / (z - a); Y = lambda p: y0 - p * (y0 - y1) / 80
    for p in (0, 20, 40, 60, 80): c.d.rectangle([x0, Y(p) - 2, x1, Y(p) + 1], fill=LINE); c.t(x0 - 30, Y(p), f'{p}%', 78, MUTE, 400, 'rm')
    pts = [(X(y), Y(p)) for y, p in m.items()]; c.d.polygon([(x0, y0)] + pts + [(x1, y0)], fill=SOFT); c.d.line(pts, fill=ACC, width=24, joint='curve')
    for y in YEARS: c.d.ellipse([X(y) - 20, Y(m[y]) - 20, X(y) + 20, Y(m[y]) + 20], fill=ACC)
    for y in (a, z): c.d.ellipse([X(y) - 36, Y(m[y]) - 36, X(y) + 36, Y(m[y]) + 36], fill=ACCT)
    for y in (a, 2015, 2020, z): b = y in (a, z); c.t(X(y), y0 + 35, str(y), 84, INK if b else MUTE, 700 if b else 400, 'ma')
    c.t(X(a) + 60, Y(25), f'{m[a]}%', 250, INK, 700, 'ls'); c.t(X(a) + 70, Y(25) + 110, f'in {a}', 92, INK2, 600, 'ls')
    c.t(X(z) - 60, Y(43), f'{m[z]}%', 250, ACCT, 700, 'rs'); c.t(X(z) - 70, Y(43) + 110, f'in {z}', 92, INK2, 600, 'rs')
    c.foot(3135, ['New houses only, not all homes. Estimates from a survey of builders and owners,', 'standard error 3 points. Source: Census Bureau, release of July 1, 2026.']); c.save('CARD.png')
def card2():
    c = Card(3750); c.head('United States, new single-family houses', ['Built for sale: 78% in an HOA,', 'up from 62% in 2009'], ['Share of the houses finished in 2009 and in 2025 that are in', 'a homeowners association (HOA), by how they were built'])
    base, tall = 2760, 1500; g = (R - L) / 3; b = 330
    for i, (k, l) in enumerate((('for_sale', ('Built for sale', 'with the land')), ('contractor', ("On the owner's land", 'by a contractor')), ('owner', ("On the owner's land", 'by the owner')))):
        mid = L + g * (i + .5)
        for y, x, col, ink in ((2009, mid - b - 12, PALE, INK2), (2025, mid + 12, ACCT, ACCT)):
            p = share(k, y); h = p / 80 * tall; c.d.rectangle([x, base - h, x + b, base], fill=col); c.t(x + b / 2, base - h - 28, f'{p}%', 150, ink, 700, 'ms'); c.t(x + b / 2, base + 28, str(y), 84, INK if y == 2025 else MUTE, 700 if y == 2025 else 400, 'ma')
        for j, t in enumerate(l): c.t(mid, base + 165 + 98 * j, t, 84, INK, 600 if j == 0 else 400, 'ma')
    c.d.rectangle([L, base, R, base + 4], fill=GREY)
    c.foot(3160, ['Standard errors: 4, 4 and 2 points. Houses built for rent are not shown separately.', 'Estimates from a survey. Source: Census Bureau, release of July 1, 2026.']); c.save('CARD_2.png')
card1(); card2()
