#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, BAR, AGE, OLD, NEAR
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, GREY = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#b9b3a6'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s, h): s.i = Image.new('RGB', (W, h), PAPER); s.d = ImageDraw.Draw(s.i); s.h = h
    def t(s, x, y, txt, size, col=INK, wt=400, a='la', k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col, anchor=a); b = s.d.textbbox((x, y), txt, font=f, anchor=a); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= s.h, ('runs out', txt, b); return b
    def head(s, title, sub):
        y = 110; z = 290
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in title) > R - L: z -= 2
        for l in title: s.t(L, y, l, z, INK, 650, k='n'); y += int(z * 1.05)
        y += 40
        for l in sub: s.t(L, y, l, 88, INK2); y += 112
        return y
    def foot(s, y, src):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 40
        for l in src: s.t(L, y, l, 70, MUTE); y += 90
        s.i = s.i.crop((0, 0, W, y + 40)); s.h = y + 40
    def save(s, n): assert s.h <= 1.25 * W, s.h; s.i.save(f'{ROOT}/{n}', optimize=True)
def card1():
    c = Card(3750); c.head(['Winning the election doubled', 'her risk of divorce, not his'], ['Married candidates for mayor and Parliament in Sweden:', 'divorced within four years of the election, of every 100'])
    base, unit = 2790, 118
    c.d.rectangle([L, base, R, base + 4], fill=MUTE)
    for who, x, lab, col, tc in (('women who lost', 190, 'She lost', GREY, INK2), ('women who won', 800, 'She won', ACC, ACCT), ('men who lost', 1640, 'He lost', GREY, INK2), ('men who won', 2250, 'He won', GREY, INK2)):
        v = BAR[who]; top = base - v * unit; big = who == 'women who won'
        c.d.rectangle([x, top, x + 560, base - 1], fill=col)
        c.t(x + 280, top - 45, f'{v:.0f}', 400 if big else 260, tc, 700, 'ms'); c.t(x + 280, base + 50, lab, 116, tc if big else INK, 700 if big else 600, 'ma')
    c.foot(3010, ['Elections from 1991 to 2010. Rounded: the men\'s bars are 6.5 and 7.0. Read off a chart.', 'Source: Olle Folke and Johanna Rickne, draft of January 2019, page 21.']); c.save('CARD.png')
def card2():
    c = Card(3750); c.head(['The extra divorces came where', 'he was four or more years older'], ['Swedish women who won, compared with women who lost:', 'extra marriages ended by divorce, of every 100'])
    x0, step, base, unit = 330, 308, 2660, 82
    X = lambda y: x0 + step * y; Y = lambda v: base - unit * v
    for v in (0, 5, 10, 15, 20):
        if v: c.d.rectangle([x0, Y(v), R, Y(v) + 3], fill=LINE)
        c.t(x0 - 40, Y(v), str(v), 84, MUTE, 400, 'rm')
    c.d.rectangle([x0, base, R, base + 5], fill=MUTE)
    for k, col, wd, r in ((NEAR, '#8f897d', 22, 30), (OLD, ACC, 28, 36)):
        p = [(X(0), Y(0))] + [(X(y), Y(AGE[k][y][0])) for y in range(1, 9)]
        c.d.line(p, fill=col, width=wd, joint='curve')
        for x, y in p[1:]: c.d.ellipse([x - r, y - r, x + r, y + r], fill=col)
    c.t(X(.25), Y(17.6), 'He was four or more', 104, ACCT, 700, 'ls'); c.t(X(.25), Y(16.1), 'years older than she', 104, ACCT, 700, 'ls')
    c.t(X(3.1), Y(6.8), 'Less than four years apart:', 96, INK2, 700, 'ls'); c.t(X(3.1), Y(5.4), 'no measurable difference', 96, INK2, 600, 'ls')
    for y in range(0, 9): c.t(X(y), base + 45, 'vote' if y == 0 else str(y), 88, INK if y in (0, 8) else MUTE, 700 if y in (0, 8) else 400, 'ma')
    c.t((x0 + R) / 2, base + 165, 'years after the election', 84, MUTE, 400, 'ma')
    c.foot(2960, ['303 and 318 candidacies. Small groups: the fourth-year value for older husbands, 14,', 'could be 6 to 22. Read off a chart. Source: Folke and Rickne, draft of January 2019, p. 24.']); c.save('CARD_2.png')
card1(); card2()
