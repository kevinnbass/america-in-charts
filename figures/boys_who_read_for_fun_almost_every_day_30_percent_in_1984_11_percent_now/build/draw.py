#!/usr/bin/env python3
"""Draws CARD.png (every test, 1984 to 2025) and CARD_2.png (100 boys then and now). Needs Pillow."""
import os, sys
sys.dont_write_bytecode = True; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, DAILY, NEVER, fun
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
ys, g = fun(13); v = {k: [(y, g(y, k, 'Male')[0]) for y in ys] for k in (DAILY, NEVER)}
def card1():
    c = Card(3700); top = c.head('American boys, age 13', ['Boys who read for fun almost', 'every day: 30% then, 11% now'], 'How often 13-year-old boys read for fun, 1984 to 2025')
    X0, X1, Y0, Y1 = 330, 2290, 2960, top + 190; X = lambda y: X0 + (y - 1984) * (X1 - X0) / 41; Y = lambda p: Y0 - p * (Y0 - Y1) / 40
    for p in (0, 10, 20, 30, 40): c.d.rectangle([X0, Y(p) - 2, X1, Y(p) + 1], fill=LINE); c.t(X0 - 62, Y(p), f'{p}%', 76, MUTE, a='rm')
    for y in (1984, 1994, 2004, 2012, 2025): c.t(X(y), Y0 + 40, str(y), 84 if y in (1984, 2025) else 76, INK if y in (1984, 2025) else MUTE, 700 if y in (1984, 2025) else 400, 'ma')
    for k, col, w in ((NEVER, INK2, 17), (DAILY, ACC, 26)):
        p = v[k]
        for (a, b), (e, f) in zip(p, p[1:]):
            if (a, e) == (2004, 2008):
                n = 7
                for j in range(n): q0, q1 = j / n, (j + .55) / n; c.d.line([(X(a + 4 * q0), Y(b + (f - b) * q0)), (X(a + 4 * q1), Y(b + (f - b) * q1))], fill=col, width=w)
            else: c.d.line([(X(a), Y(b)), (X(e), Y(f))], fill=col, width=w)
        for y, x in p: z = 34 if y in (1984, 2025) else 20; c.d.ellipse([X(y) - z, Y(x) - z, X(y) + z, Y(x) + z], fill=col)
    a, b, e, f = v[DAILY][0][1], v[NEVER][0][1], v[DAILY][-1][1], v[NEVER][-1][1]
    z = c.t(X(1984) + 20, Y(a) - 75, f'{a:.0f}%', 190, ACCT, 700, 'ls'); c.t(z[2] + 30, Y(a) - 75, 'almost every day', 74, ACCT, 600, 'ls')
    z = c.t(X(1984) + 20, Y(b) + 180, f'{b:.0f}%', 150, INK2, 700, 'ls'); c.t(z[2] + 34, Y(b) + 180, 'never or hardly ever', 84, INK2, 600, 'ls')
    c.t(X1 + 70, Y(f), f'{f:.0f}%', 150, INK2, 700, 'lm'); c.t(X1 + 74, Y(f) + 95, 'never or', 78, INK2, 600, 'la'); c.t(X1 + 74, Y(f) + 185, 'hardly ever', 78, INK2, 600, 'la')
    c.t(X1 + 70, Y(e), f'{e:.0f}%', 210, ACCT, 700, 'lm'); c.t(X1 + 74, Y(e) + 125, 'almost', 84, ACCT, 600, 'la'); c.t(X1 + 74, Y(e) + 220, 'every day', 84, ACCT, 600, 'la')
    c.foot(3160, ['Each dot is a national test. Dashed: the test booklet was revised in 2004.', 'Source: U.S. Department of Education, NAEP Long-Term Trend, 1984 to 2025.']); c.save('CARD.png')
def card2():
    c = Card(3700); top = c.head('American boys, age 13', ['Of 100 boys, 30 read almost', 'every day. Now 11 do.'], 'How often 13-year-old boys read for fun: 100 squares, 100 boys')
    S, G = 116, 14; PW = 10 * S + 9 * G
    for x0, y, i in ((L, 1984, 0), (R - PW, 2025, -1)):
        a, b = round(v[DAILY][i][1]), round(v[NEVER][i][1]); c.t(x0, top + 30, str(y), 150, INK, 700); y0 = top + 235
        for n in range(100):
            q, r = n % 10, n // 10; x, yy = x0 + q * (S + G), y0 + r * (S + G); col = ACC if n < a else INK2 if n >= 100 - b else '#dcd6c8'; c.d.rectangle([x, yy, x + S, yy + S], fill=col)
        y1 = y0 + PW + 55
        for num, lab, col in ((a, 'almost every day', ACCT), (b, 'never or hardly ever', INK2)):
            c.t(x0 + 190, y1, str(num), 170, col, 700, 'ra'); c.t(x0 + 225, y1 + 72, lab, 84, col, 600, 'la'); y1 += 205
    c.foot(y1 + 20, ['Light squares: once or twice a week, once or twice a month, a few times a year.', 'Source: U.S. Department of Education, NAEP Long-Term Trend, 1984 and 2025.']); c.save('CARD_2.png')
card1(); card2()
