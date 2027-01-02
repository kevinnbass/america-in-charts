#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, BAPT, FUN, CHURCHES
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, SOFT, GREY = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#e9b9a5', '#bdb7aa'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s, h): s.i = Image.new('RGB', (W, h), PAPER); s.d = ImageDraw.Draw(s.i); s.h = h
    def t(s, x, y, txt, size, col=INK, wt=400, a='la', k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col, anchor=a); b = s.d.textbbox((x, y), txt, font=f, anchor=a); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= s.h, ('runs out', txt, b); return b
    def head(s, kick, title, sub=()):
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
YEARS = sorted(BAPT)
def label(c, x, y, num, words, size, col, a='ls'):
    """a number with its words under it, on a patch of paper so that no grid line runs through it"""
    f = c.d.textbbox((x, y), num, font=font('i', size, 700), anchor=a); g = c.d.textbbox((x, y + 112), words, font=font('i', 88, 600), anchor=a)
    c.d.rectangle([min(f[0], g[0]) - 14, f[1] - 14, max(f[2], g[2]) + 14, g[3] + 10], fill=PAPER); c.t(x, y, num, size, col, 700, a); c.t(x, y + 112, words, 88, INK2, 600, a)
def dot(c, x, y, r, col): c.d.ellipse([x - r, y - r, x + r, y + r], fill=col)
def card():
    c = Card(3750); c.head('Catholic Church in Germany, 1953 to 2025', ["Germany's Catholics: almost two", 'funerals for every baptism'], ['In 1964 it was almost two baptisms for every funeral.'])
    x0, x1, y0, y1, top = 330, 2095, 3010, 1010, 540000
    X = lambda y: x0 + (y - YEARS[0]) * (x1 - x0) / (YEARS[-1] - YEARS[0]); Y = lambda v: y0 - v * (y0 - y1) / top
    for k in range(6): c.d.rectangle([x0, Y(k * 1e5) - 2, x1, Y(k * 1e5) + 1], fill=LINE); c.t(x0 - 30, Y(k * 1e5), f'{k}00K' if k else '0', 78, MUTE, 400, 'rm')
    for y in (1964, 1980, 2000, 2025): e = y in (1964, 2025); c.t(X(y), y0 + 35, str(y), 84, INK if e else MUTE, 700 if e else 400, 'ma')
    for d, col in ((FUN, INK2), (BAPT, ACC)): c.d.line([(X(y), Y(d[y])) for y in YEARS], fill=col, width=26, joint='curve')
    for d, col in ((FUN, INK), (BAPT, ACCT)):
        for y in (1964, 2025): dot(c, X(y), Y(d[y]), 36, col)
    label(c, X(1964) + 210, Y(BAPT[1964]) + 60, f'{BAPT[1964]:,}', 'baptisms in 1964', 190, ACCT); label(c, X(1964) - 110, Y(FUN[1964]) + 260, f'{FUN[1964]:,}', 'funerals in 1964', 150, INK)
    label(c, X(2025) + 65, Y(FUN[2025]) + 10, f'{FUN[2025]:,}', 'funerals in 2025', 150, INK); label(c, X(2025) + 65, Y(BAPT[2025]) + 40, f'{BAPT[2025]:,}', 'baptisms in 2025', 150, ACCT)
    c.foot(3185, ['Before 1990 without East Germany. Since 1990 baptisms of all ages.', "Sources: German Bishops' Conference, July 2026; fowid, August 2025."]); c.save('CARD.png')
def card_2():
    c = Card(3750); y = c.head('Four churches, newest year', ['In three of these four churches,', 'funerals outnumber baptisms'], ['Funerals for every 100 baptisms, all ages']) + 90
    x0, full = L, 2200; w = lambda v: v * full / 200
    for i, (name, year, b, f) in enumerate(CHURCHES):
        v = 100 * f / b; c.t(x0, y, f'{name}, {year}', 96, INK, 650); more = f > b
        c.d.rectangle([x0, y + 135, x0 + w(v), y + 335], fill=ACC if more else GREY); c.t(x0 + w(v) + 45, y + 235, f'{v:.0f}', 190, ACCT if more else INK2, 700, 'lm')
        c.t(x0 + 40 if more else x0 + w(v) + 330, y + 235, f'{f:,} funerals, {b:,} baptisms', 74, '#ffffff' if more else INK2, 600, 'lm'); y += 455
    c.foot(y + 20, ['At 100, a church holds one funeral for each baptism.', 'Sources: Evangelical Church in Germany; German Bishops\' Conference;', 'Church of England; CARA at Georgetown University.']); c.save('CARD_2.png')
card(); card_2()
