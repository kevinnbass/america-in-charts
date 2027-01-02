#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, YEARS, share, T, L as LAW, H, C
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20'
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
def two_lines(name, kick, title, sub, falls, holds, nf, nh, low, foot):
    c = Card(3750); c.head(kick, title, sub)
    x0, x1, y0, y1 = 330, 2760, 3070, 1030; X = lambda y: x0 + (y - 1980) * (x1 - x0) / 44; Y = lambda p: y0 - p * (y0 - y1) / 100
    for p in (0, 25, 50, 75, 100): c.d.rectangle([x0, Y(p) - 2, x1, Y(p) + 1], fill=LINE); c.t(x0 - 30, Y(p), f'{p}%', 78, MUTE, 400, 'rm')
    for g, col, wd in ((holds, INK2, 18), (falls, ACC, 26)):
        pts = [(X(y), Y(share(g, y))) for y in YEARS]; c.d.line(pts, fill=col, width=wd, joint='curve')
        for x, y in pts: c.d.ellipse([x - 17, y - 17, x + 17, y + 17], fill=col)
        for x, y in (pts[0], pts[-1]): c.d.ellipse([x - 34, y - 34, x + 34, y + 34], fill=ACCT if col == ACC else INK2)
    a, b = (f'{share(g, 1980):.0f}%' for g in (falls, holds)); e, f = (f'{share(g, 2024):.0f}%' for g in (falls, holds))
    c.t(X(1980), Y(91), f'{a} {nf}', 110, ACCT, 700, 'ls'); c.t(X(1980), Y(low), f'{b} {nh}', 110, INK2, 700, 'ls')
    c.t(X(2024) + 30, Y(share(holds, 2024)) - 200, f, 250, INK2, 700, 'rs'); c.t(X(2024) + 30, Y(share(holds, 2024)) - 100, nh, 100, INK2, 700, 'rs')
    z = Y(share(falls, 2024)); c.t(X(2024) + 30, z + 285, e, 250, ACCT, 700, 'rs'); c.t(X(2024) + 30, z + 400, nf, 100, ACCT, 700, 'rs')
    for y in YEARS: k = y in (1980, 2024); c.t(X(y), y0 + 35, str(y), 84, INK if k else MUTE, 700 if k else 400, 'ma')
    c.foot(3245, foot); c.save(name)
p = lambda g, y: f'{share(g, y):.0f}%'
two_lines('CARD.png', 'American men aged 30 to 50, 1980 to 2024', [f'Married truck drivers: {p(T, 1980)} to {p(T, 2024)}.', f'Married lawyers: {p(LAW, 1980)} to {p(LAW, 2024)}.'], ['Of every 100 men working in each job, how many were married'],
    T, LAW, 'truck drivers', 'lawyers', 66, ['Delivery drivers count as truck drivers, judges as lawyers. Live-in partners aren\'t', 'counted as married; with them it was 69% and 82% in 2024. Dots: years counted.', 'Source: our count, U.S. Census Bureau public use files, 1980 to 2024.'])
two_lines('CARD_2.png', 'American men aged 30 to 50, 1980 to 2024', [f'Married with high school: {p(H, 1980)} to {p(H, 2024)}.', f'With college: {p(C, 1980)} to {p(C, 2024)}.'], ['Of every 100 men with that schooling, how many were married'],
    H, C, 'high school only', 'college degree', 54, ['All men, with or without a job. Live-in partners aren\'t counted as married;', 'with them it was 58% and 75% in 2024. Dots: years counted.', 'Source: our count, U.S. Census Bureau public use files, 1980 to 2024.'])
