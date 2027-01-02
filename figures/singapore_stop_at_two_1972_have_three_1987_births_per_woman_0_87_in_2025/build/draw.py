#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, YEARS, S, gen
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, FILL = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#f0dcd1'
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
    c = Card(3750); c.head('Singapore, 1960 to 2025', ['Singapore asked for two children,', 'then three. It got 0.87'], ['Births per woman in each year'])
    x0, x1, y0, y1 = 270, 2780, 3060, 1000; X = lambda y: x0 + (y - 1960) * (x1 - x0) / 65; V = lambda v: y0 - v * (y0 - y1) / 6
    for p in range(0, 7, 1): c.d.rectangle([x0, V(p) - 2, x1, V(p) + 1], fill=LINE); c.t(x0 - 35, V(p), str(p), 84, MUTE, 400, 'rm')
    pts = [(X(y), V(S[y])) for y in YEARS]; c.d.polygon([(x0, y0)] + pts + [(x1, y0)], fill=FILL)
    for p in (1, 2, 3, 4, 5): c.d.rectangle([x0, V(p) - 1, x1, V(p)], fill=LINE)
    c.d.line(pts, fill=ACC, width=26, joint='curve')
    for a, b, z, w in ((1972, 5.55, 1010, 300), (1987, 3.75, 1420, 460)): c.d.rectangle([X(a) + 10, V(b) - 12, X(a) + z, V(b) + w], fill=PAPER)
    c.d.rectangle([2300, V(2) - 6, 2830, V(2) + 6], fill=PAPER)
    for y, top in ((1972, 5.55), (1987, 3.75)): c.d.rectangle([X(y) - 4, V(top), X(y) + 4, V(S[y])], fill=INK2)
    c.t(X(1972) + 45, V(5.55) - 8, '1972', 92, MUTE, 600); c.t(X(1972) + 45, V(5.55) + 100, '"Stop at two"', 146, INK, 700)
    c.t(X(1987) + 45, V(3.75) - 8, '1987', 92, MUTE, 600); c.t(X(1987) + 45, V(3.75) + 100, '"Have three, or more', 134, INK, 700); c.t(X(1987) + 45, V(3.75) + 255, 'if you can afford it"', 134, INK, 700)
    for y in (1972, 1987, 2025): c.d.ellipse([X(y) - 36, V(S[y]) - 36, X(y) + 36, V(S[y]) + 36], fill=ACCT if y == 2025 else INK)
    c.t(x1 + 25, V(1.28) - 100, f'{S[2025]:.2f}', 220, ACCT, 700, 'rs'); c.t(x1 + 25, V(1.28), 'in 2025', 96, INK2, 600, 'rs')
    for y in (1960, 1972, 1987, 2000, 2010, 2025): b = y in (1972, 1987, 2025); c.t(X(y), y0 + 35, str(y), 88, INK if b else MUTE, 700 if b else 400, 'ma')
    c.foot(3225, ['Births were falling before 1972. The chart shows no cause.', 'Sources: World Bank (1960 to 2024), Government of Singapore (2025).']); c.save('CARD.png')
def person(d, x, y, h, col):
    x, r, w = round(x), 23, 34; d.ellipse([x - r, y, x + r, y + 2 * r], fill=col); d.rounded_rectangle([x - w, y + 54, x + w, y + h], radius=26, fill=col, corners=(True, True, False, False))
def card2():
    k, g = (int(v + .5) for v in gen(S[2025])); c = Card(3750); y = c.head('Singapore, at the birth rate of 2025', ['100 people, 44 children,', '19 grandchildren'], ['If women keep having 0.87 children on average']) + 70
    for n, w, col in ((100, 'people', INK2), (k, 'children', ACC), (g, 'grandchildren', ACCT)):
        q = c.t(L, y + 190, str(n), 210, col, 700, 'ls'); c.t(q[2] + 45, y + 190, w, 104, INK2, 600, 'ls'); y += 250; p = (R - L) / 25
        for i in range(n): person(c.d, L + p * (i % 25 + .5), y + i // 25 * 168, 138, col)
        y += ((n - 1) // 25 + 1) * 168 + 65
    c.foot(int(y), ['A simple calculation: the birth rate stays at 0.87, and half are women.', 'Source: Singapore\'s deputy prime minister to parliament, February 26, 2026.']); c.save('CARD_2.png')
card1(); card2()
