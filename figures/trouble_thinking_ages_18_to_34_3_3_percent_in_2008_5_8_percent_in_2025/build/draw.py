#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, YEARS, AGES, YOUNG, OLD, share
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
    def save(s, n): assert s.h <= 1.25 * W, s.h; s.i.save(f'{ROOT}/{n}', optimize=True)
def card1():
    a, z = YEARS[0], YEARS[-1]; c = Card(3750)
    c.head('United States, 2008 to 2025', ['Adults under 35 now report more', 'trouble thinking than ages 65–74'], ['Share with serious difficulty concentrating, remembering or making', 'decisions because of a physical, mental or emotional condition'])
    x0, x1, y0, y1 = 280, 2210, 3010, 1160; X = lambda y: x0 + (y - a) * (x1 - x0) / (z - a); Y = lambda p: y0 - p * (y0 - y1) / 7
    for p in range(0, 7, 2): c.d.rectangle([x0, Y(p) - 2, x1, Y(p) + 1], fill=LINE); c.t(x0 - 30, Y(p), f'{p}%', 78, MUTE, 400, 'rm')
    for g, col, mark in ((OLD, MUTE, INK), (YOUNG, ACC, ACCT)):
        for part in ([y for y in YEARS if y < 2020], [y for y in YEARS if y > 2020]): c.d.line([(X(y), Y(share(y, g))) for y in part], fill=col, width=24, joint='curve')
        for y in YEARS: e = y in (a, z); r = 36 if e else 17; x, q = X(y), Y(share(y, g)); c.d.ellipse([x - r, q - r, x + r, q + r], fill=mark if e else col)
    for y in (a, 2015, z): b = y in (a, z); c.t(X(y), y0 + 35, str(y), 84, INK if b else MUTE, 700 if b else 400, 'ma')
    c.d.rectangle([X(a) + 5, Y(6) - 40, X(a) + 1120, Y(6) + 40], fill=PAPER)
    c.t(X(a) + 10, Y(share(a, OLD)) - 75, f'{share(a, OLD):.1f}%', 190, INK, 700, 'ls'); c.t(X(a) + 530, Y(share(a, OLD)) - 75, 'ages 65 to 74', 92, INK2, 600, 'ls')
    c.t(X(a) + 10, Y(share(a, YOUNG)) + 75, f'{share(a, YOUNG):.1f}%', 190, ACCT, 700, 'lt'); c.t(X(a) + 530, Y(share(a, YOUNG)) + 75 + 138, 'ages 18 to 34', 92, ACCT, 600, 'ls')
    c.t(X(z) + 70, Y(share(z, YOUNG)) - 20, f'{share(z, YOUNG):.1f}%', 230, ACCT, 700, 'ls'); c.t(X(z) + 78, Y(share(z, YOUNG)) - 225, 'ages 18 to 34', 84, ACCT, 600, 'ls')
    c.t(X(z) + 70, Y(share(z, OLD)) + 15, f'{share(z, OLD):.1f}%', 230, INK, 700, 'lt'); c.t(X(z) + 78, Y(share(z, OLD)) + 285, 'ages 65 to 74', 84, INK2, 600, 'ls')
    c.foot(3180, ['Answers from households, not diagnoses. At 75 and over it is higher: 11.3% in 2025.', 'Survey of civilians outside institutions. No standard figures for 2020.', 'Source: Census Bureau, American Community Survey, table B18104.']); c.save('CARD.png')
def card2():
    c = Card(3750); c.head('United States, 2008 and 2025', ['Young adults: least trouble thinking', 'in 2008, second most in 2025'], ['Share with serious difficulty concentrating, remembering or making', 'decisions because of a physical, mental or emotional condition'])
    base, tall = 2850, 1480; g = (R - L) / 5; b = 232
    for i, k in enumerate(AGES):
        mid = L + g * (i + .5); me = k == YOUNG
        if me: c.d.rectangle([mid - g / 2 + 8, base - 900, mid + g / 2 - 8, base + 310], fill=SOFT)
        for y, x, col, ink in ((2008, mid - b - 8, '#dfa48c' if me else '#d6d1c5', INK2), (2025, mid + 8, ACCT if me else MUTE, ACCT if me else INK)):
            p = share(y, k); h = p / 15 * tall; c.d.rectangle([x, base - h, x + b, base], fill=col); c.t(x + b / 2, base - h - 24, f'{p:.1f}%', 92, ink, 700, 'ms'); c.t(x + b / 2, base + 28, str(y), 72, INK if y == 2025 else INK2, 700 if y == 2025 else 400, 'ma')
        c.t(mid, base + 140, 'Ages', 78, INK2, 400, 'ma'); c.t(mid, base + 218, {'75 and over': '75 and up'}.get(k, k), 84, ACCT if me else INK, 700, 'ma')
    c.d.rectangle([L, base, R, base + 4], fill=GREY)
    c.foot(3230, ['All five age groups of the table. Answers from households, not diagnoses.', 'Survey of civilians outside institutions.', 'Source: Census Bureau, American Community Survey, table B18104.']); c.save('CARD_2.png')
card1(); card2()
