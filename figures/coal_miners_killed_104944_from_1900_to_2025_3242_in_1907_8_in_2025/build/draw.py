#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, YEARS, KILLED, PER10K
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20'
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
    def foot(s, y, src):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 40
        for l in src: s.t(L, y, l, 70, MUTE); y += 90
        s.i = s.i.crop((0, 0, W, y + 40)); s.h = y + 40
    def save(s, n): assert s.h <= 1.25 * W, s.h; s.i.save(f'{ROOT}/{n}', optimize=True)
def label(c, x, y, num, words, size, col, a='ls'):
    """a number with its words under it, on a patch of paper so that no grid line runs through it"""
    f = c.d.textbbox((x, y), num, font=font('i', size, 700), anchor=a); g = c.d.textbbox((x, y + 118), words, font=font('i', 92, 600), anchor=a)
    c.d.rectangle([min(f[0], g[0]) - 14, f[1] - 14, max(f[2], g[2]) + 14, g[3] + 10], fill=PAPER); c.t(x, y, num, size, col, 700, a); c.t(x, y + 118, words, 92, INK2, 600, a)
def plot(c, data, top, step, y0=2960, y1=1130):
    x0, x1 = 360, 2790; X = lambda y: x0 + (y - YEARS[0]) * (x1 - x0) / (YEARS[-1] - YEARS[0]); Y = lambda v: y0 - v * (y0 - y1) / top
    for k in range(round(top / step) + 1): c.d.rectangle([x0, Y(k * step) - 2, x1, Y(k * step) + 1], fill=LINE); c.t(x0 - 30, Y(k * step), f'{k * step:,}', 78, MUTE, 400, 'rm')
    for y in (1900, 1925, 1950, 1975, 2000, 2025): e = y in (1900, 2025); c.t(X(y), y0 + 35, str(y), 84, INK if e else MUTE, 700 if e else 400, 'ma')
    p = [(X(y), Y(data[y])) for y in YEARS]; c.d.polygon([(X(1900), y0)] + p + [(X(2025), y0)], fill='#f1dcd2'); c.d.line(p, fill=ACC, width=20, joint='curve')
    for y in (1907, 2025): x, v = X(y), Y(data[y]); c.d.ellipse([x - 36, v - 36, x + 36, v + 36], fill=ACCT)
    return X, Y
def law(c, X, Y, v):
    """the year of the law: a dashed line with its words beside it"""
    x = X(1970)
    for y in range(int(Y(v)), 2955, 44): c.d.rectangle([x - 4, y, x + 3, min(y + 24, 2958)], fill=INK2)
    c.d.rectangle([x + 30, Y(v) - 10, x + 1120, Y(v) + 215], fill=PAPER); c.t(x + 40, Y(v), 'End of 1969: a law orders', 76, INK2, 600); c.t(x + 40, Y(v) + 100, '4 inspections a year', 76, INK2, 600)
def card():
    c = Card(3750); c.head('American coal mines, 1900 to 2025', ["America's coal killed a full", 'football stadium of miners'], ['Miners killed each year. Together: 104,944, as many as', 'Ohio Stadium had seats in 2014'])
    X, Y = plot(c, KILLED, 3500, 500); label(c, X(1907) + 75, Y(3242) + 75, f'{KILLED[1907]:,}', 'killed in 1907', 250, ACCT); label(c, X(2025) + 20, Y(340), f'{KILLED[2025]}', 'killed in 2025', 250, ACCT, 'rs')
    c.foot(3135, ["Federal count of deaths at coal mines. It doesn't give men and women apart.", 'Sources: Mine Safety and Health Administration; Ohio State Athletics, 2014.']); c.save('CARD.png')
def card_2():
    c = Card(3750); c.head('American coal mines, 1900 to 2025', ['1907: 1 coal miner in 210 was killed.', '2025: 1 in 7,781.'], ['Killed in each year for every 10,000 miners'])
    X, Y = plot(c, PER10K, 50, 10); label(c, X(1907) + 75, Y(PER10K[1907]) + 75, '1 in 210', 'killed in 1907', 230, ACCT); law(c, X, Y, 27); label(c, X(2025) + 20, Y(12), '1 in 7,781', 'killed in 2025', 230, ACCT, 'rs')
    c.foot(3135, ['Since 1973 the count of miners also holds office workers.', 'Source: Mine Safety and Health Administration.']); c.save('CARD_2.png')
card(); card_2()
