#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, ORDER, NAMES, ALL, parts, pct, per_girl
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, SOFT, PALE, GREY = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#f1dcd2', '#e9b9a5', '#bdb7aa'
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
    def save(s, name): assert s.h <= 1.25 * W, s.h; s.i.save(f'{ROOT}/{name}', optimize=True)
def card1():
    c = Card(3750); c.head("America's public schools, 2022-23", ['Special education: nearly one', 'boy in five, one girl in ten'], ['Share of all boys and of all girls in kindergarten to 12th grade', 'who get special education, and what for'])
    base, unit = 3130, 1850 / 18.3; b = 600; xs = (L, L + 760); cols = ['#9a3e20', '#b75331', '#d07f60', '#e3a88f', '#d9d2c3']; inks = ['#ffffff', '#ffffff', INK, INK, INK]
    names = [('Learning disability', 'such as dyslexia'), ('Speech or language', ''), ('Attention and', 'other health problems'), ('Autism', ''), ('All other kinds', '')]
    P = parts(); mids = []
    for i, x in enumerate(xs):
        y = base
        for j, p in enumerate(P[i]):
            h = p * unit; c.d.rectangle([x, y - h, x + b, y - 5], fill=cols[j]); c.t(x + b / 2, y - h / 2 - 2, f'{p:.1f}%', 100 if h > 110 else 64, inks[j], 600, 'mm')
            if i == 0: mids.append(y - h / 2)
            y -= h
        c.t(x + b / 2, y - 35, f'{pct(ALL)[i]}%', 200, ACCT if i == 0 else INK, 700, 'ms'); c.t(x + b / 2, base + 30, ('Boys', 'Girls')[i], 120, INK, 700, 'ma')
    kx = 1740
    c.t(kx, 1215, 'What for', 84, MUTE, 600, 'ls')
    for m, (a, z), col in zip(mids, names, cols):
        c.d.rectangle([kx - 75, m - 30, kx - 20, m + 30], fill=col); c.t(kx + 10, m - (50 if z else 0), a, 92, INK, 600, 'lm')
        if z: c.t(kx + 10, m + 50, z, 84, INK2, 400, 'lm')
    c.d.rectangle([L, base, L + 760 + b, base + 4], fill=GREY)
    c.foot(3310, ['Special education is help under federal law. The table gives no reason for the gap.', 'Source: National Center for Education Statistics, table 204.50, Digest 2023.']); c.save('CARD.png')
def card2():
    c = Card(3750); y = c.head("America's public schools, 2022-23", ['Autism: 4 boys per girl.', 'Hearing loss: almost even.'], ['Boys in special education for every one girl, by what they get it for'])
    x0, x1 = 1330, 2620; X = lambda v: x0 + v * (x1 - x0) / per_girl(ORDER[0]); top = y + 150; step = 168
    for k, name in enumerate(ORDER):
        v = per_girl(name); yy = top + k * step; hot = name in ('Autism', 'Hearing impairment')
        c.d.rectangle([x0, yy, X(v), yy + 112], fill=ACCT if hot else PALE); c.t(x0 - 35, yy + 56, NAMES[name], 88, INK if hot else INK2, 700 if hot else 400, 'rm'); c.t(X(v) + 28, yy + 56, f'{v:.1f}', 104 if hot else 88, ACCT if hot else INK2, 700 if hot else 600, 'lm')
    end = top + len(ORDER) * step - 30
    for a in range(top - 25, end, 36): c.d.rectangle([X(1) - 3, a, X(1) + 3, a + 20], fill=INK)
    c.t(X(1), top - 45, 'even', 80, INK, 600, 'ms')
    c.foot(end + 50, ['Each bar starts at zero. All 13 kinds of the table. It gives no reason for the gaps.', 'Source: National Center for Education Statistics, table 204.50, Digest 2023.']); c.save('CARD_2.png')
card1(); card2()
