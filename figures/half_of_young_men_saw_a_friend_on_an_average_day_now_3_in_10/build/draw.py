#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, pick, saw, home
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
def chart(c, f, top, unit, x0=330, x1=2790, y0=3050, y1=1230):
    """faint dots: each year; thick line: three years together, drawn at the middle year"""
    X = lambda y: x0 + (y - 2003) * (x1 - x0) / 22; Y = lambda v: y0 - v * (y0 - y1) / top
    for v, l in unit: c.d.rectangle([x0, Y(v) - 2, x1, Y(v) + 1], fill=LINE); c.t(x0 - 30, Y(v), l, 78, MUTE, 400, 'rm')
    L3 = {y: f(pick(y - 1, y + 1, 'men')) for y in range(2004, 2025)}; p = [(X(y), Y(v)) for y, v in L3.items()]
    c.d.polygon([(p[0][0], y0)] + p + [(p[-1][0], y0)], fill=SOFT)
    for v, _ in unit[1:]: c.d.rectangle([x0, Y(v) - 1, x1, Y(v)], fill=LINE)
    for y in range(2003, 2026): a, b = X(y), Y(f(pick(y, y, 'men'))); c.d.ellipse([a - 15, b - 15, a + 15, b + 15], fill='#dba58e')
    c.d.line(p, fill=ACC, width=26, joint='curve')
    for a, b in (p[0], p[-1]): c.d.ellipse([a - 36, b - 36, a + 36, b + 36], fill=ACCT)
    for y in (2003, 2010, 2015, 2020, 2025): c.t(X(y), y0 + 35, str(y), 84, INK if y in (2003, 2025) else MUTE, 700 if y in (2003, 2025) else 400, 'ma')
    return X, Y, L3
FOOT = ['Line: three years together. Dots: single years. Men aged 15 to 24.', 'Source: U.S. Bureau of Labor Statistics, American Time Use Survey, 2003 to 2025.']
def card1():
    c = Card(3750); c.head('United States, 2003 to 2025', ['A day with a friend: half of', 'young men then, 29% now'], ['Share of men aged 15 to 24 who spent time with a friend', 'on an average day, in person'])
    X, Y, s = chart(c, saw, 62, [(0, '0'), (20, '20%'), (40, '40%'), (60, '60%')], y1=1120)
    c.t(X(2004) + 10, Y(s[2004]) + 390, '1 in 2', 200, INK, 700, 'ls'); c.t(X(2004) + 10, Y(s[2004]) + 500, f'{s[2004]:.0f}% in 2003 to 2005', 84, INK2, 600, 'ls')
    c.t(X(2024) + 60, Y(s[2024]) + 490, '3 in 10', 200, ACCT, 700, 'rs'); c.t(X(2024) + 60, Y(s[2024]) + 600, f'{s[2024]:.0f}% in 2023 to 2025', 84, INK2, 600, 'rs')
    c.foot(3235, FOOT); c.save('CARD.png')
def card2():
    h = lambda v: f'{int(round(v)) // 60} h {int(round(v)) % 60:02d} min'
    c = Card(3750); c.head('United States, 2003 to 2025', ['Home alone: young men went', 'from 2.7 hours a day to 4.5'], ['Waking hours men aged 15 to 24 spend at home with nobody', 'in the room, average day'])
    X, Y, s = chart(c, home, 345, [(0, '0'), (60, '1 h'), (120, '2 h'), (180, '3 h'), (240, '4 h'), (300, '5 h')], y1=1120)
    c.t(X(2004) + 10, Y(s[2004]) + 290, h(s[2004]), 170, INK, 700, 'ls'); c.t(X(2004) + 10, Y(s[2004]) + 400, '2003 to 2005', 84, INK2, 600, 'ls')
    c.t(X(2024) + 60, Y(s[2024]) + 760, h(s[2024]), 170, ACCT, 700, 'rs'); c.t(X(2024) + 60, Y(s[2024]) + 870, '2023 to 2025', 84, INK2, 600, 'rs')
    c.foot(3235, ['Without sleep, washing and dressing, and paid work.'] + FOOT); c.save('CARD_2.png')
if __name__ == '__main__': card1(); card2()
