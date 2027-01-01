#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, YEARS, B, men_share, men_share_all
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
    c = Card(3750); c.head("America's historically Black colleges", ['Black colleges had fewer Black', 'men in 2022 than in 1976'], ['Black men and Black women enrolled each fall at the colleges', 'founded before 1964 to educate Black Americans'])
    x0, x1, y0, y1 = 360, 2750, 2900, 1180; X = lambda y: x0 + (y - 1976) * (x1 - x0) / 46; Y = lambda n: y0 - n * (y0 - y1) / 180000
    for n in (0, 50000, 100000, 150000): c.d.rectangle([x0, Y(n) - 2, x1, Y(n) + 1], fill=LINE); c.t(x0 - 30, Y(n), f'{n:,}', 72, MUTE, 400, 'rm')
    w = [(X(y), Y(B[y][2])) for y in YEARS]; m = [(X(y), Y(B[y][1])) for y in YEARS]
    c.d.polygon([(x0, y0)] + m + [(x1, y0)], fill=SOFT)
    for pts, col, big, wd in ((w, GREY, MUTE, 18), (m, ACC, ACCT, 24)):
        c.d.line(pts, fill=col, width=wd, joint='curve')
        for x, y in pts: c.d.ellipse([x - 17, y - 17, x + 17, y + 17], fill=col)
        for x, y in (pts[0], pts[-1]): c.d.ellipse([x - 36, y - 36, x + 36, y + 36], fill=big)
    for y in (1976, 1990, 2000, 2010, 2022): b = y in (1976, 2022); c.t(X(y), y0 + 35, str(y), 84, INK if b else MUTE, 700 if b else 400, 'ma')
    c.t(X(1976) + 10, Y(105813) - 60, f'{B[1976][2]:,}', 100, MUTE, 600, 'ls'); c.t(X(2022) + 10, Y(142809) + 150, f'{B[2022][2]:,}', 100, MUTE, 600, 'rs'); c.t(X(1992), Y(154500), 'Black women', 92, MUTE, 600, 'ms')
    c.t(X(1976) + 60, Y(44000), f'{B[1976][1]:,}', 210, INK, 700, 'ls'); c.t(X(1976) + 68, Y(44000) + 110, 'Black men in 1976', 92, INK2, 600, 'ls')
    c.t(X(2022) - 50, Y(44000), f'{B[2022][1]:,}', 210, ACCT, 700, 'rs'); c.t(X(2022) - 58, Y(44000) + 110, 'Black men in 2022', 92, INK2, 600, 'rs')
    c.foot(3085, ['Dots: the years in the table. Most men: 101,605 in 2010. Fewest: 72,727 in 2020.', 'The raw files for fall 2023 still show fewer than in 1976.', 'Source: National Center for Education Statistics, Digest 2023, table 313.20.']); c.save('CARD.png')
def card2():
    c = Card(3750); c.head('Black students in American colleges', ['At all colleges, men fell', 'to 36% of Black students'], ['Men as a share of all Black students,', 'fall 1976 and fall 2022'])
    base, tall = 2780, 1300; g = (R - L) / 2; b = 430
    for i, (f, l) in enumerate(((men_share_all, ('All American colleges',)), (men_share, ('Historically Black colleges',)))):
        mid = L + g * (i + .5)
        for y, x, col, ink in ((1976, mid - b - 14, PALE, INK2), (2022, mid + 14, ACCT, ACCT)):
            p = round(f(y)); h = p / 50 * tall; c.d.rectangle([x, base - h, x + b, base], fill=col); c.t(x + b / 2, base - h - 28, f'{p}%', 190, ink, 700, 'ms'); c.t(x + b / 2, base + 28, str(y), 84, INK if y == 2022 else MUTE, 700 if y == 2022 else 400, 'ma')
        c.t(mid, base + 165, l[0], 88, INK, 600, 'ma')
    c.d.rectangle([L, base, R, base + 4], fill=GREY)
    c.foot(3090, ['At all colleges it was still 36% in 2024. The Black colleges are among them.', 'The tables count students and give no cause. Source: National Center for', 'Education Statistics, Digest tables 306.10 (2025) and 313.20 (2023).']); c.save('CARD_2.png')
card1(); card2()
