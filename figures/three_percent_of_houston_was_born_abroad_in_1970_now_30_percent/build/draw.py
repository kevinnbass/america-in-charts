#!/usr/bin/env python3
"""Draws CARD.png (every count, 1920 to 2025) and CARD_2.png (100 people then and now). Needs Pillow."""
import os, sys
sys.dont_write_bytecode = True; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, HOU, pct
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
        q = next(q for q in range(92, 60, -1) if s.d.textlength(sub, font=font('i', q)) <= R - L); s.t(L, y + 25, sub, q, INK2); return y + 150
    def foot(s, y, lines):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 40
        for l in lines: s.t(L, y, l, 72, MUTE); y += 92
        s.i = s.i.crop((0, 0, W, y + 40)); assert s.i.size[1] <= 1.25 * W
    def save(s, n): s.i.save(os.path.join(ROOT, n), optimize=True); print(n, s.i.size)
P = {y: pct(v) for y, v in HOU.items()}
TITLE = ['3% of Houston was foreign-born', "in 1970. Now it's 30%."]
def card1():
    c = Card(3700); top = c.head('Houston, Texas', TITLE, 'Share of the people in the city who were foreign-born, 1920 to 2025')
    X0, X1, Y0, Y1 = 330, 2320, 2960, top + 150; X = lambda y: X0 + (y - 1920) * (X1 - X0) / 105; Y = lambda p: Y0 - p * (Y0 - Y1) / 35
    for p in (0, 10, 20, 30): c.d.rectangle([X0, Y(p) - 2, X1, Y(p) + 1], fill=LINE); c.t(X0 - 62, Y(p), f'{p}%', 76, MUTE, a='rm')
    for y in (1920, 1945, 1970, 2000, 2025): b = y in (1970, 2025); c.t(X(y), Y0 + 40, str(y), 84 if b else 76, INK if b else MUTE, 700 if b else 400, 'ma')
    # the law of Oct. 3, 1965, and what the president said of it
    x = X(1965.75); q = Y(30) + 75; c.d.rectangle([x - 4, q, x + 3, Y0], fill=INK2)
    c.d.rectangle([x - 780, q + 300, x - 20, q + 710], fill=PAPER)
    for i, (l, z, w, col) in enumerate((('President Johnson,', 76, 400, INK2), ('signing the 1965', 76, 400, INK2), ('immigration law:', 76, 400, INK2), ('"It does not', 104, 700, INK), ('affect the lives', 104, 700, INK), ('of millions."', 104, 700, INK))): c.t(x - 45, q + (i * 96 if i < 3 else 320 + (i - 3) * 126), l, z, col, w, 'ra')
    p = list(P.items())
    for (a, b), (e, f) in zip(p, p[1:]): c.d.line([(X(a), Y(b)), (X(e), Y(f))], fill=ACC, width=26)
    for y, v in p: z = 36 if y in (1970, 2025) else 20 if y <= 2000 else 13; c.d.ellipse([X(y) - z, Y(v) - z, X(y) + z, Y(v) + z], fill=ACC)
    c.t(X(1970) + 110, Y(P[1970]) + 30, f'{P[1970]:.0f}%', 210, ACCT, 700, 'ls'); c.t(X1 + 65, Y(P[2025]), f'{P[2025]:.0f}%', 210, ACCT, 700, 'lm')
    c.foot(3160, ['Dots to 2000: each census. From 2006: the yearly Census survey.', 'Source: U.S. Census Bureau, nativity table 23 and survey table B05003.']); c.save('CARD.png')
def card2():
    c = Card(3700); top = c.head('Houston, Texas', ['Of 100 people in Houston,', '3 were foreign-born. Now 30.'], 'Each square is one of 100 people who live in the city'); S, G = 116, 14; PW = 10 * S + 9 * G
    for x0, y in ((L, 1970), (R - PW, 2025)):
        n = round(P[y]); c.t(x0, top + 30, str(y), 150, INK, 700); y0 = top + 235
        for k in range(100): x, yy = x0 + k % 10 * (S + G), y0 + k // 10 * (S + G); c.d.rectangle([x, yy, x + S, yy + S], fill=ACC if k < n else '#dcd6c8')
        y1 = y0 + PW + 50; b = c.t(x0, y1, str(n), 230, ACCT, 700); c.t(b[2] + 40, y1 + 118, 'foreign-born', 92, ACCT, 600); c.t(x0, y1 + 270, f'{HOU[y][1]:,} people', 84, INK2)
    c.foot(y1 + 440, ['Foreign-born: not an American citizen at birth.', 'Source: U.S. Census Bureau, nativity table 23 and survey table B05003.']); c.save('CARD_2.png')
card1(); card2()
