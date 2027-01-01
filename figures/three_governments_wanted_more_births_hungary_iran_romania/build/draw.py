#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, HU, RO
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, SOFT, GREY = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#f1dcd2', '#c9c3b5'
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
    c = Card(3750); c.head('Hungary, 2010 to 2025', ['Hungary paid for families.', "The rise didn't last."], ['Children per woman, at the rates of each year'])
    x0, x1, y0, y1 = 300, 2650, 2760, 1100; X = lambda y: x0 + (y - 2010) * (x1 - x0) / 15; Y = lambda p: y0 - (p - 1) * (y0 - y1) / 1.2
    for p in (1.0, 1.2, 1.4, 1.6, 1.8, 2.0): c.d.rectangle([x0, Y(p) - 2, R, Y(p) + 1], fill=LINE); c.t(x0 - 35, Y(p), f'{p:.1f}', 78, MUTE, 400, 'rm')
    for x in range(x0, R, 60): c.d.rectangle([x, Y(2.1) - 4, min(x + 34, R), Y(2.1) + 4], fill=INK2)
    c.t(x0, Y(2.1) - 28, "The goal Hungary set for 2030: 2.1", 88, INK2, 600, 'ls')
    pts = [(X(y), Y(HU[y][1])) for y in range(2010, 2026)]; c.d.line(pts, fill=ACC, width=26, joint='curve')
    for x, z in pts: c.d.ellipse([x - 17, z - 17, x + 17, z + 17], fill=ACC)
    for y in (2010, 2021, 2025): x, z = X(y), Y(HU[y][1]); c.d.ellipse([x - 38, z - 38, x + 38, z + 38], fill=ACCT)
    c.t(X(2010) + 25, Y(HU[2010][1]) + 115, f'{HU[2010][1]:.2f}', 220, INK, 700, 'lt'); c.t(X(2021), Y(HU[2021][1]) - 85, f'{HU[2021][1]:.2f}', 220, INK, 700, 'ms'); b = c.d.textbbox((R, Y(HU[2025][1]) + 75), '1.31', font=font('i', 220, 700), anchor='rt'); c.d.rectangle([b[0] - 25, b[1] - 10, b[2] + 2, b[3] + 10], fill=PAPER); c.t(R, Y(HU[2025][1]) + 75, f'{HU[2025][1]:.2f}', 220, ACCT, 700, 'rt')
    for y in (2010, 2015, 2021, 2025): b = y != 2015; c.t(X(y), y0 + 35, str(y), 84, INK if b else MUTE, 700 if b else 400, 'ma')
    c.foot(2940, ['The scale starts at 1.0. January to November 2026, preliminary: 1.28.', 'Source: Hungarian Central Statistical Office. Goal: Berde and Drabancz, 2022.']); c.save('CARD.png')
def card2():
    c = Card(3750); c.head('Romania, 1960 to 1991', ['Romania forced births up.', 'They came back down.'], ['Live births a year. Red bars: most abortions were banned.'])
    x0, x1, y0, y1 = 135, 2865, 2760, 1000; n = 32; s = (x1 - x0) / n; Y = lambda b: y0 - b * (y0 - y1) / 550000; X = lambda y: x0 + s * (y - 1960 + .5)
    for y in range(1960, 1992): c.d.rectangle([X(y) - s * .39, Y(RO[y]), X(y) + s * .39, y0], fill=ACCT if 1967 <= y <= 1989 else GREY)
    c.d.rectangle([x0, y0, x1, y0 + 4], fill=MUTE)
    c.t(X(1966) + s * .39, Y(RO[1961]) - 130, f'{RO[1966]:,}', 112, INK, 700, 'rs'); c.t(X(1966) + s * .39, Y(RO[1961]) - 35, 'in 1966', 84, INK2, 600, 'rs'); c.d.rectangle([X(1966) - 3, Y(RO[1961]) - 15, X(1966) + 3, Y(RO[1966]) - 15], fill=INK2)
    c.t(X(1970) - 25, Y(RO[1967]) + 10, f'{RO[1967]:,}', 170, ACCT, 700, 'lt'); c.t(X(1970) - 18, Y(RO[1967]) + 175, 'in 1967', 92, INK2, 600, 'lt')
    c.t(X(1983) - 45, Y(RO[1983]) - 335, f'{RO[1983]:,}', 112, INK, 700, 'ms'); c.t(X(1983) - 45, Y(RO[1983]) - 235, 'in 1983', 84, INK2, 600, 'ms'); c.d.rectangle([X(1983) - 3, Y(RO[1983]) - 210, X(1983) + 3, Y(RO[1983]) - 15], fill=INK2)
    c.t(R, Y(RO[1989]) - 170, f'{RO[1991]:,}', 112, INK, 700, 'rs'); c.t(R, Y(RO[1989]) - 70, 'in 1991', 84, INK2, 600, 'rs'); c.d.rectangle([X(1991) - 3, Y(RO[1989]) - 45, X(1991) + 3, Y(RO[1991]) - 15], fill=INK2)
    for y in (1960, 1967, 1975, 1983, 1991): c.t(X(y) if y not in (1960, 1991) else (L if y == 1960 else R), y0 + 35, str(y), 84, INK2, 600, 'la' if y == 1960 else 'ra' if y == 1991 else 'ma')
    c.foot(2940, ['The ban came in late 1966 and ended in December 1989.', 'Sources: Eurostat; Köksal and others, 2026.']); c.save('CARD_2.png')
card1(); card2()
