#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, SINCE, AGES, pct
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
        for l in sub: s.t(L, y, l, 84, INK2); y += 108
        return y
    def foot(s, y, src):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 40
        for l in src: s.t(L, y, l, 70, MUTE); y += 90
        s.i = s.i.crop((0, 0, W, y + 40)); s.h = y + 40
    def dot(s, x, y, r, col): s.d.ellipse([x - r, y - r, x + r, y + r], fill=col)
    def save(s, n): assert s.h <= 1.25 * W, s.h; s.i.save(f'{ROOT}/{n}', optimize=True)
def card1():
    m = {y: pct(y, 'men') for y in SINCE}; f = {y: pct(y, 'women') for y in SINCE}; c = Card(3750)
    c.head('Presidential elections, 1972 to 2024', ['Young men voted like young women.', "Now they're 7 points behind."], ['Share of men and women aged 18 to 24 who said they voted'])
    x0, x1, y0, y1 = 280, 2740, 3060, 1040; X = lambda y: x0 + 40 + (y - 1972) * (x1 - x0 - 80) / 52; Y = lambda p: y0 - p * (y0 - y1) / 60
    for p in range(0, 61, 10): c.d.rectangle([x0, Y(p) - 2, x1, Y(p) + 1], fill=LINE); c.t(x0 - 30, Y(p), f'{p}%', 78, MUTE, 400, 'rm')
    pm = [(X(y), Y(p)) for y, p in m.items()]; pf = [(X(y), Y(p)) for y, p in f.items()]
    c.d.polygon(pf + pm[::-1], fill=SOFT); c.d.line(pf, fill='#8f8a7e', width=18, joint='curve'); c.d.line(pm, fill=ACC, width=24, joint='curve')
    for y in SINCE: c.dot(X(y), Y(f[y]), 15, '#8f8a7e'); c.dot(X(y), Y(m[y]), 18, ACC)
    for y in (1972, 2024): c.dot(X(y), Y(f[y]), 30, MUTE); c.dot(X(y), Y(m[y]), 36, ACCT)
    for y in (1972, 1984, 1996, 2008, 2024): b = y in (1972, 2024); c.t(X(y), y0 + 35, str(y), 84, INK if b else MUTE, 700 if b else 400, 'ma')
    c.d.rectangle([x0, Y(23), x0 + 960, Y(5)], fill=PAPER); c.d.rectangle([x1 - 960, Y(23), x1, Y(5)], fill=PAPER)
    for y, x, a in ((1972, x0 + 60, 'l'), (2024, x1 - 20, 'r')):
        c.t(x, Y(17), f'Men {m[y]:.0f}%', 190, ACCT, 700, a + 's'); c.t(x, Y(10.8), f'Women {f[y]:.0f}%', 130, MUTE, 600, a + 's'); c.t(x, Y(6.6), f'in {y}', 92, INK2, 600, a + 's')
    c.foot(3235, ['Every presidential election since the voting age went from 21 to 18.', 'Source: U.S. Census Bureau, Voting and Registration, table A-1.']); c.save('CARD.png')
def card2():
    c = Card(3750); c.head('Presidential election of 2024', ["Old men vote as much", "as women. Young men don't."], ['Share of men and women who said they voted, by age'])
    x0, x1, y0, y1 = 280, 2850, 2990, 1060; w = (x1 - x0) / 4; Y = lambda p: y0 - p * (y0 - y1) / 80; name = ['18 to 24', '25 to 44', '45 to 64', '65 and older']
    for p in range(0, 81, 20): c.d.rectangle([x0, Y(p) - 2, x1, Y(p) + 1], fill=LINE); c.t(x0 - 30, Y(p), f'{p}%', 78, MUTE, 400, 'rm')
    for i, a in enumerate(AGES):
        mid = x0 + w * (i + .5); b = i == 0
        for sgn, sex in ((-1, 'men'), (1, 'women')):
            p = pct(2024, sex, a); x = mid + sgn * 146; col = ((ACCT if b else '#dc9a80') if sex == 'men' else (MUTE if b else '#bdb8ab'))
            c.d.rectangle([x - 135, Y(p) - 150, x + 135, Y(p) - 3], fill=PAPER); c.d.rectangle([x - 135, Y(p), x + 135, y0], fill=col)
            c.t(x, Y(p) - 28, f'{p:.0f}%', 118, (ACCT if b else INK) if sex == 'men' else INK2, 700, 'ms')
            if b: c.t(x, y0 - 40, 'Men' if sex == 'men' else 'Women', 72, PAPER, 700, 'ms')
        c.t(mid, y0 + 35, name[i], 92, INK, 700 if b else 600, 'ma')
    c.foot(3185, ['Left bar men, right bar women. Share of all people of that age.', 'Source: U.S. Census Bureau, Voting and Registration, table A-1.']); c.save('CARD_2.png')
card1(); card2()
