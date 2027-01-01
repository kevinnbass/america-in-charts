#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, YEARS, either, partner, spouse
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
def plot(c, y0, y1, top):
    """axes from zero, with a thin line where the way of counting partners changed"""
    x0, x1 = 280, 2750; X = lambda y: x0 + (y - 1967) * (x1 - x0) / 56; Y = lambda p: y0 - float(p) * (y0 - y1) / top
    for p in range(0, top + 1, 20): c.d.rectangle([x0, Y(p) - 2, x1, Y(p) + 1], fill=LINE); c.t(x0 - 30, Y(p), f'{p}%', 78, MUTE, 400, 'rm')
    for y in (1967, 1980, 1996, 2007, 2023): b = y in (1967, 2023); c.t(X(y), y0 + 35, str(y), 84, INK if b else MUTE, 700 if b else 400, 'ma')
    return X, Y
def curve(c, X, Y, f, col, mark):
    pts = [(X(y), Y(f(y))) for y in YEARS]; c.d.line(pts, fill=col, width=24, joint='curve')
    for i, (x, y) in enumerate(pts): r = 36 if i in (0, len(pts) - 1) else 12; c.d.ellipse([x - r, y - r, x + r, y + r], fill=mark if r == 36 else col)
def label(c, x, y, num, words, size, col, a='ls', clear=False):
    if clear: b = c.d.textbbox((x + (8 if a == 'ls' else -8), y + 110), words, font=font('i', 92, 600), anchor=a); c.d.rectangle([b[0] - 14, b[1] - 6, b[2] + 14, b[3] + 6], fill=PAPER)
    c.t(x, y, num, size, col, 700, a); c.t(x + (8 if a == 'ls' else -8), y + 110, words, 92, INK2, 600, a)
KICK = 'United States, men aged 25 to 34'
HOW = 'How partners are counted changed in 1996 and 2007 (thin lines).'
SRC = 'Source: Census Bureau, table AD-3, November 2024.'
def card1():
    c = Card(3750); c.head(KICK, ['Young men living as a couple:', '83% in 1967, 50% in 2023'], ['Share of men aged 25 to 34 who live with', 'a spouse or an unmarried partner'])
    X, Y = plot(c, 2960, 1180, 100); c.d.polygon([(X(1967), Y(0))] + [(X(y), Y(either(y))) for y in YEARS] + [(X(2023), Y(0))], fill=SOFT)
    for y in (1996, 2007): c.d.rectangle([X(y) - 3, Y(either(y)), X(y) + 2, Y(0)], fill=GREY)
    curve(c, X, Y, either, ACC, ACCT)
    label(c, X(1967) + 60, Y(47), f'{either(1967):.0f}%', 'in 1967', 250, INK); label(c, X(2023) - 60, Y(21), f'{either(2023):.0f}%', 'in 2023', 250, ACCT, 'rs')
    c.foot(3135, ['Estimates from a yearly survey. The table ends in 2023. Lowest: 48% in 2020.', HOW, SRC]); c.save('CARD.png')
def card2():
    c = Card(3750); c.head(KICK, ['Marriage fell 48 points.', 'Living together made up 15.'], ['Share of men aged 25 to 34 who live with a spouse,', 'and share who live with an unmarried partner'])
    X, Y = plot(c, 2960, 1060, 90)
    for y in (1996, 2007): c.d.rectangle([X(y) - 3, Y(spouse(y)), X(y) + 2, Y(0)], fill=GREY)
    curve(c, X, Y, spouse, INK2, INK); curve(c, X, Y, partner, ACC, ACCT)
    label(c, X(1967) + 60, Y(58), f'{spouse(1967):.0f}%', 'with a spouse', 190, INK); label(c, X(2023) + 30, Y(51), f'{spouse(2023):.0f}%', 'with a spouse', 190, INK, 'rs')
    label(c, X(1967) + 60, Y(12.5), f'{partner(1967)}%', 'with a partner', 150, ACCT); label(c, X(2023) + 30, Y(25), f'{partner(2023):.0f}%', 'with a partner', 150, ACCT, 'rs', True)
    c.foot(3135, ['Estimates from a yearly survey. The table ends in 2023.', HOW, SRC]); c.save('CARD_2.png')
card1(); card2()
