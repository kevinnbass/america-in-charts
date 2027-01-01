#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, YEARS, share, sales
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
    c.head('U.S. general stores, 1992 to 2025', ['The big box beat the', 'department store, 84% to 5%'], ['Share of all sales at general merchandise stores, the ones', 'that sell a bit of everything, every full year'])
    x0, x1, y0, y1 = 280, 2750, 2900, 1180; X = lambda y: x0 + (y - a) * (x1 - x0) / (z - a); Y = lambda p: y0 - p * (y0 - y1) / 100
    for p in (0, 20, 40, 60, 80, 100): c.d.rectangle([x0, Y(p) - 2, x1, Y(p) + 1], fill=LINE); c.t(x0 - 30, Y(p), f'{p}%', 78, MUTE, 400, 'rm')
    for y in (a, 2003, 2010, 2020, z): b = y in (a, z); c.t(X(y), y0 + 35, str(y), 84, INK if b else MUTE, 700 if b else 400, 'ma')
    def label(x, y, num, size, words, col, al, w=88):
        f = c.d.textbbox((x, y), num, font=font('i', size, 700), anchor=al); g = [c.d.textbbox((x, y + w + 24 + int(1.1 * w) * i), q, font=font('i', w, 600), anchor=al) for i, q in enumerate(words)]
        c.d.rectangle([min(f[0], *(q[0] for q in g)) - 16, f[1] - 14, max(f[2], *(q[2] for q in g)) + 16, g[-1][3] + 10], fill=PAPER); c.t(x, y, num, size, col, 700, al)
        for i, q in enumerate(words): c.t(x, y + w + 24 + int(1.1 * w) * i, q, w, INK2, 600, al)
    n = lambda k, y: f'{share(k, y):.0f}%'
    label(X(a) + 50, Y(88), n('department', a), 220, ['Department stores'], ACCT, 'ls'); label(X(z) - 10, Y(31), n('department', z), 220, ['Department stores'], ACCT, 'rs')
    label(X(a) + 20, Y(50), n('clubs', a), 180, ['Warehouse clubs', 'and supercenters'], INK, 'ls', 76); label(X(z) - 10, Y(64), n('clubs', z), 220, ['Warehouse clubs', 'and supercenters'], INK, 'rs')
    for k, col, mark in (('clubs', INK2, INK), ('department', ACC, ACCT)):
        pts = [(X(y), Y(share(k, y))) for y in YEARS]; c.d.line(pts, fill=col, width=26, joint='curve')
        for i, (x, y) in enumerate(pts): e = i in (0, len(pts) - 1); r = 36 if e else 17; c.d.ellipse([x - r, y - r, x + r, y + r], fill=mark if e else col)
    c.foot(3075, ['Not all retail: online and mail-order houses are counted apart. A discount store', 'with much fresh food counts as a supercenter. Other general stores not drawn.', 'Source: Census Bureau, Monthly Retail Trade Survey, December 16, 2026.']); c.save('CARD.png')
def card2():
    m = {y: sales('department', y) / 1000 for y in YEARS}; a, z = YEARS[0], YEARS[-1]; c = Card(3750)
    c.head('U.S. department stores, 1992 to 2025', ['Department stores sold $232 billion', 'in 2000, $47 billion in 2025'], ['Sales in each full year, in billions of dollars,', 'rising prices not taken out'])
    x0, x1, y0, y1 = 330, 2830, 2960, 1180; g = (x1 - x0) / len(YEARS); Y = lambda v: y0 - v * (y0 - y1) / 250; X = lambda y: x0 + g * (y - a + .5)
    for v in (0, 50, 100, 150, 200, 250): c.d.rectangle([x0, Y(v) - 2, x1, Y(v) + 1], fill=LINE); c.t(x0 - 30, Y(v), f'${v}' if v else '0', 78, MUTE, 400, 'rm')
    for y in YEARS: c.d.rectangle([X(y) - g * .39, Y(m[y]), X(y) + g * .39, y0], fill=ACCT if y in (2000, z) else PALE)
    for y in (a, 2000, 2010, 2020, z): b = y in (2000, z); c.t(X(y), y0 + 35, str(y), 84, INK if b else MUTE, 700 if b else 400, 'ma')
    c.t(X(2000), Y(250) - 35, f'${m[2000]:.0f} billion', 150, ACCT, 700, 'ms'); c.t(X(z) + g * .39, Y(88), f'${m[z]:.0f} billion', 130, ACCT, 700, 'rs')
    c.foot(3135, ['Discount stores that added much fresh food are counted as supercenters instead.', 'Sales have been between $45 and $47 billion since 2021.', 'Source: Census Bureau, Monthly Retail Trade Survey, December 16, 2026.']); c.save('CARD_2.png')
card1(); card2()
