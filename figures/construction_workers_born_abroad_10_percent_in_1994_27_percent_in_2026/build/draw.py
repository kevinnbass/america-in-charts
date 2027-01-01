#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, share, everybody
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, FILL, GREY = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#f1dcd2', '#8f897d'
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
    def dot(s, p, r, col): s.d.ellipse([p[0] - r, p[1] - r, p[0] + r, p[1] + r], fill=col)
Y0, Y1, TOP, X0, X1 = 2960, 1090, 40, 330, 2790
Y = lambda v: Y0 - v * (Y0 - Y1) / TOP
def picture(k, first, ticks, kick, title, sub, foot, name, extra):
    c = Card(3750); c.head(kick, title, sub); ys = range(first, 2027); X = lambda y: X0 + (y - first) * (X1 - X0) / (2026 - first)
    own, rest = [(X(y), Y(share(k, y))) for y in ys], [(X(y), Y(everybody(y))) for y in ys]
    c.d.polygon([(X0, Y0)] + own + [(X1, Y0)], fill=FILL)
    for v in (0, 10, 20, 30): c.d.rectangle([X0, Y(v) - 2, X1, Y(v) + 1], fill=LINE); c.t(X0 - 30, Y(v), f'{v}%' if v else '0', 78, MUTE, 400, 'rm')
    c.d.line(rest, fill=GREY, width=18, joint='curve'); c.d.line(own, fill=ACC, width=24, joint='curve')
    for p in own[1:-1]: c.dot(p, 17, ACC)
    c.dot(rest[-1], 26, INK2); c.dot(own[0], 36, ACCT); c.dot(own[-1], 36, ACCT)
    for y in ticks: e = y in (first, 2026); c.t(X(y), Y0 + 35, str(y), 84, INK if e else MUTE, 700 if e else 400, 'ma')
    extra(c, X); c.foot(3135, foot); c.save(name)
def one(c, X):
    c.t(X0 + 8, Y(16.8), f"{share('C', 1994):.0f}%", 190, INK, 700, 'ls'); c.t(X0 + 8, Y(16.8) + 118, 'in 1994', 92, INK2, 600, 'ls')
    c.t(X1 + 30, Y(37.0), f"{share('C', 2026):.0f}%", 250, ACCT, 700, 'rs'); c.t(X1 + 30, Y(37.0) + 112, 'in 2026', 92, INK2, 600, 'rs')
    c.t(X(2025) + 20, Y(31.2), f"{share('C', 2024):.0f}% in 2024", 84, MUTE, 600, 'rs')
    c.t(X1 - 10, Y(15.3), f'All workers: {everybody(2026):.0f}%', 92, INK2, 600, 'rs')
    c.d.rectangle([X(2003) - 3, Y(share('C', 2003)) + 20, X(2003) + 3, Y0], fill=INK2); c.t(X(2003) + 35, Y(4.6), 'From 2003', 84, INK, 700, 'ls'); c.t(X(2003) + 35, Y(4.6) + 104, 'new industry codes', 84, INK2, 600, 'ls')
def two(c, X):
    c.t(X0 + 8, Y(26.3), f"{share('M', 2003):.0f}%", 190, INK, 700, 'ls'); c.t(X0 + 8, Y(26.3) + 118, 'in 2003', 92, INK2, 600, 'ls')
    c.t(X1 + 30, Y(35.6), f"{share('M', 2026):.0f}%", 250, ACCT, 700, 'rs'); c.t(X1 + 30, Y(35.6) + 112, 'in 2026', 92, INK2, 600, 'rs')
    c.t(X1 - 10, Y(15.3), f'All workers: {everybody(2026):.0f}%', 92, INK2, 600, 'rs')
picture('C', 1994, (1994, 2003, 2010, 2018, 2026), 'U.S. construction, November 1994 to November 2026', ['More than 1 in 4 construction', 'workers was born abroad'], ['Share of people working in construction who were', 'born abroad, each November'],
        ['Main job anywhere in the industry, office and self-employed included. Many', 'are U.S. citizens now. Our count from the survey files of the Census Bureau.'], 'CARD.png', one)
picture('M', 2003, (2003, 2010, 2018, 2026), 'U.S. computer and math jobs, 2003 to 2026', ['3 in 10 computer and math', 'workers were born abroad'], ['Share of people working in computer and math jobs', 'who were born abroad, each November'],
        ['Main job, in any industry. Older job codes don\'t match before 2003. Many are', 'U.S. citizens now. Our count from the survey files of the Census Bureau.'], 'CARD_2.png', two)
