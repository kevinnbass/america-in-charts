#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, YEARS, NAME, miss, gap
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, SOFT, PALE, GREY = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#f1dcd2', '#e9b9a5', '#bdb7aa'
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
    c = Card(3750); y = c.head('Of 100 boys, at the death rates of 2024', ['American boys are less likely to', 'reach 65 than boys in Algeria'], ['How many of 100 boys do not live to see 65'])
    order = ['ITA', 'JPN', 'CAN', 'GBR', 'DEU', 'FRA', 'CHL', 'ALB', 'DZA', 'USA']; order.sort(key=lambda k: miss(k, 2024)); own = {'USA': 'America', 'GBR': 'Britain'}; three = ('CHL', 'ALB', 'DZA')
    x0, x1, top, step, h = 780, 2560, y + 60, 222, 168
    for i, k in enumerate(order):
        v = miss(k, 2024); yy = top + i * step; us = k == 'USA'; x = x0 + v * (x1 - x0) / 20
        c.d.rectangle([x0, yy, x, yy + h], fill=ACCT if us else PALE if k in three else '#ddd8cc')
        c.t(x0 - 40, yy + h / 2, own.get(k, NAME[k]), 118 if us or k in three else 104, ACCT if us else INK if k in three else MUTE, 700 if us or k in three else 400, 'rm')
        c.t(x + 35, yy + h / 2, str(round(v)), 190 if us else 140, ACCT if us else INK if k in three else MUTE, 700 if us or k in three else 600, 'lm')
    c.d.rectangle([x0 - 4, top - 20, x0, top + len(order) * step - 30], fill=GREY)
    c.foot(top + len(order) * step + 30, ['If the death rates of 2024 stayed for life; not a forecast. Ten countries of 217;', 'America is 70th. Source: World Bank, from UN life tables, December 16, 2026.']); c.save('CARD.png')
def card2():
    c = Card(3750); c.head('Boys who miss 65, 1960 to 2024', ['American boys fell 7 in 100', 'behind other rich countries'], ['How many more of 100 boys miss 65 in America than on average', 'in Canada, Britain, France, Germany, Italy and Japan'])
    a, z = YEARS[0], YEARS[-1]; x0, x1, y0, y1 = 280, 2700, 2960, 1230; X = lambda y: x0 + (y - a) * (x1 - x0) / (z - a); Y = lambda p: y0 - p * (y0 - y1) / 12.5
    for p in (0, 3, 6, 9, 12): c.d.rectangle([x0, Y(p) - 2, x1, Y(p) + 1], fill=LINE); c.t(x0 - 40, Y(p), str(p), 78, MUTE, 400, 'rm')
    pts = [(X(y), Y(gap(y))) for y in YEARS]; c.d.polygon([(x0, y0)] + pts + [(x1, y0)], fill=SOFT); c.d.line(pts, fill=ACC, width=22, joint='curve')
    for y in (1980, 2021, z): c.d.ellipse([X(y) - 32, Y(gap(y)) - 32, X(y) + 32, Y(gap(y)) + 32], fill=ACCT)
    for y in (a, 1980, 2000, z): b = y in (1980, z); c.t(X(y), y0 + 35, str(y), 84, INK if b else MUTE, 700 if b else 400, 'ma')
    c.t(X(1980), Y(gap(1980)) - 190, str(round(gap(1980))), 250, INK, 700, 'ms'); c.t(X(1980), Y(gap(1980)) - 75, 'in 1980', 92, INK2, 600, 'ms')
    c.t(X(z) + 55, Y(gap(z)) + 20, str(round(gap(z))), 250, ACCT, 700, 'lm'); c.t(X(2021) - 60, Y(gap(2021)) + 10, f'{round(gap(2021))} in 2021, Covid', 92, INK2, 600, 'rm')
    c.foot(3135, ['At the death rates of each year. The gap was 6 in 1968, then down to 3 by 1983.', 'Source: World Bank, from UN life tables, December 16, 2026; average by us.']); c.save('CARD_2.png')
card1(); card2()
