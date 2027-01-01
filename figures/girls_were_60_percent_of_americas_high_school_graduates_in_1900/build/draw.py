#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, GRAD, BACH, share
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, SOFT, GREY = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#e9b9a5', '#bdb7aa'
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
def dot(c, x, y, r, col): c.d.ellipse([x - r, y - r, x + r, y + r], fill=col)
def plot(c, y0, y1, top, step, years, x0=330, x1=2780):
    X = lambda y: x0 + (y - 1870) * (x1 - x0) / (2023 - 1870); Y = lambda v: y0 - v * (y0 - y1) / top
    for v in range(0, top + 1, step):
        if v != 50: c.d.rectangle([x0, Y(v) - 2, x1, Y(v) + 1], fill=LINE)
        c.t(x0 - 30, Y(v), f'{v}%', 78, INK if v == 50 else MUTE, 700 if v == 50 else 400, 'rm')
    for y, bold in years: c.t(X(y), y0 + 35, str(y), 84, INK if bold else MUTE, 700 if bold else 400, 'ma')
    return X, Y
def half(c, X, Y, x0=330, x1=2780):
    """the line of one half, dashed, drawn over the filled area"""
    x = x0
    while x < x1: c.d.rectangle([x, Y(50) - 5, min(x + 44, x1), Y(50) + 4], fill=INK); x += 70
def area(c, X, Y, pts):
    c.d.polygon([(pts[0][0], Y(0))] + pts + [(pts[-1][0], Y(0))], fill='#f1dcd2')
def card():
    c = Card(3750); c.head("America's high school graduates, 1870 to 2023", ['Girls were already 60% of high', 'school graduates in 1900'], ["Boys' share of the graduates. Each dot is a school year", 'that the official table splits by sex'])
    X, Y = plot(c, 2960, 1290, 60, 10, ((1870, 0), (1900, 1), (1940, 0), (1980, 0), (2023, 1)))
    P = [(y, X(y), Y(share(b, g))) for y, s, b, g in GRAD]; pts = [(x, v) for y, x, v in P]; area(c, X, Y, pts); half(c, X, Y); c.d.line(pts, fill=ACC, width=22, joint='curve')
    for y, x, v in P: dot(c, x, v, 36 if y in (1900, 2023) else 17, ACCT if y in (1900, 2023) else ACC)
    c.t(X(1870) + 10, Y(50) - 34, 'Half', 84, INK, 700, 'ls')
    d = {y: (b, g) for y, s, b, g in GRAD}
    c.t(X(1900) - 60, Y(27), f'{share(*d[1900]):.0f}%', 270, ACCT, 700, 'ls'); c.t(X(1900) - 50, Y(27) + 118, 'boys in 1900', 92, INK2, 600, 'ls')
    c.t(X(2023) - 20, Y(36), f'{share(*d[2023]):.0f}%', 220, INK, 700, 'rs'); c.t(X(2023) - 20, Y(36) + 118, 'boys in 2023', 92, INK2, 600, 'rs')
    c.foot(3135, ['Until 1980 public and private schools, from 1998 public schools only. No split by sex', 'for the years between. Source: National Center for Education Statistics, table 219.10.']); c.save('CARD.png')
def card_2():
    c = Card(3750); c.head("America's college graduates, 1870 to 2023", ['Women went from 19% of', "bachelor's degrees to 58%"], ["Women's share of the bachelor's degrees. Each dot is", 'a school year in the official tables'])
    X, Y = plot(c, 2960, 1290, 60, 10, ((1870, 0), (1900, 1), (1940, 0), (1982, 0), (2023, 1)))
    P = [(y, X(y), Y(share(w, m))) for y, m, w, t in BACH]; pts = [(x, v) for y, x, v in P]; area(c, X, Y, pts); half(c, X, Y); c.d.line(pts, fill=ACC, width=22, joint='curve')
    for y, x, v in P: dot(c, x, v, 36 if y in (1900, 2023) else 15, ACCT if y in (1900, 2023) else ACC)
    c.t(X(1870) + 10, Y(50) - 34, 'Half', 84, INK, 700, 'ls')
    d = {y: (w, m) for y, m, w, t in BACH}
    c.t(X(1900) - 120, Y(8), f'{share(*d[1900]):.0f}%', 220, INK, 700, 'ls'); c.t(X(1900) - 110, Y(8) + 118, 'women in 1900', 92, INK2, 600, 'ls')
    c.t(X(2023) - 20, Y(36), f'{share(*d[2023]):.0f}%', 270, ACCT, 700, 'rs'); c.t(X(2023) - 20, Y(36) + 118, 'women in 2023', 92, INK2, 600, 'rs')
    c.foot(3135, ['Every tenth year up to 1980, then every year. Up to 1960 the count includes degrees', 'in law and medicine. Source: National Center for Education Statistics, 318.10, 322.20.']); c.save('CARD_2.png')
if __name__ == '__main__': card(); card_2()
