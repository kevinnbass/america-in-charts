#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, YEARS, share, now, K, L as LAW, H, C
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#2f7f86', '#175a61'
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
def two_lines(name, title, sub, falls, holds, nf, nh, above, below, foot):
    c = Card(3750); c.head('American women aged 30 to 50, 1980 to 2024', title, sub)
    x0, x1, y0, y1 = 330, 2760, 3070, 1030; X = lambda y: x0 + (y - 1980) * (x1 - x0) / 44; Y = lambda p: y0 - p * (y0 - y1) / 100
    for p in (0, 25, 50, 75, 100): c.d.rectangle([x0, Y(p) - 2, x1, Y(p) + 1], fill=LINE); c.t(x0 - 30, Y(p), f'{p}%', 78, MUTE, 400, 'rm')
    for g, col, wd in ((holds, INK2, 20), (falls, ACC, 28)):
        pts = [(X(y), Y(share(g, y))) for y in YEARS]; c.d.line(pts, fill=col, width=wd, joint='curve')
        for x, y in pts: c.d.ellipse([x - 18, y - 18, x + 18, y + 18], fill=col)
        for x, y in (pts[0], pts[-1]): c.d.ellipse([x - 36, y - 36, x + 36, y + 36], fill=ACCT if col == ACC else INK2)
    n = lambda g, y: f'{share(g, y):.0f}%'
    b = c.t(X(1980), Y(above), n(falls, 1980), 200, ACCT, 700, 'ls'); c.t(b[2] + 40, Y(above), nf, 100, ACCT, 700, 'ls')
    b = c.t(X(1980), Y(below), n(holds, 1980), 200, INK2, 700, 'ls'); c.t(b[2] + 40, Y(below), nh, 100, INK2, 700, 'ls')
    z = Y(share(holds, 2024)); c.t(X(2024) + 30, z - 190, n(holds, 2024), 250, INK2, 700, 'rs'); c.t(X(2024) + 30, z - 85, nh, 100, INK2, 700, 'rs')
    z = Y(share(falls, 2024)); c.t(X(2024) + 30, z + 285, n(falls, 2024), 250, ACCT, 700, 'rs'); c.t(X(2024) + 30, z + 400, nf, 100, ACCT, 700, 'rs')
    for y in YEARS: k = y in (1980, 2024); c.t(X(y), y0 + 35, str(y), 84, INK if k else MUTE, 700 if k else 400, 'ma')
    c.foot(3245, foot); c.save(name)
p = lambda g, y: f'{share(g, y):.0f}%'; q = lambda g: f'{now(g, "all_married_or_live_in_partner"):.0f}%'; SRC = 'Source: our count, U.S. Census Bureau public use files, 1980 to 2024.'
two_lines('CARD.png', [f'Married cashiers: {p(K, 1980)} to {p(K, 2024)}.', f'Married women lawyers: {p(LAW, 1980)} to {p(LAW, 2024)}.'], ['Of every 100 women working in each job, how many were married'],
    K, LAW, 'cashiers', 'lawyers', 82, 40, ['Judges count as lawyers. Women lawyers were few in 1980. Live-in partners aren\'t', f'counted as married; with them it was {q(K)} and {q(LAW)} in 2024. Dots: years counted.', SRC])
two_lines('CARD_2.png', [f'Married women, high school: {p(H, 1980)} to {p(H, 2024)}.', f'College: {p(C, 1980)} to {p(C, 2024)}.'], ['Of every 100 women with that schooling, how many were married'],
    H, C, 'high school only', 'college degree', 85, 58, ['All women, with or without a job. Live-in partners aren\'t counted as married;', f'with them it was {q(H)} and {q(C)} in 2024. Dots: years counted.', SRC])
