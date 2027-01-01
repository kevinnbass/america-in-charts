#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, YEARS, GAP, M, W as WO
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
    c = Card(3750); c.head('United States, 1900 to 2025', ['Men lived 2 years less than', "women in 1900. Now it's 5."], ['How many years less men live, life expectancy at birth'])
    x0, x1, y0, y1 = 235, 2865, 3040, 1000; n = len(YEARS); p = (x1 - x0) / n; X = lambda y: x0 + (y - 1900 + .5) * p; Y = lambda v: y0 - v * (y0 - y1) / 10
    for v in (0, 2, 4, 6, 8): c.d.rectangle([x0, Y(v) - 2, x1, Y(v) + 1], fill=LINE); c.t(x0 - 35, Y(v), str(v), 78, MUTE, 400, 'rm')
    for y in YEARS: c.d.rectangle([round(X(y) - p / 2) + 2, Y(GAP[y]), round(X(y) + p / 2) - 3, y0], fill=INK if y == 1900 else ACCT if y == 2025 else '#dc9a80')
    c.t(x0, Y(8.8), f'{GAP[1900]:.0f} years', 250, INK, 700, 'ls'); c.t(x0 + 8, Y(8.8) + 128, 'less in 1900', 92, INK2, 600, 'ls')
    c.t(x1, Y(8.8), f'{GAP[2025]:.0f} years', 250, ACCT, 700, 'rs'); c.t(x1 - 8, Y(8.8) + 128, 'less in 2025', 92, INK2, 600, 'rs')
    c.t(X(1980), Y(8.12), f'{GAP[1979]:.1f} in 1979', 84, INK2, 600, 'rs')
    for y in (1900, 1920, 1940, 1960, 1980, 2000, 2025): b = y in (1900, 2025); c.t(x0 if y == 1900 else x1 if y == 2025 else X(y), y0 + 35, str(y), 84, INK if b else MUTE, 700 if b else 400, 'la' if y == 1900 else 'ra' if y == 2025 else 'ma')
    c.foot(3215, ['Every year. Before 1933 only the states that registered deaths.', 'Source: National Center for Health Statistics.']); c.save('CARD.png')
def card2():
    c = Card(3750); c.head('United States, 1979 to 2025', ['Men were catching up', 'until 2010. Then it stopped.'], ['Life expectancy at birth, in years'])
    Z = [y for y in YEARS if y >= 1979]; x0, x1, y0, y1 = 330, 2640, 3040, 1080; X = lambda y: x0 + (y - 1979) * (x1 - x0) / 46; Y = lambda v: y0 - (v - 68) * (y0 - y1) / 16
    for v in (70, 75, 80): c.d.rectangle([x0 - 60, Y(v) - 2, x1 + 60, Y(v) + 1], fill=LINE); c.t(x0 - 90, Y(v), str(v), 78, MUTE, 400, 'rm')
    m, f = [(X(y), Y(M[y])) for y in Z], [(X(y), Y(WO[y])) for y in Z]; c.d.polygon(m + f[::-1], fill=SOFT)
    for v in (75, 80): c.d.rectangle([x0 - 60, Y(v) - 2, x1 + 60, Y(v) + 1], fill=LINE)
    for y in (1979, 2010, 2021, 2025): c.d.line([X(y), Y(M[y]), X(y), Y(WO[y])], fill=ACCT, width=10)
    c.d.line(f, fill='#a39e92', width=18, joint='curve'); c.d.line(m, fill=ACC, width=24, joint='curve')
    for y in (1979, 2010, 2021, 2025):
        for q, k in ((M, ACCT), (WO, MUTE)): c.d.ellipse([X(y) - 26, Y(q[y]) - 26, X(y) + 26, Y(q[y]) + 26], fill=k)
    for y, dx, a in ((1979, 35, 'lm'), (2010, -35, 'rm'), (2021, -30, 'rm'), (2025, 45, 'lm')):
        z = 130 if y != 2021 else 104; c.t(X(y) + dx, Y(78.1 if y == 2021 else (M[y] + WO[y]) / 2), f'{GAP[y]:.1f}', z, ACCT, 700, a)
    c.t(X(1979) + 35, Y((M[1979] + WO[1979]) / 2) + 110, 'years less', 78, ACCT, 600, 'lm')
    c.t(X(1992), Y(80.3), 'Women', 104, MUTE, 600, 'ms'); c.t(X(1992), Y(70.4), 'Men', 104, ACCT, 700, 'ms')
    for y in (1979, 1990, 2000, 2010, 2025): b = y in (1979, 2010, 2025); c.t(X(y), y0 + 35, str(y), 84, INK if b else MUTE, 700 if b else 400, 'ma')
    c.foot(3215, ['Numbers in red: how many years less men live. 5.8 is for 2021.', 'Source: National Center for Health Statistics.']); c.save('CARD_2.png')
card1(); card2()
