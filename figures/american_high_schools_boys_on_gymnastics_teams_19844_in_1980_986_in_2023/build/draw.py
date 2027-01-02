#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, YEARS, GYM, GAME, n, left
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, SOFT, GREY, BLUE = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#f1dcd2', '#bdb7aa', '#2f5d7c'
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
    c = Card(3750)
    c.head('Boys on American high school teams', ['High schools traded', 'gymnasts for gamers'], ['Boys on gymnastics teams, school years ending 1979 to 2026,', 'and boys on video game teams from 2023'])
    x0, x1, y0, y1 = 300, 2800, 2930, 1330; X = lambda y: x0 + (y - 1979) * (x1 - x0) / 47; Y = lambda p: y0 - p * (y0 - y1) / 27000
    for p in (0, 10000, 20000): c.d.rectangle([x0, Y(p) - 2, x1, Y(p) + 1], fill=LINE); c.t(x0 - 25, Y(p), f'{p // 1000}k' if p else '0', 78, MUTE, 400, 'rm')
    pts = [(X(y), Y(n(y))) for y in YEARS]; c.d.polygon([(pts[0][0], y0)] + pts + [(pts[-1][0], y0)], fill=SOFT)
    c.d.line(pts, fill=ACC, width=22, joint='curve')
    g = [(X(y), Y(n(y, 'boys', GAME))) for y in sorted(GAME)]; c.d.line(g, fill=BLUE, width=26, joint='curve')
    for x, z in g: c.d.ellipse([x - 20, z - 20, x + 20, z + 20], fill=BLUE)
    for x, z, k in ((X(1980), Y(n(1980)), ACCT), (X(2023), Y(n(2023)), ACCT), (g[0][0], g[0][1], BLUE)): c.d.ellipse([x - 36, z - 36, x + 36, z + 36], fill=k)
    c.t(X(1980) + 75, Y(n(1980)) + 20, f'{n(1980):,}', 230, ACCT, 700, 'ls'); c.t(X(1980) + 170, Y(n(1980)) + 135, 'gymnasts in 1980', 96, INK2, 600, 'ls')
    c.t(X(2023) - 75, Y(n(2023, 'boys', GAME)) + 20, f"{n(2023, 'boys', GAME):,}", 230, BLUE, 700, 'rs'); c.t(X(2023) - 75, Y(n(2023, 'boys', GAME)) + 135, 'gamers in 2023', 96, INK2, 600, 'rs')
    c.t(X(2023) - 55, Y(4700), f'{n(2023):,}', 230, ACCT, 700, 'rs'); c.t(X(2023) - 55, Y(3000), 'gymnasts in 2023', 96, INK2, 600, 'rs')
    for y in (1980, 1990, 2000, 2010, 2023): b = y in (1980, 2023); c.t(X(y), y0 + 35, str(y), 84, INK if b else MUTE, 700 if b else 400, 'ma')
    c.foot(3110, ['Places on school teams; private clubs are not in it. No count in 2020 and 2021.', 'After 2023 the count lists no boys from Illinois, where teams kept competing.', 'Source: National Federation of State High School Associations.']); c.save('CARD.png')
def card2():
    c = Card(3750); y = c.head('American high school gymnastics, 1980 to 2023', ['Girls lost three of four.', 'Boys lost 19 of 20.'], ['Girls and boys on high school gymnastics teams']) + 80
    for l, k, col in (('Girls', 'girls', GREY), ('Boys', 'boys', ACCT)):
        c.t(L, y, l, 130, INK, 700); y += 185
        for s in (1980, 2023):
            w = n(s, k) / n(1980, 'girls') * 1750; c.t(L, y + 100, str(s), 96, INK2, 600, 'lm'); c.d.rectangle([L + 290, y, L + 290 + w, y + 200], fill=col); c.t(L + 290 + w + 40, y + 100, f'{n(s, k):,}', 170, INK, 700, 'lm'); y += 245
        y += 70
    c.foot(y, ['School years 1979-80 and 2022-23. Places on school teams; private clubs are not in it.', 'The count does not say why.', 'Source: National Federation of State High School Associations.']); c.save('CARD_2.png')
card1(); card2()
