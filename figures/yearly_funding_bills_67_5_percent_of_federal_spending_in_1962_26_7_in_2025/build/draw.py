#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, YEARS, health, kinds, yearly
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
def dot(c, x, y, r, col): c.d.ellipse([x - r, y - r, x + r, y + r], fill=col)
def label(c, x, y, num, words, size, col, a='ls'):
    """a number with its words under it, on a patch of paper so that no grid line runs through it"""
    f = c.d.textbbox((x, y), num, font=font('i', size, 700), anchor=a); g = [c.d.textbbox((x, y + 112 + 98 * i), w, font=font('i', 84, 600), anchor=a) for i, w in enumerate(words)]
    c.d.rectangle([min([f[0]] + [q[0] for q in g]) - 14, f[1] - 14, max([f[2]] + [q[2] for q in g]) + 14, g[-1][3] + 10], fill=PAPER); c.t(x, y, num, size, col, 700, a)
    for i, w in enumerate(words): c.t(x, y + 112 + 98 * i, w, 84, INK2, 600, a)
def card():
    c = Card(3750); c.head('U.S. federal spending, fiscal years 1962 to 2025', ['Yearly funding bills fell from 67.5%', 'of federal spending to 26.7%'], ['Share of all federal spending in each year'])
    x0, x1, y0, y1, a, z = 300, 2190, 2960, 940, YEARS[0], YEARS[-1]; X = lambda y: x0 + (y - a) * (x1 - x0) / (z - a); Y = lambda p: y0 - p * (y0 - y1) / 80
    for p in (0, 20, 40, 60, 80): c.d.rectangle([x0, Y(p) - 2, x1, Y(p) + 1], fill=LINE); c.t(x0 - 30, Y(p), f'{p}%', 78, MUTE, 400, 'rm')
    for y in (a, 1980, 2000, z): e = y in (a, z); c.t(X(y), y0 + 35, str(y), 84, INK if e else MUTE, 700 if e else 400, 'ma')
    for f, col, mark in ((health, INK2, INK), (yearly, ACC, ACCT)):
        pts = [(X(y), Y(f(y))) for y in YEARS]; c.d.line(pts, fill=col, width=24, joint='curve')
        for i, p in enumerate(pts): e = i in (0, len(pts) - 1); dot(c, *p, 36 if e else 12, mark if e else col)
    label(c, X(1979), Y(63.5), f'{yearly(a)}%', ['from yearly funding', 'bills in 1962'], 220, ACCT)
    label(c, X(a) + 8, Y(28), f'{health(a)}%', ['federal health', 'programs in 1962'], 150, INK)
    label(c, x1 + 75, Y(40), f'{health(z)}%', ['federal health', 'programs, 2025'], 170, INK); label(c, x1 + 75, Y(20.5), f'{yearly(z)}%', ['from yearly', 'bills, 2025'], 200, ACCT)
    c.foot(3135, ['The lines overlap: some health money comes out of the yearly bills.', 'Medicare starts in 1966, military health care is counted from 1980.', 'Source: White House budget office (OMB), April 2026, tables 8.3 and 15.1.']); c.save('CARD.png')
def card_2():
    c = Card(3750); y = c.head('U.S. federal spending, fiscal years 1962 and 2025', ['Defense fell from 49.2% of', 'federal spending to 12.7%'], ['That was most of the drop in the yearly funding bills.', 'Share of all federal spending in each of the two years:']) + 60
    k0, k1 = kinds(1962), kinds(2025); x0 = 1130; wide = 1480 / 50
    def group(words):
        nonlocal y; c.t(L, y, words, 78, MUTE, 600); y += 120
    def pair(key, name):
        nonlocal y; c.t(x0 - 45, y + 92, name, 84, INK, 600, 'rm')
        for i, (k, yr, col, ink) in enumerate(((k0, 1962, SOFT, INK2), (k1, 2025, ACCT, ACCT))):
            t = y + i * 94; w = max(k[key] * wide, 4); c.d.rectangle([x0, t, x0 + w, t + 84], fill=col); c.t(x0 + w + 25, t + 42, f'{k[key]}%', 84, ink, 700, 'lm')
            if key == 'defense_yearly_bills': c.t(x0 + w - 25, t + 42, str(yr), 72, INK if i == 0 else PAPER, 600, 'rm')
        y += 236
    group('In the yearly funding bills'); pair('defense_yearly_bills', 'Defense'); pair('other_yearly_bills', 'Everything else'); y += 30
    group('Under other laws'); pair('social_security', 'Social Security'); pair('medicare', 'Medicare'); pair('medicaid', 'Medicaid'); pair('net_interest', 'Net interest'); pair('all_other_laws', 'All other laws')
    c.foot(y + 25, ['Medicare starts in 1966. All other laws: after receipts that are taken off.', 'Source: White House budget office (OMB), April 2026, table 8.3.']); c.save('CARD_2.png')
card(); card_2()
