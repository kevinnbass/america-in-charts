#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, YEARS, BY, ages, pct, same_ages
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
    m = {y: float(BY[y]['p']['movers']) for y in YEARS}; a, z = YEARS[0], YEARS[-1]; c = Card(3750)
    c.head('United States, people age 1 and older', ['In 1948, 20% of America moved.', 'In 2023, 8% did.'], ['Share of people living in a different home', 'than a year earlier, every year it was asked'])
    x0, x1, y0, y1 = 280, 2750, 2960, 1180; X = lambda y: x0 + (y - a) * (x1 - x0) / (z - a); Y = lambda p: y0 - p * (y0 - y1) / 25
    for p in (0, 5, 10, 15, 20, 25): c.d.rectangle([x0, Y(p) - 2, x1, Y(p) + 1], fill=LINE); c.t(x0 - 30, Y(p), f'{p}%', 78, MUTE, 400, 'rm')
    runs = []
    for y in YEARS:
        if runs and runs[-1][-1] == y - 1: runs[-1].append(y)
        else: runs.append([y])
    for r in runs:
        pts = [(X(y), Y(m[y])) for y in r]
        if len(r) > 1: c.d.polygon([(pts[0][0], y0)] + pts + [(pts[-1][0], y0)], fill=SOFT); c.d.line(pts, fill=ACC, width=24, joint='curve')
    for y in YEARS: q = 15; c.d.ellipse([X(y) - q, Y(m[y]) - q, X(y) + q, Y(m[y]) + q], fill=ACC)
    for y in (a, z): c.d.ellipse([X(y) - 36, Y(m[y]) - 36, X(y) + 36, Y(m[y]) + 36], fill=ACCT)
    for y in (a, 1960, 1980, 2000, z): b = y in (a, z); c.t(X(y), y0 + 35, str(y), 84, INK if b else MUTE, 700 if b else 400, 'ma')
    c.t(X(a) + 60, Y(9), f'{m[a]}%', 225, INK, 700, 'ls'); c.t(X(a) + 70, Y(9) + 110, f'in {a}', 92, INK2, 600, 'ls')
    for p in (15, 20): c.d.rectangle([X(2004), Y(p) - 3, x1 + 2, Y(p) + 2], fill=PAPER)
    c.t(X(z), Y(17.2), f'{m[z]}%', 250, ACCT, 700, 'rs'); c.t(X(z), Y(17.2) + 110, f'in {z}', 92, INK2, 600, 'rs')
    c.foot(3135, ['Survey estimates. Not asked in 1972 to 1975 and 1977 to 1980. Question reworded', 'in 2004. The table ends in 2023. Source: Census Bureau, table A-1, December 2024.']); c.save('CARD.png')
def card2():
    c = Card(3750); c.head('United States, people who moved within a year', ['Every age group moved less', 'in 2023 than in 1948'], ['Share of each age group living in', 'a different home than a year earlier'])
    base, tall = 2860, 1560; g = (R - L) / 7; b = 172
    c.d.rectangle([1870, 1130, 1940, 1200], fill=PALE); c.t(1970, 1165, '1948', 92, INK2, 600, 'lm'); c.d.rectangle([2330, 1130, 2400, 1200], fill=ACCT); c.t(2430, 1165, '2023', 92, ACCT, 700, 'lm')
    for i, (k, n, m, n2, m2) in enumerate(ages()):
        mid = L + g * (i + .5)
        for p, x, col, ink in ((m / n * 100, mid - b - 5, PALE, INK2), (m2 / n2 * 100, mid + 5, ACCT, ACCT)):
            h = p / 40 * tall; c.d.rectangle([x, base - h, x + b, base], fill=col); c.t(x + b / 2, base - h - 22, f'{p:.0f}%', 88, ink, 700, 'ms')
        c.t(mid, base + 35, k.replace('65 and older', '65 and up'), 76, INK, 600, 'ma')
    c.d.rectangle([L, base, R, base + 4], fill=GREY)
    c.foot(3060, [f'With the ages of 1948, the share for everyone in 2023 would be {same_ages()}% instead of {BY[2023]["p"]["movers"]}%.', 'Survey estimates. Source: Census Bureau, reports of January 1949 and December 2024.']); c.save('CARD_2.png')
card1(); card2()
