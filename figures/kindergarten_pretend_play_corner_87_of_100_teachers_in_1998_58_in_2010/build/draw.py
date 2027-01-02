#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, K, full_1970, full_2024, share
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, FILL = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#e9b9a5'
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
    c = Card(3750); c.head('American public kindergartens', ['Kindergarten got less pretend play', 'and more pressure to read'], ['Of every 100 teachers, how many said yes'])
    base, tall = 2790, 1560; g = (R - L) / 4; b = 292
    for i, (k, l) in enumerate((('play', ('Had a pretend', 'play corner')), ('sand', ('Had a sand or', 'water table')), ('dinosaurs', ('Taught about', 'dinosaurs')), ('reading', ('Said most kids', 'should learn', 'to read')))):
        mid = L + g * (i + .5); up = k == 'reading'
        for y, x, v, col, ink in ((1998, mid - b - 8, K[k][0], '#c9c4b8' if up else FILL, INK2), (2010, mid + 8, K[k][1], INK if up else ACCT, INK if up else ACCT)):
            h = v / 100 * tall * 1.12; c.d.rectangle([x, base - h, x + b, base], fill=col); c.t(x + b / 2, base - h - 28, str(v), 190, ink, 700, 'ms'); c.t(x + b / 2, base + 28, str(y), 88, INK if y == 2010 else MUTE, 700 if y == 2010 else 400, 'ma')
        for j, t in enumerate(l): c.t(mid, base + 165 + 102 * j, t, 90, INK, 600, 'ma')
    c.d.rectangle([L, base, R, base + 4], fill='#bdb7aa')
    c.foot(3335, ['Teachers were asked in the school years 1998-99 and 2010-11. The dinosaur', 'question had other answers to pick from in 2010. No cause is shown.', 'Source: Bassok, Latham and Rorem, AERA Open, 2016 (federal survey).']); c.save('CARD.png')
def child(d, x, y, h, col):
    r, w = 30, 40; d.ellipse([x - r, y, x + r, y + 2 * r], fill=col); d.rounded_rectangle([x - w, y + 68, x + w, y + h], radius=30, fill=col, corners=(True, True, False, False))
def card2():
    c = Card(3750); y = c.head('American kindergartens, 1970 and 2024', ['The full day went from 13 in 100', 'kindergartners to 85'], ['Children who stay for the full day, of every 100 in kindergarten']) + 60
    for yr, n in ((1970, round(share(*full_1970()))), (2024, round(share(full_2024()[0], full_2024()[2])))):
        q = c.t(L, y + 190, str(n), 230, ACCT, 700, 'ls'); c.t(q[2] + 45, y + 190, f'of 100 in {yr}', 104, INK2, 600, 'ls'); y += 260; p = (R - L) / 25
        for i in range(100): child(c.d, round(L + p * (i % 25 + .5)), y + i // 25 * 196, 160, ACCT if i < n else '#d8d2c4')
        y += 4 * 196 + 70
    c.foot(int(y), ['Public and private kindergartens, October of each year. Survey of households.', 'Source: U.S. Census Bureau, reports for October 1970 and October 2024.']); c.save('CARD_2.png')
card1(); card2()
