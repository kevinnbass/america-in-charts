#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, K, COUNTS, money
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, SOFT, GREY = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#f1dcd2', '#bdb7aa'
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
    a, b = money(K[0])[1] / 1e6, money(K[1])[1] / 1e6; c = Card(3750)
    y = c.head('American charities and foundations, 2024', ['For every $1 marked for men,', 'charities marked $10 for women'], ['Dollars in gifts whose stated purpose names', 'women or girls, or men or boys']) + 60
    y0, top = y + 1660, y + 210; s = (y0 - top) / a
    for x, v, big, l, col, z in ((330, a, '$1.3 billion', 'for women or girls', ACCT, 190), (1700, b, '$133 million', 'for men or boys', GREY, 190)):
        c.d.rectangle([x, y0 - v * s, x + 970, y0], fill=col); c.t(x + 485, y0 - v * s - 45, big, z, ACCT if col == ACCT else INK, 700, 'ms'); c.t(x + 485, y0 + 40, l, 104, INK, 700, 'ma')
    c.d.rectangle([L, y0, R, y0 + 4], fill=MUTE)
    c.foot(y0 + 220, ['Paid gifts that name one sex only. About $997 of every $1,000 names neither.', 'Without the Gates Foundation it is 6 to 1. Returns sent in by November 2026.', 'Source: IRS Forms 990 and 990-PF, tax year 2024, our count.']); c.save('CARD.png')
def card2():
    c = Card(3750); n = [('Federal grant programs', 'by name, 2008 to 2026. Both of the men\'s: domestic violence'), ('Grant notices, kids in trouble with the law', 'by title, Justice Department\'s juvenile office, 2008 to 2026'), ('Medical research projects', 'by title, public list of the NIH, fiscal 2025')]
    y = c.head('Women or girls, men or boys: who is in the name', ["Washington's grants named", 'women often and men rarely'], []) + 50
    for (h, sub), (_, a, b) in zip(n, COUNTS):
        c.t(L, y, h, 108, INK, 700); c.t(L, y + 135, sub, 80, INK2); y += 265
        for v, l, col in ((a, 'women or girls', ACCT), (b, 'men or boys', GREY)):
            x = L + v / a * 1750
            if v: c.d.rectangle([L, y, x, y + 175], fill=col)
            else: x = L - 40
            c.t(x + 40, y + 88, str(v), 150, ACCT if col == ACCT else INK, 700, 'lm'); w = c.d.textlength(str(v), font=font('i', 150, 700)); c.t(x + 40 + w + 35, y + 96, l, 84, INK2, 500, 'lm'); y += 200
        y += 75
    c.foot(y, ['Each pair has its own scale, from zero. 38 is program numbers, a few are twins.', 'Names only. Another program is for marriage and fatherhood, 3 notices for fathers.', 'Sources: USAspending.gov, Grants.gov, NIH RePORTER, our count.']); c.save('CARD_2.png')
card1(); card2()
