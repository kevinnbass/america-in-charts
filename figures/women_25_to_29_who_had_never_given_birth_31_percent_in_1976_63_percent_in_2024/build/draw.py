#!/usr/bin/env python3
"""Draws CARD.png (every survey, 1976 to 2024) and CARD_2.png (by age, 1976 and 2024). Needs Pillow."""
import os, sys
sys.dont_write_bytecode = True; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, h1
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s, h): s.i = Image.new('RGB', (W, h), PAPER); s.d = ImageDraw.Draw(s.i); s.h = h
    def t(s, x, y, txt, size, col=INK, wt=400, a='la', k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col, anchor=a); b = s.d.textbbox((x, y), txt, font=f, anchor=a); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= s.h, ('text runs out', txt, b); return b
    def head(s, kick, title, sub):
        s.t(L, 95, kick.upper(), 72, MUTE, 600); s.d.rectangle([L, 205, R, 208], fill=LINE); y = 250; z = 240
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in title) > R - L: z -= 2
        for l in title: s.t(L, y, l, z, INK, 650, k='n'); y += int(z * 1.05)
        s.t(L, y + 30, sub, 92, INK2); return y + 160
    def foot(s, y, lines):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 40
        for l in lines: s.t(L, y, l, 72, MUTE); y += 92
        s.i = s.i.crop((0, 0, W, y + 40)); assert s.i.size[1] <= 1.25 * W
    def save(s, n): s.i.save(os.path.join(ROOT, n), optimize=True); print(n, s.i.size)
p, _ = h1(); A = '25 to 29'; ys = sorted(p); v = [(y, p[y][A]) for y in ys]
def card1():
    c = Card(3750); top = c.head('American women, age 25 to 29', ['Women 25 to 29 with no baby', 'yet: 31% then, 63% now'], 'Women 25 to 29 who had never given birth, 1976 to 2024')
    X0, X1, Y0, Y1 = 330, 2250, 3060, top + 130; X = lambda y: X0 + (y - 1976) * (X1 - X0) / 48; Y = lambda q: Y0 - q * (Y0 - Y1) / 70
    for q in (0, 25, 50): c.d.rectangle([X0, Y(q) - 2, X1, Y(q) + 1], fill='#b9b3a4' if q == 50 else LINE); c.t(X0 - 62, Y(q), f'{q}%', 76, INK2 if q == 50 else MUTE, 600 if q == 50 else 400, a='rm')
    c.t(X0 + 20, Y(50) - 30, 'half of all women that age', 78, INK2, 600, 'ls')
    for y in (1976, 1990, 2000, 2012, 2024): e = y in (1976, 2024); c.t(X(y), Y0 + 40, str(y), 92 if e else 76, INK if e else MUTE, 700 if e else 400, 'ma')
    c.d.polygon([(X(y), Y(q)) for y, q in v] + [(X(2024), Y(0)), (X(1976), Y(0))], fill='#f4e6dc')
    for q in (0, 25, 50): c.d.rectangle([X0, Y(q) - 2, X1, Y(q) + 1], fill='#b9b3a4' if q == 50 else LINE)
    for (a, b), (e, f) in zip(v, v[1:]):
        if (a, e) == (2010, 2012): c.d.line([(X(a), Y(b)), (X(a + .7), Y(b + .35 * (f - b)))], fill=ACC, width=26); c.d.line([(X(a + 1.3), Y(b + .65 * (f - b))), (X(e), Y(f))], fill=ACC, width=26)
        else: c.d.line([(X(a), Y(b)), (X(e), Y(f))], fill=ACC, width=26)
    for y, q in v: z = 38 if y in (1976, 2024) else 20; c.d.ellipse([X(y) - z, Y(q) - z, X(y) + z, Y(q) + z], fill=ACC)
    c.t(X(1976) + 75, Y(v[0][1]) + 150, f'{v[0][1]:.0f}%', 250, ACCT, 700, 'lm')
    c.t(X1 + 75, Y(v[-1][1]), f'{v[-1][1]:.0f}%', 255, ACCT, 700, 'lm'); c.t(X1 + 82, Y(v[-1][1]) + 160, 'never gave', 84, ACCT, 600); c.t(X1 + 82, Y(v[-1][1]) + 258, 'birth so far', 84, ACCT, 600)
    c.foot(3245, ['Each dot is a Census survey. Gap in the line: data processing changed in 2012.', 'Source: U.S. Census Bureau, Current Population Survey, table H1.']); c.save('CARD.png')
def card2():
    c = Card(3750); top = c.head('American women, by age', ['From 25 to 44, more women', 'have no baby yet'], 'Women who had never given birth, 1976 and 2024')
    y = top + 120; X0 = 760; U = 24.5
    c.d.rectangle([X0, y, X0 + 70, y + 70], fill='#b9b3a4'); c.t(X0 + 95, y + 35, '1976', 92, INK2, 600, 'lm'); c.d.rectangle([X0 + 480, y, X0 + 550, y + 70], fill=ACC); c.t(X0 + 575, y + 35, '2024', 92, ACCT, 700, 'lm'); y += 190
    for n, a in enumerate(('25 to 29', '30 to 34', '35 to 39', '40 to 44')):
        u, w = p[1976][a], p[2024][a]; c.t(L, y + 190, a, 118, INK, 700, 'lm')
        for k, (q, col, tc, z, wt) in enumerate(((u, '#b9b3a4', INK2, 120, 600), (w, ACC, ACCT, 170, 700))):
            yy = y + k * 195; c.d.rectangle([X0, yy, X0 + q * U, yy + 175], fill=col); c.t(X0 + q * U + 35, yy + 88, f'{int(q + .5)}%', z, tc, wt, 'lm')
        y += 500
        if n < 3: c.d.rectangle([L, y - 66, R, y - 63], fill=LINE)
    c.foot(y - 10, ['Women 45 to 50, first counted in 2012: 16.8% then, 14.9% in 2024.', 'Source: U.S. Census Bureau, Current Population Survey, table H1.']); c.save('CARD_2.png')
card1(); card2()
