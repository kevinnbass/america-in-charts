#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, YEARS, H1, H4, share, other, first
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
    a, z = YEARS[0], YEARS[-1]; c = Card(3750)
    c.head('American homes, 1940 to 2026', ['From 76% to 47%: the married', 'home is now a minority'], ['Share of all homes headed by a married couple,', 'with or without children'])
    x0, x1, y0, y1 = 280, 2750, 2960, 1180; X = lambda y: x0 + (y - a) * (x1 - x0) / (z - a); Y = lambda p: y0 - p * (y0 - y1) / 85
    pts = [(X(y), Y(share(y))) for y in YEARS]
    c.d.polygon([(x0, y0)] + pts + [(x1, y0)], fill=SOFT)
    for p in (0, 25, 75): c.d.rectangle([x0, Y(p) - 2, x1, Y(p) + 1], fill=LINE); c.t(x0 - 30, Y(p), f'{p}%', 78, MUTE, 400, 'rm')
    for x in range(x0, x1 - 20, 54): c.d.rectangle([x, Y(50) - 4, x + 32, Y(50) + 3], fill=INK2)
    c.t(x0 - 30, Y(50), '50%', 78, INK, 700, 'rm')
    (ax, ay), (bx, by) = pts[0], pts[1]                                     # no years 1941 to 1946 in the table: dots, no line
    for k in range(1, 6): u = k / 6; x, y = ax + u * (bx - ax), ay + u * (by - ay); c.d.ellipse([x - 7, y - 7, x + 7, y + 7], fill=ACC)
    c.d.line(pts[1:], fill=ACC, width=24, joint='curve')
    for y in (a, z): c.d.ellipse([X(y) - 36, Y(share(y)) - 36, X(y) + 36, Y(share(y)) + 36], fill=ACCT)
    b = 2008; assert share(b) < 50 and all(share(y) >= 50 for y in YEARS if y < b); c.d.ellipse([X(b) - 30, Y(share(b)) - 30, X(b) + 30, Y(share(b)) + 30], fill=PAPER, outline=ACCT, width=12)
    c.t(X(b), Y(50) - 190, f'{b}: below half', 88, INK, 700, 'ms'); c.t(X(b), Y(50) - 90, 'for the first time', 88, INK2, 400, 'ms')
    for y in (a, 1960, 1980, 2000, z): e = y in (a, z); c.t(X(y), y0 + 35, str(y), 84, INK if e else MUTE, 700 if e else 400, 'ma')
    c.t(X(a) + 70, Y(32), f'{share(a):.0f}%', 270, INK, 700, 'ls'); c.t(X(a) + 80, Y(32) + 110, f'in {a}', 92, INK2, 600, 'ls')
    c.t(X(z) - 60, Y(18), f'{share(z):.0f}%', 270, ACCT, 700, 'rs'); c.t(X(z) - 70, Y(18) + 110, f'in {z}', 92, INK2, 600, 'rs')
    c.foot(3135, ['1940 is the census, 1947 to 2026 a yearly survey. No numbers for 1941 to 1946.', 'The number of married homes grew, from 27 to 65 million. All homes grew faster.', 'Shares worked out from the Census Bureau\'s table HH-1, November 2026.']); c.save('CARD.png')
def card2():
    c = Card(3750); c.head('American homes, 1940 and 2026', ['Other homes now outnumber', 'married homes, 72 million to 65'], ['Number of homes headed by a married couple,', 'and of all other homes'])
    base, tall, top = 2850, 1620, 80000; b = 420; mid = (L + 680, R - 680); H = lambda v: v / top * tall
    for m, name, get, pale, dark in ((mid[0], ('Headed by a', 'married couple'), lambda y: first(H1, y)['D'], GREY, '#8c867a'), (mid[1], ('All other', 'homes'), other, PALE, ACCT)):
        for y, x, col in ((1940, m - b - 20, pale), (2026, m + 20, dark)):
            v = get(y); c.d.rectangle([x, base - H(v), x + b, base], fill=col); c.t(x + b / 2, base - H(v) - 75, f'{v / 1000:.1f}', 170, ACCT if col == ACCT else INK, 700, 'ms'); c.t(x + b / 2, base - H(v) - 15, 'million', 62, INK2, 500, 'ms')
            c.t(x + b / 2, base + 28, str(y), 84, INK if y == 2026 else MUTE, 700 if y == 2026 else 400, 'ma')
        c.t(m, base + 150, ' '.join(name), 92, INK, 700, 'ma')
    one = first(H4, 2026)['C']; x = mid[1] + 20; c.d.rectangle([x, base - H(one) - 4, x + b, base - H(one) + 4], fill=PAPER)
    for j, (t, s, w) in enumerate(((f'{one / 1000:.1f} million', 62, 700), ('of them: one', 62, 400), ('person, alone', 62, 400))): c.t(x + b / 2, base - H(one) / 2 - 80 + 84 * j, t, s, PAPER, w, 'mm')
    c.d.rectangle([L, base, R, base + 4], fill=INK2)
    c.foot(3160, ['Other homes: people living alone, relatives, unmarried couples, roommates.', 'The table of homes with one person starts in 1960. 1940 is a census, 2026 a survey.', 'Source: Census Bureau, tables HH-1 and HH-4, November 2026.']); c.save('CARD_2.png')
card1(); card2()
