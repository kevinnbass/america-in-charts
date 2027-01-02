#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, PERIODS, OLD, BOY, jobs, share
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, SOFT, GREY = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#f1dcd2', '#8d877b'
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
def lines(c, val, top, ticks, lab, y0, y1):
    yrs = [int(p) for p in PERIODS]; x0, x1 = 330, 2800; X = lambda y: x0 + (y - 2000) * (x1 - x0) / 26; Y = lambda v: y0 - v * (y0 - y1) / top
    for p in ticks: c.d.rectangle([x0, Y(p) - 2, x1, Y(p) + 1], fill=LINE); c.t(x0 - 30, Y(p), lab(p), 78, MUTE, 400, 'rm')
    for g, col in ((BOY, INK), (OLD, ACC)):
        pts = [(X(y), Y(val(str(y), g))) for y in yrs]; c.d.line(pts, fill=col, width=24, joint='curve')
        for x, y in pts: c.d.ellipse([x - 18, y - 18, x + 18, y + 18], fill=col)
        for x, y in (pts[0], pts[-1]): c.d.ellipse([x - 36, y - 36, x + 36, y + 36], fill=ACCT if g == OLD else col)
    for y in (2000, 2005, 2010, 2015, 2020, 2026): b = y in (2000, 2026); c.t(X(y), y0 + 35, str(y), 84, INK if b else MUTE, 700 if b else 400, 'ma')
    return X, Y
def million(v): return f'{v / 1e6:.2f} million'
def card1():
    c = Card(3750); c.head('United States, 2000 to 2026', ['More men 75 and older work', 'than boys of 16 and 17'], ['People with a job in an average month of each year'])
    v = jobs; X, Y = lines(c, v, 1.5e6, (0, 5e5, 1e6, 1.5e6), lambda p: {0: '0', 5e5: '0.5M', 1e6: '1M', 1.5e6: '1.5M'}[p], 2960, 1060)
    c.t(X(2002) + 40, Y(v('2000', BOY)) - 10, 'Boys 16 and 17', 92, INK, 700, 'ls'); c.t(X(2002) + 40, Y(v('2000', BOY)) + 20, '1.4 million', 120, INK, 700, 'la')
    c.t(X(2000) + 20, Y(3.05e5), 'Men 75 and older', 92, ACCT, 700, 'ls'); c.t(X(2000) + 20, Y(3.05e5) + 30, million(v('2000', OLD)), 120, ACCT, 700, 'la')
    c.t(X(2026) + 30, Y(v('2026', OLD)) - 70, million(v('2026', OLD)), 150, ACCT, 700, 'rs')
    c.t(X(2026) + 30, Y(v('2026', BOY)) + 170, million(v('2026', BOY)), 150, INK, 700, 'ra')
    x, y = X(2010), Y((v('2010', OLD) + v('2010', BOY)) / 2); c.d.ellipse([x - 62, y - 62, x + 62, y + 62], outline=INK, width=8); c.d.line([(x, y + 62), (x, y + 230)], fill=INK, width=8); c.t(x - 90, y + 250, 'The lines cross in 2010', 88, INK, 600, 'la')
    c.foot(3135, ['2026 is the twelve months to November. Estimates from a survey, soldiers and', "prisoners not counted. Source: Census Bureau's monthly job survey, our count."]); c.save('CARD.png')
def card2():
    c = Card(3750); c.head('United States, 2000 to 2026', ['34 of 100 boys worked in 2000,', '19 of 100 in 2026'], ['How many of every 100 in each group had a job'])
    v = share; X, Y = lines(c, v, 40, (0, 10, 20, 30, 40), str, 2960, 1060); n = lambda p, g: f'{v(p, g):.0f} of 100'
    c.t(X(2001) + 60, Y(v('2000', BOY)) - 20, 'Boys 16 and 17', 92, INK, 700, 'ls'); c.t(X(2001) + 60, Y(v('2000', BOY)) + 5, n('2000', BOY), 150, INK, 700, 'la')
    c.t(X(2000) + 20, Y(5.2), 'Men 75 and older', 92, ACCT, 700, 'ls'); c.t(X(2000) + 20, Y(5.2) + 25, n('2000', OLD), 120, ACCT, 700, 'la')
    c.t(X(2026) + 30, Y(23.6), n('2026', BOY), 150, INK, 700, 'rs'); c.t(X(2026) + 30, Y(8.4), n('2026', OLD), 150, ACCT, 700, 'ra')
    c.foot(3135, ['2026 is the twelve months to November. Estimates from a survey, soldiers and', "prisoners not counted. Source: Census Bureau's monthly job survey, our count."]); c.save('CARD_2.png')
card1(); card2()
