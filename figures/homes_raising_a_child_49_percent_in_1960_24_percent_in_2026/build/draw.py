#!/usr/bin/env python3
"""Draws CARD.png (share of homes raising a child, every year 1950 to 2026) and CARD_2.png (homes added since 1960). Needs Pillow."""
import os, sys
sys.dont_write_bytecode = True; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, fm, hh, share
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, GREY, SOFT = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#b9b3a4', '#f4e6dc'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s, h): s.i = Image.new('RGB', (W, h), PAPER); s.d = ImageDraw.Draw(s.i); s.h = h
    def t(s, x, y, txt, size, col=INK, wt=400, a='la', k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col, anchor=a); b = s.d.textbbox((x, y), txt, font=f, anchor=a); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= s.h, ('text runs out', txt, b); return b
    def head(s, kick, title, sub):
        s.t(L, 95, kick.upper(), 72, MUTE, 600); s.d.rectangle([L, 205, R, 208], fill=LINE); y = 250; z = 250
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in title) > R - L: z -= 2
        for l in title: s.t(L, y, l, z, INK, 650, k='n'); y += int(z * 1.05)
        for l in sub: s.t(L, y + 30, l, 92, INK2); y += 115
        return y + 45
    def foot(s, y, lines):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 40
        for l in lines: s.t(L, y, l, 72, MUTE); y += 92
        s.i = s.i.crop((0, 0, W, y + 40)); assert s.i.size[1] <= 1.25 * W
    def save(s, n): s.i.save(os.path.join(ROOT, n), optimize=True); print(n, s.i.size)
ys = sorted(share)
def frame(c, top, bottom, hi, ticks, label):
    X0, X1 = 330, 2290; X = lambda y: X0 + (y - 1950) * (X1 - X0) / 76; Y = lambda q: bottom - q * (bottom - top) / hi
    def grid():
        for q in ticks: c.d.rectangle([X0, Y(q) - 2, X1, Y(q) + 1], fill=LINE)
    grid()
    for q in ticks: c.t(X0 - 50, Y(q), label(q), 76, MUTE, a='rm')
    for y in (1950, 1960, 1980, 2000, 2026): e = y in (1960, 2026); c.t(X(y), bottom + 40, str(y), 92 if e else 76, INK if e else MUTE, 700 if e else 400, 'ma')
    return X, Y, grid
def card1():
    c = Card(3750); top = c.head('American homes', ['Homes raising a child:', '49% in 1960, 24% now'], ['Homes whose head is raising his or her own child under 18'])
    X, Y, grid = frame(c, top + 40, 3080, 64, (0, 20, 40), lambda q: f'{q}%')
    c.d.polygon([(X(y), Y(share[y])) for y in ys] + [(X(2026), Y(0)), (X(1950), Y(0))], fill=SOFT); grid()
    c.d.line([(X(y), Y(share[y])) for y in ys], fill=ACC, width=26, joint='curve')
    for y in (1960, 2026): c.d.ellipse([X(y) - 40, Y(share[y]) - 40, X(y) + 40, Y(share[y]) + 40], fill=ACC)
    c.t(X(1960) - 60, Y(share[1960]) - 75, f'{share[1960]:.0f}%', 270, ACCT, 700, 'ls')
    x = X(2026) + 75; c.t(x, Y(share[2026]), f'{share[2026]:.0f}%', 235, ACCT, 700, 'lm'); c.t(x + 8, Y(share[2026]) + 165, 'the lowest', 84, ACCT, 600); c.t(x + 8, Y(share[2026]) + 263, 'on record', 84, ACCT, 600)
    c.foot(3265, ['Every year from 1950 to 2026. Own, step and adopted children count.', 'Source: U.S. Census Bureau, Current Population Survey, tables FM-1 and HH-1.']); c.save('CARD.png')
def card2():
    c = Card(3750); top = c.head('American homes since 1960', ['84 million more homes,', '8 million more with kids'], ['All homes, and homes whose head is raising', 'his or her own child under 18'])
    X, Y, grid = frame(c, top + 90, 3080, 145, (0, 50, 100), lambda q: f'{q}M' if q else '0')
    a, b = [(X(y), Y(hh[y][0] / 1000)) for y in ys], [(X(y), Y(fm[y][1] / 1000)) for y in ys]
    c.d.polygon(a + [(X(2026), Y(0)), (X(1950), Y(0))], fill='#eeebe2'); c.d.polygon(b + [(X(2026), Y(0)), (X(1950), Y(0))], fill=SOFT); grid()
    c.d.line(a, fill=INK2, width=22, joint='curve'); c.d.line(b, fill=ACC, width=26, joint='curve')
    for v, col, tc, n, up in ((hh, INK2, INK2, 'all homes', 1), (fm, ACC, ACCT, 'raising a child', 0)):
        g = lambda y: (v[y][0] if up else v[y][1]) / 1000
        for y in (1960, 2026): c.d.ellipse([X(y) - 34, Y(g(y)) - 34, X(y) + 34, Y(g(y)) + 34], fill=col)
        c.t(X(1960) + 20, Y(g(1960)) - 75, f'{g(1960):.0f}M', 130, tc, 700, 'rs')
        z = 84
        x = X(2026) + 70; c.t(x, Y(g(2026)), f'{g(2026):.0f}M', 200, tc, 700, 'lm')
        for i, l in enumerate(n.split(' ', 1) if not up else [n]): c.t(x + 6, Y(g(2026)) + 115 + 98 * i, l, z, tc, 600)
    c.foot(3265, ['Every year from 1950 to 2026, in millions.', 'Source: U.S. Census Bureau, Current Population Survey, tables FM-1 and HH-1.']); c.save('CARD_2.png')
card1(); card2()
