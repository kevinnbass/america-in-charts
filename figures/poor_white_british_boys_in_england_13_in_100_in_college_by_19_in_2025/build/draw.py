#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, D, LARGE, STARTS, WB, BA, BD, pct, spring
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, GREY = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#bdb7aa'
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
        for l in src: s.t(L, y, l, 68, MUTE); y += 88
        s.i = s.i.crop((0, 0, W, y + 35)); s.h = y + 35
    def save(s, n): assert s.h <= 1.25 * W, s.h; s.i.save(f'{ROOT}/{n}', optimize=True)
def card1():
    c = Card(3900); y = c.head('England, boys from poor families, by 2025', ['All were poor. 13 in 100 white', 'British boys reached college.'], ['Of every 100 boys on free school meals, how many were in college by 19']) + 45
    x0 = 1235; x1 = 2680; X = lambda p: x0 + p * (x1 - x0) / 60; step = 148
    for g in LARGE:
        p = pct(g); big = g in (WB, BA, BD); col = ACCT if g == WB else INK2 if big else GREY; n = {WB: 'White British', BA: 'Black African', BD: 'Bangladeshi', 'White and Black Caribbean': 'Mixed white and Black Caribbean', 'White and Black African': 'Mixed white and Black African', 'White and Asian': 'Mixed white and Asian'}.get(g, g)
        hh = 62 if g == WB else 50; m = y + step // 2
        c.t(x0 - 40, m, n, 88 if big else 72, ACCT if g == WB else INK if big else INK2, 700 if big else 400, 'rm'); c.d.rectangle([x0, m - hh, X(p), m + hh], fill=col)
        c.t(X(p) + 30, m, f'{p:.0f}', 150 if g == WB else 110 if big else 78, ACCT if g == WB else INK if big else INK2, 700 if big else 500, 'lm'); y += step
    c.foot(y + 35, ['State schools. Groups with at least 500 boys. Smaller: Irish Traveller 5 of 58,', 'Irish 27 of 134, Gypsy or Roma 71 of 299, Chinese 47 of 64. Poor white British girls: 21.', 'Source: Department for Education, Widening participation in higher education, 2024/25.']); c.save('CARD.png')
def card2():
    c = Card(3750); c.head('England, boys from poor families, 2010 to 2025', ['Poor white British boys never', 'reached 14 in 100 in 16 years'], ['Of every 100 boys on free school meals, how many were in college by 19'])
    x0, x1, y0, y1 = 280, 2560, 2990, 1120; X = lambda s: x0 + (s - 2005) * (x1 - x0) / 15; Y = lambda p: y0 - p * (y0 - y1) / 60
    for p in (0, 20, 40, 60): c.d.rectangle([x0, Y(p) - 2, x1, Y(p) + 1], fill=LINE); c.t(x0 - 30, Y(p), str(p), 78, MUTE, 400, 'rm')
    for g, col, w in ((BD, GREY, 18), (BA, INK2, 18), (WB, ACC, 30)):
        q = [(X(s), Y(pct(g, start=s))) for s in STARTS]; c.d.line(q, fill=col, width=w, joint='curve')
        for a, b in q: z = w * .62; c.d.ellipse([a - z, b - z, a + z, b + z], fill=col)
    for s in (2005, 2020): a, b = X(s), Y(pct(WB, start=s)); c.d.ellipse([a - 36, b - 36, a + 36, b + 36], fill=ACCT)
    c.t(X(2005) + 10, Y(pct(WB, start=2005)) - 65, f'{pct(WB, start=2005):.0f}', 190, INK, 700, 'ls'); c.t(x1 + 60, Y(pct(WB)), f'{pct(WB):.0f}', 230, ACCT, 700, 'lm')
    c.t(x1 + 60, Y(56), f'{pct(BA):.0f}', 120, INK2, 700, 'lm'); c.t(x1 + 60, Y(50.5), f'{pct(BD):.0f}', 120, MUTE, 700, 'lm')
    c.t(X(2013), Y(15.9), 'Poor white British boys', 100, ACCT, 700, 'ms')
    c.t(X(2014.5), Y(55.6), 'Poor Black African boys', 88, INK2, 700, 'ms'); c.t(X(2014.5), Y(45), 'Poor Bangladeshi boys', 88, MUTE, 700, 'ms')
    for v in (2010, 2015, 2020, 2025): b = v in (2010, 2025); c.t(X(v - 5), y0 + 35, str(v), 84, INK if b else MUTE, 700 if b else 400, 'ma')
    c.foot(3165, ['State schools. The year is the one in which the school year ends. Highest for white British', 'boys: 13.8 in 2023 and 2024. Exam grades in the Covid years lifted 2022 to 2024.', 'Source: Department for Education, Widening participation in higher education, 2024/25.']); c.save('CARD_2.png')
card1(); card2()
