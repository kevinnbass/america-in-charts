#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, YEARS, DEC, YOUNG, share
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
        for l in sub: s.t(L, y, l, 84, INK2); y += 108
        return y
    def foot(s, y, src):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 40
        for l in src: s.t(L, y, l, 70, MUTE); y += 90
        s.i = s.i.crop((0, 0, W, y + 40)); s.h = y + 40
    def save(s, n): assert s.h <= 1.25 * W, s.h; s.i.save(f'{ROOT}/{n}', optimize=True)
def card1():
    m = {y: share(y, y) for y in YEARS}; f = {y: share(y, y, 'women') for y in YEARS}; c = Card(3750)
    c.head('United States, 1972 to 2024', ['34% of men went to church', 'nearly every week. Now 22%.'], ['Share at religious services every week or nearly every week'])
    x0, x1, y0, y1 = 280, 2760, 3070, 1130; X = lambda y: x0 + (y - 1972) * (x1 - x0) / 52; Y = lambda p: y0 - p * (y0 - y1) / 50
    for p in (0, 10, 20, 30, 40, 50): c.d.rectangle([x0, Y(p) - 2, x1, Y(p) + 1], fill=LINE); c.t(x0 - 30, Y(p), f'{p}%', 78, MUTE, 400, 'rm')
    pts = [(X(y), Y(p)) for y, p in m.items()]; c.d.polygon([(x0, y0)] + pts + [(x1, y0)], fill=SOFT); c.d.line([(X(y), Y(p)) for y, p in f.items()], fill='#a39e92', width=14, joint='curve'); c.d.line(pts, fill=ACC, width=24, joint='curve')
    for y in YEARS: c.d.ellipse([X(y) - 15, Y(m[y]) - 15, X(y) + 15, Y(m[y]) + 15], fill=ACC)
    for y in (1972, 2024): x, z = X(y), Y(m[y]); c.d.ellipse([x - 36, z - 36, x + 36, z + 36], fill=ACCT); z = Y(f[y]); c.d.ellipse([x - 24, z - 24, x + 24, z + 24], fill=MUTE)
    for y in (1972, 1990, 2010, 2024): b = y in (1972, 2024); c.t(X(y), y0 + 35, str(y), 84, INK if b else MUTE, 700 if b else 400, 'ma')
    c.t(X(1972) + 60, Y(13.5), f'{m[1972]:.0f}%', 250, INK, 700, 'ls'); c.t(X(1972) + 70, Y(13.5) + 110, 'of men in 1972', 92, INK2, 600, 'ls')
    c.t(X(2024) - 40, Y(6.5), f'{m[2024]:.0f}%', 250, ACCT, 700, 'rs'); c.t(X(2024) - 40, Y(6.5) + 110, 'of men in 2024', 92, INK2, 600, 'rs')
    c.t(X(1974), Y(46.3), f'Women {f[1972]:.0f}%', 92, MUTE, 600, 'ls'); c.t(X(2024), Y(36.5), f'Women {f[2024]:.0f}%', 92, MUTE, 600, 'rs')
    c.foot(3245, ['Every survey. Adults 18 and older. Since 2021 many answer online.', 'Source: General Social Survey, NORC at the University of Chicago. Our count.']); c.save('CARD.png')
def card2():
    s = {k: share(l, h, ages=YOUNG) for k, (l, h) in DEC.items()}; c = Card(3750); c.head('United States, 1972 to 2024', ['23% of young men went', 'nearly every week. Now 14%.'], ['Men under 35 at religious services every week or nearly', 'every week, all surveys of each decade together'])
    x0, x1, y0, y1 = 280, 2850, 3010, 1260; X = lambda i: x0 + 215 + i * (x1 - x0 - 430) / 5; Y = lambda p: y0 - p * (y0 - y1) / 25
    for p in (0, 10, 20): c.d.rectangle([x0, Y(p) - 2, x1, Y(p) + 1], fill=LINE); c.t(x0 - 30, Y(p), f'{p}%', 78, MUTE, 400, 'rm')
    for i, (k, p) in enumerate(s.items()):
        b = i in (0, 5); h = 130 if b else 100; c.d.rectangle([X(i) - 145, Y(p) - 30 - h, X(i) + 145, Y(p) - 1], fill=PAPER); c.d.rectangle([X(i) - 145, Y(p), X(i) + 145, y0], fill=ACCT if b else '#dc9a80')
        c.t(X(i), Y(p) - 30, f'{p:.0f}%', 150 if b else 105, (ACCT if i else INK) if b else INK2, 700 if b else 600, 'ms'); c.t(X(i), y0 + 35, k, 84, INK if b else MUTE, 700 if b else 400, 'ma')
    c.foot(3185, ['1970s: from 1972. 2020s: 2021, 2022 and 2024. At least 1,038 young men a bar.', 'Source: General Social Survey, NORC at the University of Chicago. Our count.']); c.save('CARD_2.png')
card1(); card2()
