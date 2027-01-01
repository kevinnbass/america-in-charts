#!/usr/bin/env python3
"""Draws CARD.png (every census and yearly survey, 1980 to 2025) and CARD_2.png (five places, 1980 and 2025). Needs Pillow."""
import os, sys
sys.dont_write_bytecode = True; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, US, THEN, NOW, pct
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, PALE = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#d8b9a8'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s, h): s.i = Image.new('RGB', (W, h), PAPER); s.d = ImageDraw.Draw(s.i); s.h = h
    def t(s, x, y, txt, size, col=INK, wt=400, a='la', k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col, anchor=a); b = s.d.textbbox((x, y), txt, font=f, anchor=a); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= s.h, ('text runs out', txt, b); return b
    def head(s, kick, title, sub):
        s.t(L, 95, kick.upper(), 72, MUTE, 600); s.d.rectangle([L, 205, R, 208], fill=LINE); y = 250; z = 230
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in title) > R - L: z -= 2
        for l in title: s.t(L, y, l, z, INK, 650, k='n'); y += int(z * 1.05)
        s.t(L, y + 25, sub, 92, INK2); return y + 150
    def foot(s, y, lines):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 40
        for l in lines: s.t(L, y, l, 72, MUTE); y += 92
        s.i = s.i.crop((0, 0, W, y + 40)); assert s.i.size[1] <= 1.25 * W
    def save(s, n): s.i.save(os.path.join(ROOT, n), optimize=True); print(n, s.i.size)
def card1():
    c = Card(3750); top = c.head('The language at home', ['11% of America spoke another', "language at home. Now it's 23%."], 'Share of people aged 5 and over, 1980 to 2025')
    X0, X1, Y0, Y1 = 300, 2290, 2960, top + 150; X = lambda y: X0 + (y - 1980) * (X1 - X0) / 45; Y = lambda p: Y0 - p * (Y0 - Y1) / 25
    for p in (0, 10, 20): c.d.rectangle([X0, Y(p) - 2, X1, Y(p) + 1], fill=LINE); c.t(X0 - 50, Y(p), f'{p}%', 76, MUTE, a='rm')
    for y in (1980, 1990, 2000, 2010, 2025): b = y in (1980, 2025); c.t(X(y), Y0 + 50, str(y), 84 if b else 76, INK if b else MUTE, 700 if b else 400, 'ma')
    p = [(y, pct(v)) for y, v in sorted(US.items())]
    for (a, b), (e, f) in zip(p, p[1:]): c.d.line([(X(a), Y(b)), (X(e), Y(f))], fill=ACC, width=26)
    for y, v in p: z = 40 if y in (1980, 2025) else 24 if y <= 2000 else 15; c.d.ellipse([X(y) - z, Y(v) - z, X(y) + z, Y(v) + z], fill=ACC)
    c.t(X(1980) - 10, Y(9.4), f'{p[0][1]:.0f}%', 210, ACCT, 700, 'la'); c.t(X1 + 75, Y(p[-1][1]), f'{p[-1][1]:.0f}%', 230, ACCT, 700, 'lm')
    c.t(X(1980), Y(5.2), f"{US[1980]['o'] / 1e6:.0f} million people", 100, INK2, 600, 'ls'); c.t(X(2025), Y(16.8), f"{US[2025]['o'] / 1e6:.0f} million people", 100, INK2, 600, 'rs')
    c.foot(3160, [f"Of the {US[2025]['o'] / 1e6:.0f} million, {100 * US[2025]['vw'] / US[2025]['o']:.0f}% speak English very well.", 'To 2000: each census. From 2006: the yearly Census survey.', 'Source: U.S. Census Bureau, report ACS-22 and survey table B16005.']); c.save('CARD.png')
def card2():
    c = Card(3750); top = c.head('The language at home', ['25% of San Jose spoke another', "language at home. Now it's 59%."], 'Share of people aged 5 and over')
    rows = [('San Jose', THEN['San Jose'], NOW['San Jose']), ('Los Angeles', THEN['Los Angeles'], NOW['Los Angeles']), ('California', THEN['California'], NOW['California']), ('Nevada', THEN['Nevada'], NOW['Nevada']), ('United States', US[1980], US[2025])]
    X0, X1 = 800, 2560; X = lambda p: X0 + p * (X1 - X0) / 60; y = top + 190; H, G = 150, 105; end = y + len(rows) * (2 * H + G) - G
    c.d.rectangle([X(50) - 3, y - 60, X(50) + 2, end + 30], fill=MUTE); c.t(X(50), y - 80, 'half the people', 80, INK2, 600, 'ms')
    for n, a, b in rows:
        c.t(X0 - 50, y + H, n, 96, INK, 700, 'rm')
        for k, (v, yr) in enumerate(((a, 1980), (b, 2025))):
            p = pct(v); yy = y + k * H; c.d.rectangle([X0, yy + 4, X(p), yy + H - 5], fill=ACC if k else PALE)
            c.t(X0 + 30, yy + H / 2, str(yr), 76, PAPER if k else INK2, 600, 'lm')
            inside = X(p) + 250 > X(50) > X(p); c.t(X(p) + 30, yy + H / 2, f'{p:.0f}%', 130 if k else 104, ACCT if k else INK2, 700, 'lm') if not inside else c.t(X(p) - 30, yy + H / 2, f'{p:.0f}%', 130 if k else 104, PAPER if k else INK2, 700, 'rm')
        y += 2 * H + G
    c.foot(end + 110, ['1980: census. 2025: the yearly Census survey.', 'Source: U.S. Census Bureau, 1980 tables 236 and 246, survey table B16005.']); c.save('CARD_2.png')
card1(); card2()
