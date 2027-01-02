#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, SERIES_ONE, SERIES_ALL, P8, HE25, OLD25, REAL
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, SOFT, GREY = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#f1dcd2', '#8d877a'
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
    def line(s, pts, col, r=15):
        s.d.line(pts, fill=col, width=24, joint='curve')
        for x, y in pts: s.d.ellipse([x - r, y - r, x + r, y + r], fill=col)
    def dot(s, x, y, col): s.d.ellipse([x - 36, y - 36, x + 36, y + 36], fill=col)
    def save(s, n): assert s.h <= 1.25 * W, s.h; s.i.save(f'{ROOT}/{n}', optimize=True)
def card1():
    c = Card(3750)
    c.head('United States, 1950 to 2025', ['Homes went from two years of', "a young man's income to six"], ['What the typical home was worth, in years of the', 'middle income of men aged 25 to 34'])
    x0, x1, y0, y1 = 280, 2750, 2990, 1400; X = lambda y: x0 + (y - 1950) * (x1 - x0) / 75; Y = lambda p: y0 - p * (y0 - y1) / 7
    for p in (0, 2, 4, 6): c.d.rectangle([x0, Y(p) - 2, x1, Y(p) + 1], fill=LINE); c.t(x0 - 30, Y(p), str(p), 78, MUTE, 400, 'rm')
    one = [(X(y), Y(p)) for y, p in SERIES_ONE.items()]; al = [(X(y), Y(p)) for y, p in SERIES_ALL.items()]
    c.d.polygon([(x0, y0)] + one + [(X(2000), y0)], fill=SOFT); c.d.polygon([(X(2000), y0)] + al + [(x1, y0)], fill=SOFT)
    c.line(one, ACC); c.line(al, ACC)
    c.dot(X(1970), Y(SERIES_ONE[1970]), ACCT); c.dot(X(2025), Y(SERIES_ALL[2025]), ACCT)
    c.t(X(1970), y0 - 175, f'{SERIES_ONE[1970]:.1f}', 250, INK, 700, 'ms'); c.t(X(1970), y0 - 55, 'years in 1970', 92, INK2, 600, 'ms')
    c.t(R, Y(SERIES_ALL[2025]) - 195, f'{SERIES_ALL[2025]:.1f}', 250, ACCT, 700, 'rs'); c.t(R, Y(SERIES_ALL[2025]) - 80, 'years in 2025', 92, INK2, 600, 'rs')
    c.d.rectangle([X(2000) - 3, Y(SERIES_ALL[2000]), X(2000) + 3, y0], fill=INK2)
    for i, (l, z, w, k) in enumerate((('From 2000', 92, 700, INK), ('condos and mobile', 84, 600, INK2), ('homes count too', 84, 600, INK2))): c.t(X(2000) + 35, Y(1.25) + 100 * i, l, z, k, w, 'ls')
    for y in (1950, 1970, 1990, 2000, 2010, 2025): b = y in (1970, 2025); c.t(X(y), y0 + 35, str(y), 84, INK if b else MUTE, 700 if b else 400, 'ma')
    c.foot(3165, ['Value as owners state it. Every census since 1950, every yearly survey since 2005.', 'In 2000 it was 4.0 for single houses and 3.7 for all homes. Before tax, no interest.', 'Source: U.S. Census Bureau, home values and table P-8. 2020 is missing.']); c.save('CARD.png')
def card2():
    c = Card(3750)
    c.head('United States, 1970 to 2025', ["Old men's income doubled.", "Young men's stood still."], ['Middle income of men, before tax, in dollars of 2025'])
    x0, x1, y0, y1 = 430, 2750, 2990, 1200; X = lambda y: x0 + (y - 1970) * (x1 - x0) / 55; Y = lambda p: y0 - p * (y0 - y1) / 70000
    for p in (0, 20000, 40000, 60000): c.d.rectangle([x0, Y(p) - 2, x1, Y(p) + 1], fill=LINE); c.t(x0 - 30, Y(p), f'${p // 1000},000' if p else '$0', 78, MUTE, 400, 'rm')
    for k, col in ((HE25, GREY), (OLD25, ACC)): c.line([(X(y), Y(P8[y][k])) for y in REAL], col, 12)
    for y in (1970, 2025): c.dot(X(y), Y(P8[y][HE25]), INK); c.dot(X(y), Y(P8[y][OLD25]), ACCT)
    c.t(X(1998), Y(66800), 'Men 25 to 34', 104, INK, 700, 'ms'); c.t(X(1998), Y(62500), '$57,180 to $57,600', 92, INK2, 600, 'ms')
    c.t(X(2002), Y(26400), 'Men 65 and older', 104, ACCT, 700, 'ms'); c.t(X(2002), Y(22100), '$21,310 to $44,720', 92, INK2, 600, 'ms')
    for y in (1970, 1980, 1990, 2000, 2010, 2025): b = y in (1970, 2025); c.t(X(y), y0 + 35, str(y), 84, INK if b else MUTE, 700 if b else 400, 'ma')
    c.foot(3165, ['Men who had income. Young men had their best year in 1973, $61,110,', 'and their worst in 2011, $44,960. The survey asks about income in new ways since 2013.', "Source: U.S. Census Bureau, table P-8, with the Bureau's price indexes."]); c.save('CARD_2.png')
card1(); card2()
