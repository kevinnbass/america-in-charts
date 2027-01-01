#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, YEARS, INCOME, EXCISE, BOTH, SHARE
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, GREY = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#bdb7aa'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s, h): s.i = Image.new('RGB', (W, h), PAPER); s.d = ImageDraw.Draw(s.i); s.h = h
    def t(s, x, y, txt, size, col=INK, wt=400, a='la', k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col, anchor=a); b = s.d.textbbox((x, y), txt, font=f, anchor=a); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= s.h, ('runs out', txt, b); return b
    def head(s, kick, title, sub=()):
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
def patch(c, x, y, txt, size, col, wt, a):
    b = c.d.textbbox((x, y), txt, font=font('i', size, wt), anchor=a); c.d.rectangle([b[0] - 14, b[1] - 10, b[2] + 14, b[3] + 10], fill=PAPER); c.t(x, y, txt, size, col, wt, a)
def label(c, x, y, num, words, size, col, a='ls'):
    """a number with its words under it"""
    patch(c, x, y, num, size, col, 700, a)
    for i, w in enumerate(words): patch(c, x, y + 112 + 104 * i, w, 88, INK2, 600, a)
def plot(c, y0, y1, top, step, x1=2760):
    x0 = 330; X = lambda y: x0 + (y - YEARS[0]) * (x1 - x0) / (YEARS[-1] - YEARS[0]); Y = lambda v: y0 - v * (y0 - y1) / top
    for v in range(0, top + 1, step): c.d.rectangle([x0, Y(v) - 2, x1, Y(v) + 1], fill=LINE); c.t(x0 - 30, Y(v), f'{v}%' if v else '0', 78, MUTE, 400, 'rm')
    for y in (1934, 1950, 1970, 1990, 2010, 2026): e = y in (1934, 2026); c.t(X(y), y0 + 35, str(y), 84, INK if e else MUTE, 700 if e else 400, 'ma')
    return X, Y
def dot(c, x, y, r, col): c.d.ellipse([x - r, y - r, x + r, y + r], fill=col)
def line(c, X, Y, d, col, mark):
    pts = [(X(y), Y(d[y])) for y in YEARS]; c.d.line(pts, fill=col, width=24, joint='curve')
    for p in pts: dot(c, *p, 12, col)
    for p in (pts[0], pts[-1]): dot(c, *p, 36, mark)
whole = lambda v: f'{v:.0f}%'
def card():
    c = Card(3750); c.head('U.S. federal revenue, fiscal years 1934 to 2026', ['The income tax on people became', "Washington\u2019s main source of money"], ['Share of all money the federal government took in, without borrowing'])
    X, Y = plot(c, 2940, 1130, 60, 10)
    c.d.polygon([(X(1934), Y(0))] + [(X(y), Y(INCOME[y])) for y in YEARS] + [(X(2026), Y(0))], fill='#f1dcd2')
    line(c, X, Y, EXCISE, INK2, INK); line(c, X, Y, INCOME, ACC, ACCT)
    top = Y(EXCISE[1934]) - 95; patch(c, X(1934) + 62, top, whole(EXCISE[1934]), 190, INK, 700, 'ls')
    for i, w in enumerate(('taxes on goods', 'in 1934')): patch(c, X(1934) + 515, top - 88 + 95 * i, w, 88, INK2, 600, 'ls')
    c.t(X(2026) - 60, Y(25), whole(INCOME[2026]), 290, ACCT, 700, 'rs'); c.t(X(2026) - 60, Y(25) + 120, 'income tax on people', 92, INK2, 600, 'rs'); c.t(X(2026) - 60, Y(25) + 226, 'in 2026', 92, INK2, 600, 'rs')
    c.t(X(1934) + 30, Y(5.4), whole(INCOME[1934]), 145, ACCT, 700, 'ls'); c.t(X(1934) + 30, Y(5.4) + 105, 'income tax in 1934', 78, INK2, 600, 'ls')
    c.t(X(2026) - 60, Y(6.3), whole(EXCISE[2026]) + ' taxes on goods', 100, INK, 700, 'rs')
    c.foot(3115, ['Shares of federal revenue, not of anyone\u2019s pay. The income tax was 54% in 2022.', 'Taxes on goods: excise taxes, as on tobacco, alcohol, fuel, and some services.', 'Not drawn: corporate and payroll taxes, customs duties and the rest.', 'Source: White House budget office, Tables 2.1 and 2.2; Treasury for 2026.']); c.save('CARD.png')
def card_2():
    c = Card(3750); c.head('U.S. federal revenue, fiscal years 1934 to 2026', ['Income and payroll taxes brought in', '86% of federal revenue in 2026'], ['Share of all money the federal government took in, without borrowing'])
    X, Y = plot(c, 2940, 1130, 100, 20); base = [(X(y), Y(0)) for y in (2026, 1934)]
    c.d.polygon([(X(y), Y(BOTH[y])) for y in YEARS] + base, fill='#d8d3c6'); c.d.polygon([(X(y), Y(INCOME[y])) for y in YEARS] + base, fill='#f1dcd2')
    line(c, X, Y, INCOME, ACC, ACCT); line(c, X, Y, BOTH, INK2, INK)
    c.t(X(1999), Y(58), 'payroll taxes', 100, INK, 700, 'ms'); c.t(X(1999), Y(20), 'income tax on people', 100, ACCT, 700, 'ms')
    c.t(X(2026) + 30, Y(BOTH[2026]) - 60, whole(BOTH[2026]), 230, INK, 700, 'rs'); c.d.rectangle([X(1934) - 3, Y(75), X(1934) + 3, Y(BOTH[1934])], fill=INK2); label(c, X(1934) + 40, Y(67), whole(BOTH[1934]), ['in 1934'], 200, INK)
    c.foot(3115, ['Payroll taxes: Social Security, Medicare, unemployment insurance and other', 'retirement contributions. Social Security collections began in 1937.', 'The rest: corporate and excise taxes, customs duties, estate taxes, fees.', 'Source: White House budget office, Table 2.1; Treasury for 2026.']); c.save('CARD_2.png')
card(); card_2()
