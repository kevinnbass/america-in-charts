#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, YEARS, AGES, A, Z, never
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
def card1():
    m = {y: never(y) for y in YEARS}; c = Card(3750)
    c.head('United States, June 1990 to June 2024', ['By 2024, most women 15 to 44', 'had never given birth'], ['Share of women aged 15 to 44 who had never had a live birth,', 'every survey year in the official table since 1990'])
    x0, x1, y0, y1 = 280, 2750, 2960, 1180; X = lambda y: x0 + (y - A) * (x1 - x0) / (Z - A); Y = lambda p: y0 - p * (y0 - y1) / 60
    for p in (0, 20, 40, 60): c.d.rectangle([x0, Y(p) - 2, x1, Y(p) + 1], fill=LINE); c.t(x0 - 30, Y(p), f'{p}%', 78, MUTE, 400, 'rm')
    pts = [(X(y), Y(p)) for y, p in m.items()]; c.d.polygon([(x0, y0)] + pts + [(x1, y0)], fill=SOFT)
    for x in range(x0, x1, 44): c.d.rectangle([x, Y(50) - 4, min(x + 24, x1), Y(50) + 4], fill=INK2)
    c.t(x0 + 60, Y(50) - 30, 'Half', 92, INK, 700, 'ls')
    c.d.line(pts, fill=ACC, width=24, joint='curve')
    for y in YEARS: c.d.ellipse([X(y) - 20, Y(m[y]) - 20, X(y) + 20, Y(m[y]) + 20], fill=ACC)
    for y in (A, Z): c.d.ellipse([X(y) - 36, Y(m[y]) - 36, X(y) + 36, Y(m[y]) + 36], fill=ACCT)
    for y in (A, 2000, 2010, Z): b = y in (A, Z); c.t(X(y), y0 + 35, str(y), 84, INK if b else MUTE, 700 if b else 400, 'ma')
    c.t(X(A) + 60, Y(25), f'{m[A]:.0f}%', 250, INK, 700, 'ls'); c.t(X(A) + 70, Y(25) + 110, f'in {A}', 92, INK2, 600, 'ls')
    c.t(X(Z) - 60, Y(34), f'{m[Z]:.0f}%', 250, ACCT, 700, 'rs'); c.t(X(Z) - 70, Y(34) + 110, f'in {Z}', 92, INK2, 600, 'rs')
    c.foot(3135, [f'Includes teenagers. At ages 40 to 44 it was {never(A, AGES[5]):.0f}% in {A} and {never(Z, AGES[5]):.0f}% in {Z}. Estimates', 'from a survey. Since 2012 answers are checked against children at home.', 'Source: Census Bureau, Historical Table 1, August 25, 2025.']); c.save('CARD.png')
def card2():
    c = Card(3750); c.head('United States, June 1990 and June 2024', ['Never given birth: up in', 'every age group since 1990'], ['Share of women who had never had a live birth,', 'by their age on the day of the survey'])
    base, tall = 2790, 1560; g = (R - L) / 6; b = 196
    for i, a in enumerate(AGES):
        mid = L + g * (i + .5)
        for y, x, col, ink in ((A, mid - b - 6, PALE, INK2), (Z, mid + 6, ACCT, ACCT)):
            p = never(y, a); h = p / 100 * tall; c.d.rectangle([x, base - h, x + b, base], fill=col); c.t(x + b / 2, base - h - 24, f'{p:.0f}%', 98, ink, 700, 'ms')
        c.t(mid, base + 35, a, 88, INK, 700, 'ma')
    c.d.rectangle([L, base, R, base + 4], fill=GREY)
    x = 1900; c.d.rectangle([x, 1290, x + 90, 1380], fill=PALE); c.t(x + 125, 1335, str(A), 96, INK2, 700, 'lm'); c.d.rectangle([x + 460, 1290, x + 550, 1380], fill=ACCT); c.t(x + 585, 1335, str(Z), 96, ACCT, 700, 'lm')
    c.t((L + R) / 2, base + 150, 'Age of the women', 84, MUTE, 400, 'ma')
    c.foot(3090, ['Two years only. At 40 to 44 it was 20% in 2006 and 15% in 2018.', 'Estimates from a survey. Since 2012 answers are checked against children at home.', 'Source: Census Bureau, Historical Table 1, August 25, 2025.']); c.save('CARD_2.png')
card1(); card2()
