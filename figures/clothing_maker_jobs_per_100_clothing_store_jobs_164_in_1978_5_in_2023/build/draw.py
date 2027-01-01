#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, YEARS, MAKERS, STORES, PER100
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
def label(c, x, y, num, words, size, col, a='ls', bg=PAPER):
    """a number with its words under it, on a patch so that no grid line runs through it"""
    f = c.d.textbbox((x, y), num, font=font('i', size, 700), anchor=a); g = c.d.textbbox((x, y + 118), words, font=font('i', 92, 600), anchor=a)
    if bg: c.d.rectangle([min(f[0], g[0]) - 14, f[1] - 14, max(f[2], g[2]) + 14, g[3] + 10], fill=bg)
    c.t(x, y, num, size, col, 700, a); c.t(x, y + 118, words, 92, INK2, 600, a)
def plot(c, y0, y1, top, ticks, x1=2790):
    x0 = 330; X = lambda y: x0 + (y - YEARS[0]) * (x1 - x0) / (YEARS[-1] - YEARS[0]); Y = lambda v: y0 - v * (y0 - y1) / top
    for v, w in ticks: c.d.rectangle([x0, Y(v) - 2, x1, Y(v) + 1], fill=LINE); c.t(x0 - 30, Y(v), w, 78, MUTE, 400, 'rm')
    for y in (1978, 1990, 2000, 2010, 2023): e = y in (1978, 2023); c.t(X(y), y0 + 35, str(y), 84, INK if e else MUTE, 700 if e else 400, 'ma')
    return X, Y
def dot(c, x, y, r, col): c.d.ellipse([x - r, y - r, x + r, y + r], fill=col)
def card():
    c = Card(3750); c.head('United States, 1978 to 2023', ['Clothing makers fell from 164 jobs', 'per 100 store jobs to 5'], ['Jobs at clothing makers for every 100 jobs in clothing stores'])
    X, Y = plot(c, 2960, 1180, 175, [(0, '0'), (50, '50'), (100, '100'), (150, '150')]); pts = [(X(y), Y(PER100[y])) for y in YEARS]
    c.d.polygon([(X(1978), Y(0))] + pts + [(X(2023), Y(0))], fill='#f1dcd2')
    for k in range(int(X(1978)), int(X(2023)), 44): c.d.rectangle([k, Y(100) - 3, k + 24, Y(100) + 3], fill=INK2)
    c.t(X(1992), Y(100) - 145, 'From 1990 on, the', 92, INK, 700, 'ls'); c.t(X(1992), Y(100) - 35, 'stores have more jobs', 92, INK, 700, 'ls')
    c.d.line(pts, fill=ACC, width=24, joint='curve')
    for i, p in enumerate(pts): e = i in (0, len(pts) - 1); dot(c, *p, 36 if e else 14, ACCT if e else ACC)
    label(c, X(1978) + 60, Y(58), f'{PER100[1978]:.0f}', 'in 1978', 250, INK, bg=None); label(c, X(2023), Y(28), f'{PER100[2023]:.0f}', 'in 2023', 250, ACCT, 'rs')
    c.foot(3135, ['Everyone on the payroll in March. Shoe, department and online stores', "aren't counted. The Labor Department's count gives about 10 for 2023.", 'Source: Census Bureau, September 2025.']); c.save('CARD.png')
def card_2():
    c = Card(3750); c.head('United States, 1978 to 2023', ['Clothing makers lost 1.17 million jobs.', 'Clothing stores added 452,000'], ['Jobs in March of each year, everyone on the payroll'])
    X, Y = plot(c, 2960, 1130, 1.5e6, [(0, '0'), (5e5, '0.5M'), (1e6, '1M'), (1.5e6, '1.5M')], 2130)
    for d, col, mark in ((STORES, INK2, INK), (MAKERS, ACC, ACCT)):
        pts = [(X(y), Y(d[y])) for y in YEARS]; c.d.line(pts, fill=col, width=24, joint='curve')
        for i, p in enumerate(pts): e = i in (0, len(pts) - 1); dot(c, *p, 36 if e else 14, mark if e else col)
    label(c, X(2023) + 65, Y(STORES[2023]) + 50, f'{STORES[2023]:,}', 'in the stores', 150, INK); label(c, X(2023) + 65, Y(MAKERS[2023]) - 70, f'{MAKERS[2023]:,}', 'at the makers', 158, ACCT)
    label(c, X(1978) + 50, Y(1.435e6), f'{MAKERS[1978]:,}', 'at the makers', 140, ACCT); label(c, X(1978) + 50, Y(5.9e5), f'{STORES[1978]:,}', 'in the stores', 140, INK)
    c.foot(3135, ['Gains and losses are the difference between 1978 and 2023. Store jobs', 'peaked in 2017. Source: Census Bureau, September 2025.']); c.save('CARD_2.png')
card(); card_2()
