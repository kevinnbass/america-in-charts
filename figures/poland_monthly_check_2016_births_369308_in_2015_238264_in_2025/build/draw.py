#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, BIRTHS, PLAN
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, SOFT, GREY = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#e9b9a5', '#bdb7aa'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s, h): s.i = Image.new('RGB', (W, h), PAPER); s.d = ImageDraw.Draw(s.i); s.h = h
    def t(s, x, y, txt, size, col=INK, wt=400, a='la', k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col, anchor=a); b = s.d.textbbox((x, y), txt, font=f, anchor=a); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= s.h, ('runs out', txt, b); return b
    def head(s, kick, title, sub=()):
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
def grid(c, y0, y1, top):
    Y = lambda v: y0 - v * (y0 - y1) / top
    for v in range(0, top + 1, 100000): c.d.rectangle([380, Y(v) - 2, 2840, Y(v) + 1], fill=LINE); c.t(350, Y(v), f'{v:,}', 72, MUTE, 400, 'rm')
    return Y
def patch(c, x, y, txt, size, col, wt, a):
    b = c.d.textbbox((x, y), txt, font=font('i', size, wt), anchor=a); c.d.rectangle([b[0] - 14, b[1] - 12, b[2] + 14, b[3] + 12], fill=PAPER); c.t(x, y, txt, size, col, wt, a)
def card():
    c = Card(3750); c.head('Babies born in Poland, 2010 to 2025', ['Poland paid parents every month.', 'Births fell by more than a third.'], ['Live births in each year'])
    y0 = 2960; Y = grid(c, y0, 1420, 400000); ys = list(range(2010, 2026)); step = (2840 - 400) / len(ys); X = lambda y: 400 + (y - 2010 + .5) * step
    for y in ys:
        mark = y in (2015, 2025); col = (INK2 if mark else GREY) if y < 2016 else (ACCT if mark else ACC)
        c.d.rectangle([X(y) - step * .39, Y(BIRTHS[y]), X(y) + step * .39, y0], fill=col)
        if y in (2010, 2015, 2017, 2020, 2025): c.t(X(y), y0 + 35, str(y), 78, INK if y in (2015, 2017, 2025) else MUTE, 700 if y in (2015, 2017, 2025) else 400, 'ma')
    x = (X(2015) + X(2016)) / 2; c.d.rectangle([x - 5, 1085, x + 5, y0], fill=INK)
    c.t(x + 35, 1080, 'The monthly check starts, April 2016', 88, INK, 700)
    num = lambda y, v, z, col, a, dx: (c.d.rectangle([X(y) - 4, v, X(y) + 4, Y(BIRTHS[y])], fill=col), patch(c, X(y) + dx, v - 14, f'{round(BIRTHS[y], -3):,}', z, col, 700, a))
    num(2015, Y(401000), 128, INK, 'rs', step * .39 - 24); num(2017, Y(414000), 128, ACCT, 'ls', -step * .39); num(2025, Y(346000), 176, ACCT, 'rs', step * .39)
    c.foot(3135, ['Fewer women of childbearing age are part of the fall. The chart shows no cause.', '231,000 births in the 12 months to October 2026, preliminary.', 'Source: Eurostat, November 2026. Last 12 months: Statistics Poland.']); c.save('CARD.png')
def card_2():
    c = Card(3750); c.head('Babies born in Poland, 2013 to 2025', ['Births fell below even the gloomiest', 'forecast from before the check'], ['Live births, and the highest and lowest of four forecasts made in 2014'])
    y0 = 2960; Y = grid(c, y0, 1230, 400000); X = lambda y: 420 + (y - 2013) * (2230 - 420) / 12
    for k, col in (('very_high', MUTE), ('low', INK2)):
        p = [(X(y), Y(PLAN[y][k])) for y in sorted(PLAN) if y <= 2025]
        for a, b in zip(p, p[1:]):
            n = max(1, round((b[0] - a[0]) / 75))
            for i in range(n): c.d.line([(a[0] + (b[0] - a[0]) * (i + s) / n, a[1] + (b[1] - a[1]) * (i + s) / n) for s in (0, .6)], fill=col, width=14)
        for q in p: c.d.ellipse([q[0] - 15, q[1] - 15, q[0] + 15, q[1] + 15], fill=col)
    p = [(X(y), Y(BIRTHS[y])) for y in range(2013, 2026)]; c.d.line(p, fill=ACC, width=26, joint='curve')
    for i, q in enumerate(p): r = 36 if i == 12 else 18; c.d.ellipse([q[0] - r, q[1] - r, q[0] + r, q[1] + r], fill=ACCT if i == 12 else ACC)
    for v, w1, col, z in ((PLAN[2025]['very_high'], 'highest forecast', MUTE, 120), (PLAN[2025]['low'], 'lowest forecast', INK2, 120), (BIRTHS[2025], 'babies born', ACCT, 138)):
        patch(c, X(2025) + 60, Y(v) + 25, f'{round(v, -3):,}', z, col, 700, 'ls'); patch(c, X(2025) + 60, Y(v) + 115, w1, 74, INK2, 600, 'ls')
    for y in (2013, 2017, 2021, 2025): c.t(X(y), y0 + 35, str(y), 80, INK if y == 2025 else MUTE, 700 if y == 2025 else 400, 'ma')
    x = X(2016.25); c.d.rectangle([x - 4, 2290, x + 4, y0], fill=INK); c.t(x + 35, 2310, 'The monthly check', 84, INK, 700); c.t(x + 35, 2415, 'starts, April 2016', 84, INK, 700)
    c.foot(3135, ['The 2014 table prints 2013 to 2020 and 2025. Dashes join the printed years.', 'Sources: Statistics Poland, October 2014, table 35. Eurostat, November 2026.']); c.save('CARD_2.png')
card(); card_2()
