#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, YEARS, D, share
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
    c = Card(3750); c.head('United States, 1940 to 2025', ['30% of working men were in', 'manufacturing. In 2025: 13%.'], ['Share of men with a job who work in manufacturing'])
    x0, x1, y0, y1 = 280, 2760, 3070, 1000; X = lambda y: x0 + (y - 1940) * (x1 - x0) / 85; Y = lambda p: y0 - p * (y0 - y1) / 32
    for p in (0, 10, 20, 30): c.d.rectangle([x0, Y(p) - 2, x1, Y(p) + 1], fill=LINE); c.t(x0 - 30, Y(p), f'{p}%', 78, MUTE, 400, 'rm')
    pts = [(X(y), Y(share(y))) for y in YEARS]; c.d.polygon([(x0, y0)] + pts + [(x1, y0)], fill=SOFT); c.d.line(pts, fill=ACC, width=18, joint='curve')
    for x, z in pts: c.d.ellipse([x - 15, z - 15, x + 15, z + 15], fill=ACC)
    for y in (1970, 2025): x, z = X(y), Y(share(y)); c.d.ellipse([x - 25, z - 25, x + 25, z + 25], fill=ACCT)
    for y in (1940, 1970, 2000, 2025): b = y in (1970, 2025); c.t(X(y), y0 + 35, str(y), 84, INK if b else MUTE, 700 if b else 400, 'ma')
    c.t(X(1970), Y(11.5), f'{share(1970):.0f}%', 290, INK, 700, 'ms'); c.t(X(1970), Y(11.5) + 115, 'of working men in 1970', 92, INK2, 600, 'ms')
    c.t(X(2025) - 30, Y(4.5), f'{share(2025):.0f}%', 290, ACCT, 700, 'rs'); c.t(X(2025) - 30, Y(4.5) + 115, 'in 2025', 92, INK2, 600, 'rs')
    c.t(X(1940) + 45, Y(share(1940)) + 190, f'{share(1940):.0f}% in 1940', 92, INK2, 600, 'ls')
    c.foot(3245, ['Each dot is a census or a yearly survey. Until 1960 from age 14, then from 16.', 'Source: U.S. Census Bureau, censuses and American Community Survey.']); c.save('CARD.png')
def card2():
    c = Card(3750); c.head('United States, 1970 and 2025', ['39 million more working men.', '3 million fewer in manufacturing.'], ['Men with a job, and the part of them in manufacturing'])
    y0, y1 = 3010, 1000; Y = lambda n: y0 - n * (y0 - y1) / 90e6
    for y, x in ((1970, 840), (2025, 2160)):
        a, m = D[y]['men_at_work'], D[y]['men_in_manufacturing']; c.d.rectangle([x - 430, Y(a), x + 430, y0], fill='#ded8ca'); c.d.rectangle([x - 430, Y(m), x + 430, y0], fill=ACCT)
        c.t(x, Y(a) + 60, f'{a / 1e6:.1f} million', 120, INK, 700, 'ma'); c.t(x, Y(a) + 200, 'men with a job', 88, INK2, 500, 'ma')
        c.t(x, Y(m) - 130, f'{m / 1e6:.1f} million', 130, ACCT, 700, 'ms'); c.t(x, Y(m) - 35, 'in manufacturing', 88, ACCT, 600, 'ms'); c.t(x, y0 + 35, str(y), 110, INK, 700, 'ma')
    c.d.rectangle([L, y0, R, y0 + 3], fill=MUTE); c.foot(3205, ['Men aged 16 and older.', 'Source: U.S. Census Bureau, census of 1970 and American Community Survey of 2025.']); c.save('CARD_2.png')
card1(); card2()
