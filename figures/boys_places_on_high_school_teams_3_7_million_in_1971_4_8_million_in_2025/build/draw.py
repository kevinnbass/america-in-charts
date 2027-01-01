#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, BOYS, GIRLS
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, SOFT, GREY = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#f1dcd2', '#a39e92'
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
    def foot(s, y, src):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 40
        for l in src: s.t(L, y, l, 70, MUTE); y += 90
        s.i = s.i.crop((0, 0, W, y + 40)); s.h = y + 40
    def save(s, n): assert s.h <= 1.25 * W, s.h; s.i.save(f'{ROOT}/{n}', optimize=True)
X0, X1, Y0, Y1 = 280, 2750, 3070, 1180
X = lambda y: X0 + (y - 1971) * (X1 - X0) / 54
Y = lambda v: Y0 - v / 1e6 * (Y0 - Y1) / 5
def dash(c, a, b, col, w):
    for i in range(0, 9, 2): c.d.line([(a[0] + (b[0] - a[0]) * i / 9, a[1] + (b[1] - a[1]) * i / 9), (a[0] + (b[0] - a[0]) * (i + 1) / 9, a[1] + (b[1] - a[1]) * (i + 1) / 9)], fill=col, width=w)
def series(c, s, col, w, r):
    ys = sorted(s)
    for a, b in zip(ys, ys[1:]):
        p, q = (X(a), Y(s[a])), (X(b), Y(s[b]))
        if b == a + 1: c.d.line([p, q], fill=col, width=w)
        else: dash(c, p, q, col, max(8, w - 8))
    for y in ys: c.d.ellipse([X(y) - r, Y(s[y]) - r, X(y) + r, Y(s[y]) + r], fill=col)
def end(c, s, col, r):
    for y in (1971, 2025): c.d.ellipse([X(y) - r, Y(s[y]) - r, X(y) + r, Y(s[y]) + r], fill=col)
def axes(c):
    for m in range(6): c.d.rectangle([X0, Y(m * 1e6) - 2, X1, Y(m * 1e6) + 1], fill=LINE); c.t(X0 - 30, Y(m * 1e6), f'{m}M' if m else '0', 78, MUTE, 400, 'rm')
    for y, l in ((1971, '1971-72'), (1989, '1989-90'), (2007, '2007-08'), (2025, '2025-26')): b = y in (1971, 2025); c.t(X(y) + (30 if y == 1971 else -40 if y == 2025 else 0), Y0 + 35, l, 84, INK if b else MUTE, 700 if b else 400, 'ma')
m1 = lambda v: f'{v / 1e6:.1f}'
SRC = 'Source: National Federation of State High School Associations, 2026.'
def card1():
    c = Card(3750); c.head('United States, 1971-72 to 2025-26', ["Boys' places on school teams:", f'{m1(BOYS[1971])} million then, {m1(BOYS[2025])} million now'], ['Places filled by boys on high school sports teams, every sport'])
    axes(c); ys = sorted(BOYS); c.d.polygon([(X0, Y0)] + [(X(y), Y(BOYS[y])) for y in ys] + [(X1, Y0)], fill=SOFT); series(c, BOYS, ACC, 24, 15); end(c, BOYS, ACCT, 36)
    c.t(X0 + 60, Y(1.55e6), m1(BOYS[1971]), 300, INK, 700, 'ls'); c.t(X0 + 70, Y(1.55e6) + 115, 'million in 1971-72', 92, INK2, 600, 'ls')
    c.t(X1 - 40, Y(1.55e6), m1(BOYS[2025]), 300, ACCT, 700, 'rs'); c.t(X1 - 40, Y(1.55e6) + 115, 'million in 2025-26', 92, INK2, 600, 'rs')
    c.foot(3245, ['A boy who plays two sports counts twice. Dashes: years without a count.', SRC]); c.save('CARD.png')
def card2():
    c = Card(3750); c.head('United States, 1971-72 to 2025-26', ['Girls got their teams.', 'Boys kept theirs.'], ['Places on high school teams since 1971-72: girls from 0.3 to', '3.7 million, boys from 3.7 to 4.8 million'])
    axes(c); series(c, GIRLS, GREY, 20, 13); series(c, BOYS, ACC, 24, 15); end(c, BOYS, ACCT, 36); end(c, GIRLS, MUTE, 30)
    c.t(X(1981), Y(4.45e6), 'Boys', 130, ACCT, 700, 'ls'); c.t(X(1981), Y(4.45e6) + 105, f'{m1(BOYS[1971])} million, now {m1(BOYS[2025])} million', 84, INK2, 600, 'ls')
    c.t(X(1985), Y(0.62e6), 'Girls', 130, MUTE, 700, 'ls'); c.t(X(1985), Y(0.62e6) + 105, f'{m1(GIRLS[1971])} million, now {m1(GIRLS[2025])} million', 84, INK2, 600, 'ls')
    c.foot(3245, ['A student who plays two sports counts twice. Dashes: years without a count.', SRC]); c.save('CARD_2.png')
card1(); card2()
