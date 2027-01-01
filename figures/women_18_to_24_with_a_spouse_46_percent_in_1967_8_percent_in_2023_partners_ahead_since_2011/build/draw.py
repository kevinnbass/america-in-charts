#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import OLDER, ROOT, YEARS, YOUNG, partner, spouse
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
def plot(c, y0, y1, top, step):
    """axes from zero"""
    x0, x1 = 280, 2750; X = lambda y: x0 + (y - 1967) * (x1 - x0) / 56; Y = lambda p: y0 - float(p) * (y0 - y1) / top
    for p in range(0, top + 1, step): c.d.rectangle([x0, Y(p) - 2, x1, Y(p) + 1], fill=LINE); c.t(x0 - 30, Y(p), f'{p}%', 78, MUTE, 400, 'rm')
    return X, Y
def years(c, X, y0, marks, bold):
    for y in marks: b = y in bold; c.t(X(y), y0 + 35, str(y), 84, INK if b else MUTE, 700 if b else 400, 'ma')
def curve(c, X, Y, f, col, mark):
    pts = [(X(y), Y(f(y))) for y in YEARS]; c.d.line(pts, fill=col, width=24, joint='curve')
    for i, (x, y) in enumerate(pts): r = 36 if i in (0, len(pts) - 1) else 12; c.d.ellipse([x - r, y - r, x + r, y + r], fill=mark if r == 36 else col)
def label(c, x, y, num, words, size, col, a='ls', small=92):
    c.t(x, y, num, size, col, 700, a); c.t(x + (8 if a == 'ls' else -8), y + 110, words, small, INK2, 600, a)
HOW = 'How partners are counted changed in 1996 and 2007 (thin lines).'
SRC = 'Source: Census Bureau, table AD-3, November 2024.'
def card1():
    c = Card(3750); c.head('United States, women aged 18 to 24', ['Young women: live-in partners', 'passed husbands in 2011'], ['Share of women aged 18 to 24 who live with a spouse,', 'and share who live with an unmarried partner'])
    X, Y = plot(c, 2960, 1100, 50, 10)
    for y in (1996, 2007): c.d.rectangle([X(y) - 3, Y(spouse(y)), X(y) + 2, Y(0)], fill=GREY)
    m = (Y(spouse(2011)) + Y(partner(2011))) / 2; c.d.rectangle([X(2011) - 4, Y(25.2), X(2011) + 4, m - 60], fill=INK)
    curve(c, X, Y, spouse, INK2, INK); curve(c, X, Y, partner, ACC, ACCT)
    c.d.ellipse([X(2011) - 62, m - 62, X(2011) + 62, m + 62], outline=INK, width=10)
    c.t(X(2011), Y(31), '2011', 150, INK, 700, 'ms'); c.t(X(2011), Y(31) + 105, 'partners pass husbands', 84, INK2, 600, 'ms')
    label(c, X(1979), Y(42), f'{spouse(1967):.0f}%', 'with a husband in 1967', 220, INK); label(c, X(1967) + 60, Y(14.2), '0%', 'with a partner', 170, ACCT)
    label(c, R, Y(18), f'{partner(2023):.0f}%', 'with a partner', 190, ACCT, 'rs', 84); label(c, R, Y(3.4), f'{spouse(2023):.0f}%', 'with a spouse', 150, INK, 'rs', 84)
    years(c, X, 2960, (1967, 1980, 1996, 2007, 2023), (1967, 2023))
    c.foot(3135, ['Most women this age live with neither: 54% in 1967, 81% in 2023. Survey estimates;', 'the 1967 partners round to zero. Partners were counted in new ways from 1996', 'and 2007 (thin lines). Source: Census Bureau, table AD-3, November 2024.']); c.save('CARD.png')
def card2():
    s = lambda y: spouse(y, OLDER); p = lambda y: partner(y, OLDER); c = Card(3750); c.head('United States, women aged 25 to 34', ['At 25 to 34, spouses still led', 'in 2023: 43% to 16%'], ['Share of women aged 25 to 34 who live with a spouse,', 'and share who live with an unmarried partner'])
    X, Y = plot(c, 2960, 1080, 90, 20)
    for y in (1996, 2007): c.d.rectangle([X(y) - 3, Y(s(y)), X(y) + 2, Y(0)], fill=GREY)
    curve(c, X, Y, s, INK2, INK); curve(c, X, Y, p, ACC, ACCT)
    label(c, X(1967) + 60, Y(60.5), f'{s(1967):.0f}%', 'with a husband', 190, INK); label(c, X(2023) + 40, Y(57), f'{s(2023):.0f}%', 'with a spouse', 190, INK, 'rs')
    label(c, X(1967) + 60, Y(11), f'{p(1967)}%', 'with a partner', 150, ACCT); label(c, X(2023) + 40, Y(27.5), f'{p(2023):.0f}%', 'with a partner', 170, ACCT, 'rs')
    years(c, X, 2960, (1967, 1980, 1996, 2007, 2023), (1967, 2023))
    c.foot(3135, ['Estimates from a yearly survey. The table ends in 2023.', HOW, SRC]); c.save('CARD_2.png')
card1(); card2()
