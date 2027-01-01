#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, series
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
        for l in sub: s.t(L, y, l, 90, INK2); y += 115
        return y
    def foot(s, y, src):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 40
        for l in src: s.t(L, y, l, 70, MUTE); y += 90
        s.i = s.i.crop((0, 0, W, y + 40)); s.h = y + 40
    def save(s, n): assert s.h <= 1.25 * W, s.h; s.i.save(f'{ROOT}/{n}', optimize=True)
def card1():
    s = {y: p for y, (_, p, _) in series().items()}; c = Card(3750); c.head('United States, 1970 to 2025', ['1 in 5 boys was a Scout.', "Now it's 1 in 26."], ['Cub Scouts and Boy Scouts, as a share of all boys', 'aged 8 to 17'])
    x0, x1, y0, y1 = 280, 2770, 3040, 1290; X = lambda y: x0 + (y - 1970) * (x1 - x0) / 55; Y = lambda p: y0 - p * (y0 - y1) / 25
    for p in (0, 5, 10, 15, 20): c.d.rectangle([x0, Y(p) - 2, x1, Y(p) + 1], fill=LINE); c.t(x0 - 30, Y(p), f'{p}%', 78, MUTE, 400, 'rm')
    pts = [(X(y), Y(p)) for y, p in s.items()]; c.d.polygon([(x0, y0)] + pts + [(x1, y0)], fill=SOFT); c.d.line(pts, fill=ACC, width=20, joint='curve')
    for y, p in s.items(): r = 40 if y in (1972, 2025) else 20; c.d.ellipse([X(y) - r, Y(p) - r, X(y) + r, Y(p) + r], fill=ACCT if r == 40 else ACC)
    for y in (1972, 1990, 2010, 2025): b = y in (1972, 2025); c.t(X(y), y0 + 35, str(y), 84, INK if b else MUTE, 700 if b else 400, 'ma')
    c.t(X(1972) + 90, Y(s[1972]) - 75, f'{s[1972]:.0f}%', 250, INK, 700, 'ls'); c.t(X(1972) + 640, Y(s[1972]) - 75, 'in 1972', 92, INK2, 600, 'ls')
    c.t(X(2025) + 40, Y(11.9), f'{s[2025]:.0f}%', 250, ACCT, 700, 'rs'); c.t(X(2025) + 40, Y(10.55), 'in 2025', 92, INK2, 600, 'rs')
    c.foot(3210, ['Dots: the 21 years counted here. 2025 counts girl members as boys.', 'Source: Boy Scouts of America, yearly reports; National Cancer Institute, population.']); c.save('CARD.png')
def card2():
    s = {y: n / 1e6 for y, (n, _, _) in series().items()}; c = Card(3750); c.head('United States, 1970 to 2025', ['Half the boys were gone', 'before the bankruptcy'], ['Boys in Cub Scouts and Boy Scouts, in millions'])
    x0, x1, y0, y1 = 300, 2850, 3040, 1180; g = (x1 - x0) / 56; X = lambda y: x0 + (y - 1970 + .5) * g; Y = lambda v: y0 - v * (y0 - y1) / 5
    for v in range(5): c.d.rectangle([x0, Y(v) - 2, x1, Y(v) + 1], fill=LINE); c.t(x0 - 40, Y(v), str(v), 78, MUTE, 400, 'rm')
    for y, v in s.items(): c.d.rectangle([X(y) - g / 2 + 4, Y(v), X(y) + g / 2 - 4, y0], fill=ACCT if y in (1972, 2017, 2025) else '#dc9a80')
    for y in (1972, 1990, 2017, 2025): b = y != 1990; c.t(min(X(y), x1 - 50), y0 + 35, str(y), 84, INK if b else MUTE, 700 if b else 400, 'ma')
    c.t(X(1972) + 60, Y(s[1972]) - 30, f'{s[1972]:.1f} million', 170, INK, 700, 'ls')
    c.t(X(2017), Y(s[2017]) - 40, f'{s[2017]:.1f}', 130, ACCT, 700, 'ms')
    x = X(2020) - g / 2; c.d.rectangle([x - 3, Y(3.62), x + 3, y0], fill=INK2); c.t(x + 20, Y(3.75), 'Bankruptcy, February 2020', 84, INK, 600, 'ms') if x + 620 < W - 40 else c.t(x1, Y(3.75), 'Bankruptcy, February 2020', 84, INK, 600, 'rs')
    c.t(x1 + 20, Y(s[2022]) - 60, f'{s[2025]:.1f}', 130, ACCT, 700, 'rs')
    c.foot(3210, ['Bars: the 21 years counted here. 2025 counts girl members as boys.', 'Source: Boy Scouts of America and Scouting America, yearly reports.']); c.save('CARD_2.png')
card1(); card2()
