#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, YEARS, without, survey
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
        for l in sub: s.t(L, y, l, 90, INK2); y += 115
        return y
    def foot(s, y, src):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 40
        for l in src: s.t(L, y, l, 70, MUTE); y += 90
        s.i = s.i.crop((0, 0, W, y + 40)); s.h = y + 40
    def save(s, n): assert s.h <= 1.25 * W, s.h; s.i.save(f'{ROOT}/{n}', optimize=True)
def card1():
    s = {y: without(y) for y in YEARS}; c = Card(3750); c.head('United States, 1963 to 2024', ['1 in 15 young men had', 'no license. Now 1 in 5.'], ["Share of men aged 20 to 24 without a driver's license"])
    x0, x1, y0, y1 = 280, 2750, 3060, 1120; X = lambda y: x0 + (y - 1963) * (x1 - x0) / 61; Y = lambda p: y0 - p * (y0 - y1) / 31
    for p in (0, 10, 20, 30): c.d.rectangle([x0, Y(p) - 2, x1, Y(p) + 1], fill=LINE); c.t(x0 - 30, Y(p), f'{p}%', 78, MUTE, 400, 'rm')
    pts = [(X(y), Y(p)) for y, p in s.items()]; c.d.polygon([(x0, y0)] + pts + [(x1, y0)], fill=SOFT); c.d.line(pts, fill=ACC, width=24, joint='curve')
    for y in (1980, 2024): x, z = X(y), Y(s[y]); c.d.ellipse([x - 36, z - 36, x + 36, z + 36], fill=ACCT)
    for y in (1963, 1980, 2000, 2024): b = y in (1980, 2024); c.t(X(y), y0 + 35, str(y), 84, INK if b else MUTE, 700 if b else 400, 'ma')
    c.d.rectangle([X(1980) - 210, Y(10) - 10, X(1980) + 210, Y(10) + 10], fill=PAPER)
    c.t(X(1980), Y(s[1980]) - 285, f'{s[1980]:.0f}%', 250, INK, 700, 'ms'); c.t(X(1980), Y(s[1980]) - 185, 'in 1980', 92, INK2, 600, 'ms')
    c.d.rectangle([X(2024) - 560, Y(30) - 10, X(2024) + 1, Y(30) + 10], fill=PAPER); c.t(x1 + 60, Y(s[2014]) - 255, f'{s[2024]:.0f}%', 250, ACCT, 700, 'rs'); c.t(x1 + 60, Y(s[2014]) - 155, 'in 2024', 92, INK2, 600, 'rs')
    c.foot(3235, ['Every year. Licenses on the states\' files against the Census count of men that age.', 'Source: Federal Highway Administration, table DL-220; U.S. Census Bureau.']); c.save('CARD.png')
def card2():
    s = survey(); c = Card(3750); c.head('United States, asked at home, 1983 to 2025', ["Young men who don't drive:", '7% in 1983, 21% in 2025'], ['Share of men aged 20 to 24 who are not drivers'])
    x0, x1, y0, y1 = 280, 2850, 3000, 1060; X = lambda y: x0 + 110 + (y - 1983) * (x1 - x0 - 220) / 42; Y = lambda p: y0 - p * (y0 - y1) / 25
    for p in (0, 10, 20): c.d.rectangle([x0, Y(p) - 2, x1, Y(p) + 1], fill=LINE); c.t(x0 - 30, Y(p), f'{p}%', 78, MUTE, 400, 'rm')
    for y, p in s.items():
        b = y in (1983, 2025); c.d.rectangle([X(y) - 76, Y(p), X(y) + 76, y0], fill=ACCT if b else '#dc9a80'); c.t(X(y), Y(p) - 30, f'{p:.0f}%', 130 if b else 92, (ACCT if y == 2025 else INK) if b else INK2, 700 if b else 600, 'ms'); c.t(X(y), y0 + 35, str(y) if y not in (2022,) else "'22", 78, INK if b else MUTE, 700 if b else 400, 'ma')
    c.foot(3180, ['Every national travel survey since 1983. Our count from the public files.', 'Source: U.S. Department of Transportation, National Household Travel Survey.']); c.save('CARD_2.png')
card1(); card2()
