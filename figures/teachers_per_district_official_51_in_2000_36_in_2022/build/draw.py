#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, YEARS, ratio, growth, T, O
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, SOFT, GREY = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#f1dcd2', '#bdb7aa'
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
    m = {y: ratio(y) for y in YEARS}; c = Card(3750)
    c.head('U.S. public schools, fall 2000 to fall 2022', ['Teachers per district official:', '51 in 2000, 36 in 2022'], ['Teachers for each school district official or administrator,', 'both counted in full-time equivalents'])
    x0, x1, y0, y1 = 280, 2750, 2990, 1180; X = lambda y: x0 + (y - 2000) * (x1 - x0) / 22; Y = lambda p: y0 - p * (y0 - y1) / 60
    for p in (0, 20, 40, 60): c.d.rectangle([x0, Y(p) - 2, x1, Y(p) + 1], fill=LINE); c.t(x0 - 30, Y(p), str(p), 78, MUTE, 400, 'rm')
    pts = [(X(y), Y(p)) for y, p in m.items()]; c.d.polygon([(x0, y0)] + pts + [(x1, y0)], fill=SOFT)
    x = X(2020); c.d.rectangle([x - 3, Y(m[2020]), x + 3, y0], fill=INK2)
    for i, (l, z, w, k) in enumerate((('From 2020', 92, 700, INK), ('some states', 84, 600, INK2), ('are estimated', 84, 600, INK2))): c.t(x - 35, Y(12) + 100 * i, l, z, k, w, 'rs')
    c.d.line(pts, fill=ACC, width=24, joint='curve')
    for y in YEARS: c.d.ellipse([X(y) - 15, Y(m[y]) - 15, X(y) + 15, Y(m[y]) + 15], fill=ACC)
    for y in (2000, 2022): x, z = X(y), Y(m[y]); c.d.ellipse([x - 36, z - 36, x + 36, z + 36], fill=ACCT)
    c.t(X(2006), Y(60) - 30, f'{m[2006]:.0f} in 2006', 84, MUTE, 600, 'ms')
    for y in (2000, 2006, 2010, 2015, 2022): b = y in (2000, 2022); c.t(X(y), y0 + 35, str(y), 84, INK if b else MUTE, 700 if b else 400, 'ma')
    c.t(X(2000) + 60, Y(29), f'{m[2000]:.0f}', 250, INK, 700, 'ls'); c.t(X(2000) + 70, Y(29) + 110, 'in 2000', 92, INK2, 600, 'ls')
    c.t(X(2022) + 50, Y(49.5), f'{m[2022]:.0f}', 250, ACCT, 700, 'rs'); c.t(X(2022) + 40, Y(49.5) + 110, 'in 2022', 92, INK2, 600, 'rs')
    c.foot(3165, ['National totals. Principals, coordinators and aides are not among the officials.', 'In 1980 it was about 38, only roughly comparable. 2001 is from an older table.', 'Source: National Center for Education Statistics, Digest tables 213.10 and 92.']); c.save('CARD.png')
def card2():
    g = [('Pupils', *growth('pupils')), ('Teachers', *growth(T)), ('District officials and administrators', *growth(O))]; c = Card(3750)
    y = c.head('U.S. public schools, fall 2000 to fall 2022', ['Teachers up 10%.', 'District officials up 53%.'], ['Growth from 2000 to 2022. Staff in full-time equivalents.']) + 110
    for i, (l, a, b, p) in enumerate(g):
        e = i == 2; c.t(L, y, l, 104, INK, 700); n = (lambda v: f'{v / 1e6:.1f} million') if i < 2 else (lambda v: f'{v:,.0f}')
        y += 150; x = L + p / 60 * (R - L - 200); c.d.rectangle([L, y, x, y + 260], fill=ACCT if e else GREY); z = 250
        c.t(x + 45 if not e else x - 45, y + 130, f'+{p:.0f}%', z if e else 190, PAPER if e else INK, 700, 'lm' if not e else 'rm')
        c.t(L, y + 295, f'{n(a)} to {n(b)}', 84, INK2); y += 530
    c.foot(y + 10, ['National totals. Principals, coordinators and aides are not among the officials.', 'Some states are estimated in 2022.', 'Source: National Center for Education Statistics, Digest tables 213.10 and 203.20.']); c.save('CARD_2.png')
card1(); card2()
