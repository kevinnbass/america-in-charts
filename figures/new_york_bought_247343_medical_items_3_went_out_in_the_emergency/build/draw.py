#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, BOUGHT, OLD, OUT_BEFORE, OUT_OLD, OUT_NEW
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
def dots(c, n, y, cols, pitch, col):
    """n squares, one for each item, in rows; gives back the line under them"""
    for k in range(n): x, z = L + k % cols * pitch, y + k // cols * pitch; c.d.rectangle([x, z, x + pitch - 2, z + pitch - 2], fill=col)
    return y + -(-n // cols) * pitch
def card():
    c = Card(3750); y = c.head('New York State, medical equipment for COVID-19', ['New York bought 247,343 medical items.', '3 went out during the emergency.'], ['Ventilators, X-ray machines, oxygen tanks, oxygen meters and more.', 'Every dot is one item. Masks and gloves are not in the count.'])
    y += 75; w = c.t(L, y + 190, f'{BOUGHT:,}', 250, ACCT, 700, 'ls')[2]; c.t(w + 60, y + 190, 'bought for $452.8 million', 104, INK2, 600, 'ls')
    y = dots(c, BOUGHT, y + 260, 682, 4, ACCT) + 95
    w = c.t(L, y + 225, str(OUT_NEW), 300, INK, 700, 'ls')[2]; c.t(w + 60, y + 225, 'sent out during the emergency', 104, INK2, 600, 'ls')
    x = R - 470; m = y + 125; c.d.ellipse([x - 90, m - 90, x + 90, m + 90], outline=INK, width=9)
    for k in range(OUT_NEW): c.d.rectangle([x - 5 + 4 * k, m - 1, x - 3 + 4 * k, m + 1], fill=ACCT)
    c.t(x + 125, m - 42, 'the 3 dots,', 70, MUTE, 400, 'lm'); c.t(x + 125, m + 42, 'same size', 70, MUTE, 400, 'lm')
    c.foot(y + 320, [f'By the Health Department\'s own records. {OUT_OLD} more went out from older stock,', 'and 4 items were lent to two medical facilities in 2023 and 2024.', 'Source: New York State Comptroller, audit 2023-S-14, April 2025, pages 2 and 16.']); c.save('CARD.png')
def card_2():
    c = Card(3750); y = c.head('New York State, medical equipment for COVID-19', ['321 of the 324 items New York', 'sent out were old stock'], ['Medical equipment sent out during the public health emergency']) + 130
    for name, own, n, e in (('Stock from before COVID', f'{OLD:,} items owned', OUT_OLD, 0), ('Bought for COVID', f'{BOUGHT:,} items for $452.8 million', OUT_NEW, 1)):
        c.t(L, y, name, 118, INK, 700); c.t(L, y + 155, own, 92, INK2); y += 310
        x = L + n / OUT_OLD * (R - L - 560); c.d.rectangle([L, y, x, y + 420], fill=ACCT if e else GREY)
        c.t(x + 55, y + 210, str(n), 300, ACCT if e else INK, 700, 'lm'); y += 420 + 200
    c.foot(y + 10, [f'{OUT_BEFORE:,} of the older items were already out before COVID.', 'Sent out means lent: the state keeps the equipment and can call it back.', 'Source: New York State Comptroller, audit 2023-S-14, April 2025, pages 2 and 16.']); c.save('CARD_2.png')
card(); card_2()
