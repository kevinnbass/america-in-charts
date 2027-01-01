#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, SURVEYS, share
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, SOFT = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#f1dcd2'
W, L, R = 3000, 135, 2865
MID = dict(zip(SURVEYS, (1978, 1991, 2000.5, 2004.5, 2008.5, 2012.5, 2018.6, 2022.6)))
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
    def foot(s, y, src):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 40
        for l in src: s.t(L, y, l, 70, MUTE); y += 90
        s.i = s.i.crop((0, 0, W, y + 40)); s.h = y + 40
    def save(s, n): assert s.h <= 1.25 * W, s.h; s.i.save(f'{ROOT}/{n}', optimize=True)
def dot(c, x, y, r, col): c.d.ellipse([x - r, y - r, x + r, y + r], fill=col)
SRC = 'Source: National Center for Health Statistics; America\'s Children, 2025.'
b = share(); P = [(MID[s], b[s]) for s in SURVEYS]
def frame(c, x0, x1, y0, y1, a, z, top, grid, years):
    X = lambda y: x0 + (y - a) * (x1 - x0) / (z - a); Y = lambda p: y0 - p * (y0 - y1) / top
    for p in grid: c.d.rectangle([x0, Y(p) - 2, x1, Y(p) + 1], fill=LINE); c.t(x0 - 30, Y(p), f'{p}%', 78, MUTE, 400, 'rm')
    pts = [(X(y), Y(p)) for y, p in P]; c.d.polygon([(pts[0][0], y0)] + pts + [(pts[-1][0], y0)], fill=SOFT); c.d.line(pts, fill=ACC, width=24, joint='curve')
    for x, y in pts: dot(c, x, y, 30, ACCT)
    for y, l, w in years: c.t(X(y), y0 + 35, l, 78, INK if w else MUTE, 700 if w else 400, 'ma')
    return X, Y
c = Card(3750); c.head('United States, 1976 to 2023', ['Obese teenage boys:', '1 in 22, then 1 in 4'], ['Share of boys aged 12 to 17 who are obese'])
X, Y = frame(c, 280, 2750, 3060, 1180, 1976, 2023.5, 31, (0, 10, 20, 30), ((1978, '1976-80', 1), (1991, '1988-94', 0), (2008.5, '2007-10', 0), (2021.6, '2021-23', 1)))
c.t(X(1979.6), Y(0.9), '4.5%', 230, INK, 700, 'ls'); c.t(X(2022.6) - 90, Y(26.8) + 20, '26.8%', 230, ACCT, 700, 'rs')
c.foot(3235, ['Each dot is one survey. The boys were weighed and measured.', SRC]); c.save('CARD.png')
c = Card(3750); c.head('United States, 1976 to 2030', ["Washington's goal was 5%.", 'Teenage boys reached 27%.'], ['Share of boys aged 12 to 17 who are obese,', 'and the federal goals for children'])
X, Y = frame(c, 280, 2700, 3060, 1250, 1976, 2031, 31, (0, 10, 20, 30), ((1978, '1976-80', 1), (1991, '1988-94', 0), (2010, '2010', 1), (2021.6, '2021-23', 1), (2030, '2030', 1)))
for y, p in ((2010, 5), (2030, 5)):
    x, z = X(y), Y(p); c.d.ellipse([x - 40, z - 40, x + 40, z + 40], fill=PAPER, outline=INK, width=14)
c.t(X(2010), Y(5) + 60, 'Goal for 2010: 5%', 78, INK, 700, 'ma'); [c.t(R + 15, Y(v) - 155 + 92 * n, l, 74, INK, 700, 'rs') for v, two in ((5, ('White House', 'goal: 5%')),) for n, l in enumerate(two)]
c.t(X(1979.6), Y(0.9), '4.5%', 190, INK, 700, 'ls'); c.t(X(2022.6) - 90, Y(26.8) + 20, '26.8%', 190, ACCT, 700, 'rs')
c.foot(3235, ['Goals set in 2000 (ages 12 to 19) and in 2010 (children).', SRC]); c.save('CARD_2.png')
