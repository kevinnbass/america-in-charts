#!/usr/bin/env python3
"""Draws CARD.png (every count, 1850 to 2025) and CARD_2.png (1,000 people then and now). Needs Pillow."""
import os, sys
sys.dont_write_bytecode = True; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, NC, pct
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
        s.t(L, 95, kick.upper(), 72, MUTE, 600); s.d.rectangle([L, 205, R, 208], fill=LINE); y = 250; z = 230
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in title) > R - L: z -= 2
        for l in title: s.t(L, y, l, z, INK, 650, k='n'); y += int(z * 1.05)
        s.t(L, y + 25, sub, 92, INK2); return y + 150
    def foot(s, y, lines):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 40
        for l in lines: s.t(L, y, l, 72, MUTE); y += 92
        s.i = s.i.crop((0, 0, W, y + 40)); assert s.i.size[1] <= 1.25 * W
    def save(s, n): s.i.save(os.path.join(ROOT, n), optimize=True); print(n, s.i.size)
P = {y: pct(v) for y, v in NC.items()}
TITLE = ['Under 1% of North Carolina was', "born abroad. Now it's 10%."]
def card1():
    c = Card(3750); top = c.head('North Carolina', TITLE, "Share of the state's people who were born abroad, 1850 to 2025")
    X0, X1, Y0, Y1 = 300, 2330, 2960, top + 150; X = lambda y: X0 + (y - 1850) * (X1 - X0) / 175; Y = lambda p: Y0 - p * (Y0 - Y1) / 10.6
    for p in (0, 5, 10): c.d.rectangle([X0, Y(p) - 2, X1, Y(p) + 1], fill=LINE); c.t(X0 - 50, Y(p), f'{p}%', 76, MUTE, a='rm')
    for y in (1850, 1900, 1970, 2025): b = y in (1970, 2025); c.t(X(y), Y0 + 50, str(y), 84 if b else 76, INK if b else MUTE, 700 if b else 400, 'ma')
    # the 120 years under 1 percent: a bracket over the flat line
    q = Y(1.55); c.d.rectangle([X(1850), q - 4, X(1970), q + 3], fill=INK2)
    for y in (1850, 1970): c.d.rectangle([X(y) - 4, q, X(y) + 3, q + 50], fill=INK2)
    m = (X(1850) + X(1970)) / 2; c.t(m, q - 190, '120 years,', 120, INK, 700, 'ms'); c.t(m, q - 50, 'never 1 in 100', 120, INK, 700, 'ms')
    p = list(P.items())
    for (a, b), (e, f) in zip(p, p[1:]): c.d.line([(X(a), Y(b)), (X(e), Y(f))], fill=ACC, width=26)
    for y, v in p: z = 36 if y in (1970, 2025) else 20 if y <= 2000 else 13; c.d.ellipse([X(y) - z, Y(v) - z, X(y) + z, Y(v) + z], fill=ACC)
    c.t(X1 + 65, Y(P[2025]), f'{P[2025]:.0f}%', 210, ACCT, 700, 'lm')
    c.foot(3160, ['Dots to 2000: each census. From 2006: the yearly Census survey.', "Born abroad: not an American citizen at birth, today's citizens included.", 'Source: U.S. Census Bureau, nativity table 14 and survey table B05003.']); c.save('CARD.png')
def card2():
    c = Card(3750); top = c.head('North Carolina', ['Of 1,000 North Carolinians,', '6 were born abroad. Now 99.'], 'Each square is one of 1,000 people who live in the state')
    G, K, ROWS = 9, 25, 40; PW = 1270; S = (PW - (K - 1) * G) / K; y0 = top + 215
    for x0, y in ((L, 1970), (R - PW, 2025)):
        n = round(10 * P[y]); c.t(x0, top + 20, str(y), 150, INK, 700)
        for k in range(1000): x, yy = x0 + k % K * (S + G), y0 + k // K * (S + G) * .93; c.d.rectangle([x, yy, x + S, yy + S * .92], fill=ACC if k < n else '#dcd6c8')
        y1 = y0 + ROWS * (S + G) * .93 + 20; b = c.t(x0, y1, str(n), 210, ACCT, 700); c.t(b[2] + 40, y1 + 108, 'born abroad', 92, ACCT, 600); c.t(x0, y1 + 245, f'{NC[y][1]:,} people', 84, INK2)
    c.foot(y1 + 385, ['Born abroad: not an American citizen at birth.', 'Source: U.S. Census Bureau, nativity table 14 and survey table B05003.']); c.save('CARD_2.png')
card1(); card2()
