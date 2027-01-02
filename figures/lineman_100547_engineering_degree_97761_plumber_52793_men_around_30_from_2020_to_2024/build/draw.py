#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, AGES, A, D, point
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, GREY, DARK = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#bdb7aa', '#8d877a'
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
    def foot(s, y, src, n):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 40
        for l in src: s.t(L, y, l, 70, MUTE); y += 90
        i = s.i.crop((0, 0, W, y + 40)); assert i.height <= 1.25 * W, i.height; i.save(f'{ROOT}/{n}', optimize=True); print(n, i.size)
def card1():
    c = Card(3900)
    y = c.head('Men around 30, United States, 2020 to 2024', ["The lineman makes an engineer's", "money. The plumber doesn't."], ['Typical pay a year, working full time, in 2024 dollars']) + 55
    bars = (('Lineman', "no bachelor's degree", 'lineman', ACC), ('Engineering', "bachelor's degree", 'any_engineering_degree', DARK), ('All subjects', "bachelor's degree", 'bachelors', GREY), ('Electrician', "no bachelor's degree", 'electrician', GREY), ('Plumber', "no bachelor's degree", 'plumber', GREY))
    x0, top = 1130, point(D['lineman'])
    for a, b, g, col in bars:
        v = point(D[g]); big = g == 'lineman'; h = 330; x1 = x0 + v / top * (R - x0)
        c.t(L, y + h / 2 - 8, a, 128, ACCT if big else INK, 700, 'ls'); c.t(L, y + h / 2 + 92, b, 84, INK2, 400, 'ls')
        c.d.rectangle([x0, y, x1, y + h], fill=col); c.t(x1 - 45, y + h / 2, f'${v:,}', 190 if big else 150, PAPER if col in (ACC, DARK) else INK, 700, 'rm'); y += h + 62
    c.foot(y + 20, ["Half made more, half less. Ages 28 to 32, no degree above a bachelor's. 822 linemen", 'asked, margin $6,200 either way. One in three works 50 hours a week or more.', 'Plumbers include pipefitters. Source: U.S. Census Bureau survey, our count.'], 'CARD.png')
def card2():
    c = Card(3900)
    c.head('Men by age, United States, 2020 to 2024', ['The typical college man drew level', 'with the lineman around 40'], ['Typical pay a year, working full time, in 2024 dollars'])
    S = {g: [point(A[a, g]) for a in AGES] for g in ('any_engineering_degree', 'bachelors', 'plumber', 'lineman')}
    x0, x1, y0, y1 = 430, 2780, 2960, 1000; X = lambda i: x0 + 60 + i * (x1 - x0 - 60) / (len(AGES) - 1); Y = lambda p: y0 - p * (y0 - y1) / 140000
    for p in range(0, 140001, 20000): c.d.rectangle([x0, Y(p) - 2, R, Y(p) + 1], fill=LINE); c.t(x0 - 30, Y(p), f'${p // 1000},000' if p else '$0', 74, MUTE, 400, 'rm')
    for g, col, w in (('any_engineering_degree', GREY, 20), ('plumber', GREY, 20), ('bachelors', INK, 24), ('lineman', ACC, 30)):
        P = [(X(i), Y(v)) for i, v in enumerate(S[g])]; c.d.line(P, fill=col, width=w, joint='curve')
        for x, y in P: c.d.ellipse([x - w * .7, y - w * .7, x + w * .7, y + w * .7], fill=col)
    i = AGES.index('28-32'); c.d.ellipse([X(i) - 38, Y(S['lineman'][i]) - 38, X(i) + 38, Y(S['lineman'][i]) + 38], fill=ACCT)
    c.t(X(i), Y(S['lineman'][i]) - 110, 'Lineman', 120, ACCT, 700, 'rs')
    c.t(X(5.45), Y(91500), "Any bachelor's degree", 104, INK, 700, 'ma'); c.t(X(3.1), Y(128500), 'Engineering degree', 104, DARK, 700, 'rs'); c.t(X(5), Y(59000), 'Plumber', 104, DARK, 700, 'ma')
    for k, a in enumerate(AGES):
        if k % 2 == 0: c.t(X(k), y0 + 35, a.replace('-', ' to '), 80, INK if k == i else MUTE, 700 if k == i else 400, 'ma')
    c.foot(3130, ["Different men at each age, not the same men followed. Half made more, half less.", "Lineman and plumber: no bachelor's. The other two: a bachelor's and nothing higher.", 'Plumbers include pipefitters. Source: U.S. Census Bureau survey, our count.'], 'CARD_2.png')
card1(); card2()
