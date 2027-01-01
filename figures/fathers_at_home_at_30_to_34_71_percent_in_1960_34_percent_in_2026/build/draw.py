#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, YEARS, count, share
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
    def save(s, n): assert s.h <= 1.25 * W, s.h; s.i.save(f'{ROOT}/{n}', optimize=True)
def card1():
    m = {y: share(y) for y in YEARS}; c = Card(3750)
    c.head('United States, men aged 30 to 34', ['Young dads at home:', '71% in 1960, 34% in 2026'], ['Share of men aged 30 to 34 who live with a child of their own'])
    x0, x1, y0, y1 = 280, 2750, 3060, 1180; X = lambda y: x0 + (y - 1960) * (x1 - x0) / 66; Y = lambda p: y0 - p * (y0 - y1) / 80
    for p in (0, 20, 40, 60, 80): c.d.rectangle([x0, Y(p) - 2, x1, Y(p) + 1], fill=LINE); c.t(x0 - 30, Y(p), f'{p}%', 78, MUTE, 400, 'rm')
    pts = [(X(y), Y(p)) for y, p in m.items()]; c.d.polygon([(x0, y0)] + pts + [(x1, y0)], fill=SOFT); c.d.line(pts, fill=ACC, width=24, joint='curve')
    for y in YEARS: r = 24 if y < 2007 else 15; c.d.ellipse([X(y) - r, Y(m[y]) - r, X(y) + r, Y(m[y]) + r], fill=ACC)
    for y in (1960, 2026): x, z = X(y), Y(m[y]); c.d.ellipse([x - 36, z - 36, x + 36, z + 36], fill=ACCT)
    for y in (1960, 1980, 2007, 2026): b = y in (1960, 2026); c.t(X(y), y0 + 35, str(y), 84, INK if b else MUTE, 700 if b else 400, 'ma')
    c.t(X(1960) + 60, Y(45), f'{m[1960]:.0f}%', 250, INK, 700, 'ls'); c.t(X(1960) + 70, Y(45) + 110, 'in 1960', 92, INK2, 600, 'ls')
    c.t(X(2026) + 50, Y(66.5), f'{m[2026]:.0f}%', 250, ACCT, 700, 'rs'); c.t(X(2026) + 40, Y(66.5) + 110, 'in 2026', 92, INK2, 600, 'rs')
    c.foot(3235, ['1960 to 2000 every ten years, then every year since 2007.', 'Dads who live apart from their child are not in it. Source: Census Bureau.']); c.save('CARD.png')
def card2():
    c = Card(3750); y = c.head('United States, men aged 30 to 34', ['Almost twice the young men,', 'fewer dads at home'], ['Each dot is 100,000 men aged 30 to 34. The dark ones', 'live with a child of their own.']); y += 60; n = 20; s = (R - L) / n; r = 53
    for yr in (1960, 2026):
        a, f = count(yr); k, g = round(a / 1e5), round(f / 1e5); b = yr == 2026
        c.t(L, y, str(yr), 150, ACCT if b else INK, 700); c.t(R, y + 48, f'{a / 1e6:.1f} million men, {f / 1e6:.1f} million with their child', 84, INK2, 600, 'ra'); y += 225
        for i in range(k): x, z = L + s * (i % n + .5), y + s * (i // n + .5); c.d.ellipse([x - r, z - r, x + r, z + r], fill=ACCT if i < g else '#dfd9cc')
        y += s * ((k + n - 1) // n) + 85
    c.foot(int(y), ['Dads who live apart from their child are among the light dots.', 'Source: Census Bureau, census of 1960 and survey of March 2026.']); c.save('CARD_2.png')
card1(); card2()
