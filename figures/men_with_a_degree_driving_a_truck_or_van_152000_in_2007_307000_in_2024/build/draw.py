#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, YEARS, n, median, T, DE, W as WITH, O as WITHOUT, A as ALL
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, SOFT, GREY = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#f1dcd2', '#bdb7aa'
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
def k(v): return f'{round(v / 1000)},000'
def card1():
    c = Card(3750); c.head('American men with a four-year degree, 2007 to 2024', ['Graduates driving trucks and', 'deliveries doubled since 2007'], ["Men with a bachelor's degree or more, by the job they work in"])
    x0, x1, y0, y1 = 330, 2750, 2910, 1090; X = lambda y: x0 + (y - 2007) * (x1 - x0) / 17; Y = lambda p: y0 - p * (y0 - y1) / 350000
    for p in (0, 100000, 200000, 300000): c.d.rectangle([x0, Y(p) - 2, x1, Y(p) + 1], fill=LINE); c.t(x0 - 30, Y(p), f'{p // 1000}k' if p else '0', 78, MUTE, 400, 'rm')
    pts = [(X(y), Y(n(y, T))) for y in YEARS]; den = [(X(y), Y(n(y, DE))) for y in YEARS]
    c.d.polygon([(x0, y0)] + pts + [(x1, y0)], fill=SOFT); c.d.line(den, fill=INK2, width=16, joint='curve'); c.d.line(pts, fill=ACC, width=26, joint='curve')
    for x, y in pts: c.d.ellipse([x - 17, y - 17, x + 17, y + 17], fill=ACC)
    for x, y in (pts[0], pts[-1]): c.d.ellipse([x - 38, y - 38, x + 38, y + 38], fill=ACCT)
    for x, y in (den[0], den[-1]): c.d.ellipse([x - 28, y - 28, x + 28, y + 28], fill=INK2)
    for y in (2007, 2012, 2018, 2024): b = y in (2007, 2024); c.t(X(y), y0 + 35, str(y), 84, INK if b else MUTE, 700 if b else 400, 'ma')
    c.t(X(2007) + 10, Y(207000), k(n(2007, T)), 190, INK, 700, 'ls'); c.t(X(2007) + 15, Y(181000), 'in 2007', 88, INK2, 600, 'ls')
    c.t(X(2024) - 420, Y(313000), k(n(2024, T)), 230, ACCT, 700, 'rs'); c.t(X(2024) - 425, Y(279500), 'drove trucks or delivered', 96, ACCT, 700, 'rs'); c.t(X(2024) - 425, Y(261000), 'for a living in 2024', 96, ACCT, 700, 'rs')
    c.t(X(2024) - 20, Y(76000), f'{k(n(2024, DE))} were dentists', 110, INK2, 700, 'rs')
    c.foot(3085, ['Counted from the American Community Survey. 2020 is left out. Drivers who also', 'sell from their truck are in it. Margin of error in 2024: 13,000 drivers, 7,000 dentists.', 'Source: U.S. Census Bureau, public use files 2007 to 2024.']); c.save('CARD.png')
def card2():
    c = Card(3750); y = c.head('American men working full time all year, 2024', ['The truck paid the same', 'with a degree or without'], ['Typical pay for the year: half made more, half made less']) + 90
    for i, (l, g, col) in enumerate((('Truck and delivery drivers with a four-year degree', WITH, ACCT), ('Truck and delivery drivers without one', WITHOUT, ACC), ('All men with a four-year degree', ALL, GREY))):
        v = median(2024, g); c.t(L, y, l, 104, INK, 700); y += 150; x = L + v / 105000 * (R - L); c.d.rectangle([L, y, x, y + 270], fill=col)
        c.t(L + 50, y + 135, f'${v:,}', 190, INK if col == GREY else PAPER, 700, 'lm'); y += 270 + 130
    c.foot(y + 10, ['Men who usually worked 35 hours or more a week, 50 weeks or more. Wages and own', 'business, 2024 dollars. The first bar is known to about $4,400 either way. A four-year', 'degree means a bachelor\'s or more. Source: U.S. Census Bureau, public use file 2024.']); c.save('CARD_2.png')
card1(); card2()
