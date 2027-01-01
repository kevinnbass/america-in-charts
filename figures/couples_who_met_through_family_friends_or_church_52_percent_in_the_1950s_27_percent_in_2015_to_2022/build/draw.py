#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, PER, THREE, share, people
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACCT, PALE = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#9a3e20', '#dc9a80'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s, h): s.i = Image.new('RGB', (W, h), PAPER); s.d = ImageDraw.Draw(s.i); s.h = h
    def t(s, x, y, txt, size, col=INK, wt=400, a='la', k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col, anchor=a); b = s.d.textbbox((x, y), txt, font=f, anchor=a); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= s.h, ('runs out', txt, b)
def card(name, title, sub, way, top, step):
    c = Card(3750); c.t(L, 95, 'UNITED STATES, BY THE YEARS THEY MET', 72, MUTE, 600); c.d.rectangle([L, 205, R, 208], fill=LINE); y = 255; z = 236
    while max(c.d.textlength(l, font=font('n', z, 650)) for l in title) > R - L: z -= 2
    for l in title: c.t(L, y, l, z, INK, 650, k='n'); y += int(z * 1.05)
    y += 30
    for l in sub: c.t(L, y, l, 84, INK2); y += 108
    P = PER[1:]; v = [share(way, p) for p in P]; x0, x1, y0, y1 = 280, 2865, 2930, 1230; w = (x1 - x0) / len(P); X = lambda i: x0 + w * (i + .5); Y = lambda p: y0 - p * (y0 - y1) / top
    for p in range(0, top + 1, step): c.d.rectangle([x0, Y(p) - 2, x1, Y(p) + 1], fill=LINE); c.t(x0 - 30, Y(p), f'{p}%', 78, MUTE, 400, 'rm')
    for i, p in enumerate(v):
        b = i in (0, len(P) - 1); z = 150 if b else 105; n = f'{p:.0f}%'; tw = c.d.textlength(n, font=font('i', z, 700)) / 2 + 12
        c.d.rectangle([X(i) - tw, Y(p) - 40 - z * .78, X(i) + tw, Y(p) - 4], fill=PAPER); c.d.rectangle([X(i) - 125, Y(p), X(i) + 125, y0], fill=ACCT if b else PALE); c.t(X(i), Y(p) - 28, n, z, (ACCT if i else INK) if b else INK2, 700 if b else 600, 'ms')
        for j, l in enumerate(P[i].replace(' to ', ' to|').split('|')): c.t(X(i), y0 + 35 + 92 * j, l, 82, INK if b else MUTE, 700 if b else 400, 'ma')
    y = y0 + 290; c.d.rectangle([L, y, R, y + 3], fill=LINE); y += 40
    for l in [f'At least {min(people(p) for p in P)} people a bar, asked in 2009, 2017, 2020 and 2022.', 'Source: Stanford University, How Couples Meet and Stay Together. Our count.']: c.t(L, y, l, 70, MUTE); y += 90
    i = c.i.crop((0, 0, W, y + 40)); assert i.height <= 1.25 * W, i.height; i.save(f'{ROOT}/{name}', optimize=True)
card('CARD.png', ['Family, friends or church:', 'from 52% of couples to 27%'], ['Share of couples who met through at least one of the three'], THREE, 60, 20)
card('CARD_2.png', ['Met through family:', 'from 23% of couples to 5%'], ['Share of couples who met through the family of either one'], 'family', 30, 10)
