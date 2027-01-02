#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, YEARS, Y, B, D, H, per
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, GREY = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#77736a'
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
    a, b = round(per(1963)), round(per(2025)); c = Card(3750)
    y = c.head('Japan, 1963 and 2025', ['Babies for each 100-year-old in', f'Japan: {a:,} in 1963, {b} in 2025'], ['One dot is one baby born that year', 'for each person of 100 or older']) + 50
    n = 150; p = (R - L) / n; r = 6.5
    def dots(k, y0, col):
        for i in range(k): x, z = L + p * (i % n + .5), y0 + p * (i // n + .5); c.d.ellipse([x - r, z - r, x + r, z + r], fill=col)
        return y0 + p * ((k - 1) // n + 1)
    q = c.t(L, y + 210, f'{a:,}', 230, INK, 700, 'ls'); c.t(q[2] + 50, y + 210, 'babies in 1963', 104, INK2, 600, 'ls'); y = dots(a, y + 265, ACC) + 110
    c.d.rectangle([L, y, R, y + 3], fill=LINE); y += 50
    q = c.t(L, y + 210, f'{b}', 230, ACCT, 700, 'ls'); c.t(q[2] + 50, y + 210, 'babies in 2025', 104, INK2, 600, 'ls'); y = dots(b, y + 265, ACCT) + 90
    c.foot(int(y), [f'People of 100 or older: {Y[1963][H]} in 1963, {Y[2025][H]:,} in 2025. Births: {Y[1963][B]:,} and {Y[2025][B]:,}.', 'More people reach 100, fewer babies are born. Children of foreigners are not counted.', 'Source: Ministry of Health, Labour and Welfare of Japan. 1963 without Okinawa\'s births.']); c.save('CARD.png')
def card2():
    c = Card(3750); c.head('Japan, every year from 1963 to 2025', ['Japan\'s births and deaths', 'traded places in 62 years'], ['Babies born and people who died, in millions a year'])
    x0, x1, y0, y1 = 300, 2340, 3010, 1130; X = lambda y: x0 + (y - 1963) * (x1 - x0) / 62; V = lambda v: y0 - v / 1e6 * (y0 - y1) / 2.1
    for p in (0, .5, 1, 1.5, 2): c.d.rectangle([x0, V(p * 1e6) - 2, x1, V(p * 1e6) + 1], fill=LINE); c.t(x0 - 30, V(p * 1e6), f'{p:g}', 78, MUTE, 400, 'rm')
    for k, col in ((D, GREY), (B, ACC)):
        pts = [(X(y), V(Y[y][k])) for y in YEARS]; c.d.line(pts, fill=col, width=24, joint='curve')
        for y in (1963, 2025): x, z = X(y), V(Y[y][k]); c.d.ellipse([x - 34, z - 34, x + 34, z + 34], fill=ACCT if k == B else INK2)
    c.t(X(1963) + 60, V(1.15e6), 'Births', 110, ACCT, 700, 'ls'); c.t(X(1963) + 60, V(1.15e6) + 105, '1,659,521 in 1963', 84, INK2, 600, 'ls')
    c.t(X(1963) + 60, V(.38e6), 'Deaths', 110, INK2, 700, 'ls'); c.t(X(1963) + 60, V(.38e6) + 105, '670,770 in 1963', 84, INK2, 600, 'ls')
    for k, n, col in ((D, 'deaths', INK2), (B, 'births', ACCT)): c.t(X(2025) + 60, V(Y[2025][k]) + 10, f'{Y[2025][k]:,}', 92, col, 700, 'ls'); c.t(X(2025) + 60, V(Y[2025][k]) + 110, f'{n} in 2025', 76, INK2, 600, 'ls')
    for y in (1963, 1980, 1990, 2000, 2010, 2025): b = y in (1963, 2025); c.t(X(y), y0 + 35, str(y), 84, INK if b else MUTE, 700 if b else 400, 'ma')
    c.t(X(1966) + 70, V(Y[1966][B]) + 30, '1966', 70, MUTE, 400, 'ls')
    c.foot(3185, ['Deaths also grow because the large generations have grown old.', 'Until 1972 the count leaves out Okinawa. Final figures.', 'Source: Ministry of Health, Labour and Welfare of Japan, vital statistics 2025, table 2.']); c.save('CARD_2.png')
card1(); card2()
