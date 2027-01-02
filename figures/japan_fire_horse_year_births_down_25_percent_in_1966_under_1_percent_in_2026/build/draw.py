#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, B, M, YEARS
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
J = M[False, 'January to October']
def grid(c, x0, x1, Y, labels=True):
    for v in (0, 500000, 1000000, 1500000, 2000000):
        c.d.rectangle([x0, Y(v) - 2, x1, Y(v) + 1], fill=LINE)
        if labels: c.t(x0 - 28, Y(v), f'{v / 1e6:g}{"M" if v else ""}', 78, MUTE, 400, 'rm')
def card():
    c = Card(3750); c.head('Japan, Year of the Fire Horse', ["Japan's cursed year came back,", 'and births barely moved'], ['An old superstition warns against girls born in', 'the Fire Horse year: 1966, and again 2026'])
    y0, y1 = 2960, 1290; Y = lambda v: y0 - v * (y0 - y1) / 2.1e6; x0, x1 = 330, 2010; ys = list(range(1955, 1976)); s = (x1 - x0) / len(ys); grid(c, x0, x1, Y); grid(c, 2200, R, Y, False)
    for i, y in enumerate(ys): a = x0 + i * s; c.d.rectangle([a + 7, Y(B[y]), a + s - 7, y0], fill=ACCT if y == 1966 else GREY)
    X = lambda y: x0 + (y - 1955 + .5) * s
    for y in (1955, 1966, 1975): e = y == 1966; c.t(X(y), y0 + 32, str(y), 92 if e else 78, ACCT if e else MUTE, 700 if e else 400, 'ma')
    c.t(X(1966), 1215, '-25%'.replace('-', '\u2212'), 230, ACCT, 700, 'ms'); c.t(X(1966), 1245, 'against 1965', 78, INK2, 600, 'ma')
    w = 270
    for k, (x, v, yr) in enumerate(((2225, J[0], '2025'), (2560, J[1], '2026'))):
        c.d.rectangle([x, Y(v), x + w, y0], fill=ACCT if k else GREY); c.t(x + w / 2, y0 + 32, yr, 92 if k else 78, ACCT if k else MUTE, 700 if k else 400, 'ma')
        c.d.rectangle([x - 20, Y(v) - 105, x + w + 20, Y(v) - 20], fill=PAPER); c.t(x + w / 2, Y(v) - 28, f'{v:,}', 76, INK, 600, 'ms')
    c.d.rectangle([2200, 2020, R, 2385], fill=PAPER); c.t(2532, 2215, f'\u2212{abs(100 * J[1] / J[0] - 100):.1f}%', 212, ACCT, 700, 'ms'); c.t(2532, 2250, 'January to October', 72, INK2, 600, 'ma')
    c.t((x0 + x1) / 2, y0 + 150, 'births in each full year', 76, INK2, 500, 'ma'); c.t(2532, y0 + 150, 'ten months only', 76, INK2, 500, 'ma')
    c.foot(3235, ['2025 and 2026: early count, also with foreigners and births abroad.', '1955 to 1972 without Okinawa. Source: Health Ministry of Japan,', 'final figures for 2025 and early report of December 22, 2026.']); c.save('CARD.png')
def card_2():
    c = Card(3750); c.head('Births in Japan, 1955 to 2025', ['Every year since 1987 has had', 'fewer babies than the cursed one'], ['1966 was the Year of the Fire Horse, when an old', 'superstition warned against having girls'])
    y0, y1 = 2960, 1230; Y = lambda v: y0 - v * (y0 - y1) / 2.2e6; x0, x1 = 330, R; s = (x1 - x0) / len(YEARS); grid(c, x0, x1, Y); X = lambda y: x0 + (y - 1955 + .5) * s
    for y in YEARS: c.d.rectangle([X(y) - s / 2 + 4, Y(B[y]), X(y) + s / 2 - 4, y0], fill=ACCT if y == 1966 else SOFT if B[y] < B[1966] else GREY)
    h = Y(B[1966]); x = X(1966) + s / 2
    while x < x1: c.d.rectangle([x, h - 4, min(x + 34, x1), h + 4], fill=ACCT); x += 58
    c.d.rectangle([1640, 1330, R, 1800], fill=PAPER); c.t(R, 1560, f'{B[1966]:,}', 220, ACCT, 700, 'rs'); c.t(R, 1600, 'babies in the cursed year, 1966', 84, INK2, 600, 'ra')
    b = c.t(R, 2022, 'in 2025', 84, INK2, 600, 'rs'); c.t(b[0] - 24, 2022, f'{B[2025]:,}', 124, INK, 700, 'rs')
    for y in (1955, 1966, 1987, 2025): e = y == 1966; c.t(X(y) if y != 2025 else R, y0 + 35, str(y), 84, ACCT if e else MUTE, 700 if e else 400, 'ma' if y != 2025 else 'ra')
    c.foot(3135, ['Final figures, Japanese births in Japan, without Okinawa until 1972.', 'Source: Health Ministry of Japan, vital statistics 2025, table 2.']); c.save('CARD_2.png')
card(); card_2()
