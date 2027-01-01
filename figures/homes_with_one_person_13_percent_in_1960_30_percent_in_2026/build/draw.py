#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, homes, rates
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
def frame(c, x0, x1, Y, X, ps, ys, ends, yl):
    for p in ps: c.d.rectangle([x0, Y(p) - 2, x1, Y(p) + 1], fill=LINE); c.t(x0 - 30, Y(p), f'{p}%', 78, MUTE, 400, 'rm')
    for y in ys: c.t(X(y), yl + 35, str(y), 84, INK if y in ends else MUTE, 700 if y in ends else 400, 'ma')
def line(c, pts, col):
    c.d.line(pts, fill=col, width=22, joint='curve')
    for x, y in pts[1:-1]: dot(c, x, y, 15, col)
    for x, y in (pts[0], pts[-1]): dot(c, x, y, 36, col)
def card1():
    h = homes(); c = Card(3750); c.head('United States, 1960 to 2026', ['America is becoming a country', 'that lives alone'], ['Share of American homes, by the number of', 'people who live in them'])
    x0, x1, y0, y1 = 280, 2770, 3060, 1130; X = lambda y: x0 + 40 + (y - 1960) * (x1 - x0 - 80) / 66; Y = lambda p: y0 - p * (y0 - y1) / 36
    frame(c, x0, x1, Y, X, (0, 10, 20, 30), (1960, 1980, 2000, 2026), (1960, 2026), y0)
    line(c, [(X(y), Y(v['s5'])) for y, v in h.items()], INK2); line(c, [(X(y), Y(v['s1'])) for y, v in h.items()], ACC)
    a, z = h[1960], h[2026]
    c.t(X(1960) - 20, Y(26), f"{a['s5']:.0f}%", 190, INK2, 700, 'ls'); c.t(X(1960) - 20, Y(6.9), f"{a['s1']:.0f}%", 190, ACCT, 700, 'ls')
    c.t(X(2026) + 20, Y(31.6), f"{z['s1']:.0f}%", 230, ACCT, 700, 'rs'); c.t(X(2026) + 20, Y(4.2), f"{z['s5']:.1f}%", 190, INK2, 700, 'rs')
    c.t(X(1999), Y(27.5), 'one person', 110, ACCT, 700, 'ms'); c.t(X(1999), Y(6.6), 'five people or more', 110, INK2, 700, 'ms')
    c.foot(3245, ['Each dot is one year.', 'Source: U.S. Census Bureau, Current Population Survey, table HH-4.']); c.save('CARD.png')
def card2():
    r = rates(); c = Card(3750); c.head('United States, 1967 to 2026', ['Living alone more than doubled', 'for adults under 65'], ['Share of adults who live alone,', 'by age'])
    x0, x1, y0, y1 = 280, 2770, 3060, 1130; X = lambda y: x0 + 40 + (y - 1967) * (x1 - x0 - 80) / 59; Y = lambda p: y0 - p * (y0 - y1) / 37
    frame(c, x0, x1, Y, X, (0, 10, 20, 30), (1967, 1980, 2000, 2026), (1967, 2026), y0)
    for i, col in ((1, INK2), (0, ACC)):
        k = [y for y in r if y < 2026]; pts = [(X(y), Y(r[y][i])) for y in k]; c.d.line(pts, fill=col, width=22, joint='curve')
        for x, y in pts[1:]: dot(c, x, y, 15, col)
        (a, b), (p, q) = pts[-1], (X(2026), Y(r[2026][i]))
        for j in range(1, 7, 2): c.d.line([(a + (p - a) * j / 7, b + (q - b) * j / 7), (a + (p - a) * (j + 1) / 7, b + (q - b) * (j + 1) / 7)], fill=col, width=12)
        for x, y in (pts[0], (p, q)): dot(c, x, y, 36, col)
    c.t(X(1967) - 20, Y(16.8), f'{r[1967][1]:.0f}%', 190, INK2, 700, 'ls'); c.t(X(1967) - 20, Y(6.9), f'{r[1967][0]:.0f}%', 190, ACCT, 700, 'ls')
    c.t(X(2026) + 20, Y(32.2), f'{r[2026][1]:.0f}%', 190, INK2, 700, 'rs'); c.t(X(2026) + 20, Y(13.2), f'{r[2026][0]:.0f}%', 230, ACCT, 700, 'rs')
    c.t(X(1995), Y(33.5), '65 and older', 110, INK2, 700, 'ms'); c.t(X(1995), Y(13), '18 to 64', 110, ACCT, 700, 'ms')
    c.foot(3245, ['Each dot is one year. 2026 is our count of the public survey file.', 'Source: U.S. Census Bureau, Current Population Survey, tables AD-3.']); c.save('CARD_2.png')
card1(); card2()
