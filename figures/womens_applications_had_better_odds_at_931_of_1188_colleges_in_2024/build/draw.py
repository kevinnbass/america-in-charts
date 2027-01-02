#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, YEAR, YEARS, UMASS, gap, side, pct, tally
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, GREY, GREYT = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#8d98a5', '#4d5a68'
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
    def dot(s, x, y, r, col): s.d.ellipse([x - r, y - r, x + r, y + r], fill=col)
def card():
    c = Card(3750); A = list(YEAR[2024].values()); n, w, m, e = tally(A)
    c.head('American colleges, fall 2024', ["Women's applications had better", 'odds at nearly 4 in 5 colleges'], ["Each dot is a college. The farther right, the more often it said yes", "to women's applications than to men's."])
    lo, hi = -21, 50; col = (R - L) / (hi - lo); X = lambda v: L + (v - lo) * col; base = 2700; p = col / 2; bins = {}
    for a in A:
        s = side(a); b = 0 if s == 0 else math.floor(gap(a)); bins.setdefault(b, []).append(s)
    for b, v in bins.items():
        for i, s in enumerate(sorted(v, key=abs, reverse=True)):
            c.dot(X(b) + p * (i % 2 + .5), base - p * (i // 2 + .5), p * .44, ACC if s > 0 else GREY if s < 0 else INK)
    c.d.rectangle([L, base + 4, R, base + 8], fill=INK2); c.d.rectangle([X(0) - 2, base - 1560, X(0) + 1, base + 30], fill=INK2)
    for v, l in ((-20, 'men +20'), (0, 'same odds'), (20, 'women +20'), (40, 'women +40')): c.t(X(v) + (110 if v == -20 else 0), base + 40, l, 74, INK if v == 0 else MUTE, 700 if v == 0 else 400, 'ma')
    c.t(X(0) - 90, 1370, f'{m}', 300, GREYT, 700, 'rs')
    for i, l in enumerate(('colleges: better', "odds for men's", 'applications')): c.t(X(0) - 90, 1490 + 104 * i, l, 84, INK2, 600, 'rs')
    c.t(X(12), 1370, f'{w}', 400, ACCT, 700, 'ls')
    for i, l in enumerate(('colleges: better odds', "for women's applications")): c.t(X(12), 1500 + 112 * i, l, 96, INK2, 600, 'ls')
    c.foot(2875, [f'{n:,} colleges with 500 or more applications from each sex; {e} were level.', "Applications, not people. The file doesn't give grades or majors.", 'Source: National Center for Education Statistics, file ADM2024.']); c.save('CARD.png')
def card_2():
    c = Card(3750); ys = [y for y in YEARS if y >= 2013]; V = {y: pct(YEAR[y][UMASS]) for y in ys}; old = pct(YEAR[2001][UMASS])
    c.head('University of Massachusetts Amherst', ['UMass took both sexes nearly', 'alike in 2015, but not in 2024'], ['Share of the men and of the women who applied and were admitted'])
    x0, x1, y0, y1 = 330, 2290, 2960, 1130; X = lambda y: x0 + (y - 2013) * (x1 - x0) / 11; Y = lambda v: y0 - v * (y0 - y1) / 80
    for v in range(0, 81, 20): c.d.rectangle([x0, Y(v) - 2, x1, Y(v) + 1], fill=LINE); c.t(x0 - 30, Y(v), f'{v}%', 78, MUTE, 400, 'rm')
    for y in (2013, 2015, 2020, 2024): b = y in (2015, 2024); c.t(X(y), y0 + 35, str(y), 84, INK if b else MUTE, 700 if b else 400, 'ma')
    for k, colr, mk in ((0, GREY, GREYT), (1, ACC, ACCT)):
        pts = [(X(y), Y(V[y][k])) for y in ys]; c.d.line(pts, fill=colr, width=24, joint='curve')
        for y, q in zip(ys, pts): b = y in (2015, 2024); c.dot(*q, 36 if b else 17, mk if b else colr)
    for k, name, mk, dy in ((1, 'of the women', ACCT, 20), (0, 'of the men', GREYT, 60)):
        y = Y(V[2024][k]) + dy; c.t(x1 + 70, y, f'{V[2024][k]:.0f}%', 210, mk, 700, 'ls'); c.t(x1 + 70, y + 105, name, 82, INK2, 600, 'ls')
    c.t(X(2015) - 60, Y(47.5), f'{V[2015][1]:.0f}% of the women', 100, ACCT, 700, 'ls'); c.t(X(2015) - 60, Y(41.8), f'{V[2015][0]:.0f}% of the men', 100, GREYT, 700, 'ls'); c.d.rectangle([X(2015) - 2, Y(55.5), X(2015) + 1, Y(51.8)], fill=INK2)
    c.foot(3135, [f'In 2001, the one earlier year here, it was {old[1]:.0f}% of the women and {old[0]:.0f}% of the men.', "The file doesn't give majors or grades, and it doesn't say why.", 'Source: National Center for Education Statistics, admissions files.']); c.save('CARD_2.png')
card(); card_2()
