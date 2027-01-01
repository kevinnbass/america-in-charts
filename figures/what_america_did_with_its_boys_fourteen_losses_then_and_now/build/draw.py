#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, rows, sort, whole
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, SOFT, GIRL = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#e9b9a5', '#3b4a5e'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s, h): s.i = Image.new('RGB', (W, h), PAPER); s.d = ImageDraw.Draw(s.i); s.h = h; s.boxes = []
    def t(s, x, y, txt, size, col=INK, wt=400, a='la', k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col, anchor=a); b = s.d.textbbox((x, y), txt, font=f, anchor=a); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= s.h, ('runs out', txt, b)
        for o, n in s.boxes: assert b[2] <= o[0] or o[2] <= b[0] or b[3] <= o[1] or o[3] <= b[1], ('covers', txt, n)
        s.boxes.append((b, txt)); return b
    def mark(s, x, y, r, col):   # a dot no text may cover
        s.d.ellipse([x - r, y - r, x + r, y + r], fill=col); b = (x - r, y - r, x + r, y + r)
        for o, n in s.boxes:
            if not n.startswith('dot'): assert b[2] <= o[0] or o[2] <= b[0] or b[3] <= o[1] or o[3] <= b[1], ('dot under text', n)
        s.boxes.append((b, 'dot'))
    def head(s, kick, title, sub, z):
        s.t(L, 85, kick.upper(), 72, MUTE, 600); s.d.rectangle([L, 185, R, 188], fill=LINE); y = 225
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in title) > R - L: z -= 2
        for l in title: s.t(L, y, l, z, INK, 650, k='n'); y += int(z * 1.03)
        y += 25
        for l in sub: s.t(L, y, l, 84, INK2); y += 108
        return y
    def foot(s, y, src):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 30
        for l in src: s.t(L, y, l, 70, MUTE); y += 86
        s.i = s.i.crop((0, 0, W, y + 30)); s.h = y + 30
    def save(s, n): assert s.h <= 1.25 * W, s.h; s.i.save(f'{ROOT}/{n}', optimize=True)
def card1():
    c = Card(3750); y = c.head('Boys and men in America, 1955 to 2026', ['America quit on its boys.', 'Fourteen losses, then and now.'], [], 196)
    x0, x1, xg = 1530, 2260, R; X = lambda p: x0 + p * (x1 - x0) / 60; m = y + 40
    c.t(L, m, 'In percent, in the order of his life', 72, MUTE, 400, 'lm'); c.mark(x0 + 20, m, 20, MUTE); c.t(x0 + 60, m, 'then', 72, INK2, 600, 'lm'); c.mark(x0 + 300, m, 24, ACC); c.t(x0 + 340, m, 'now', 72, ACCT, 700, 'lm'); c.t(xg, m, 'girls, women', 72, GIRL, 600, 'rm')
    y = m + 62; step = 184
    for r in rows():
        a, b = r[5], r[6]; p, q = r[7][a], r[7][b]; c.d.rectangle([L, y, R, y + 2], fill=LINE); m = y + 92
        c.t(L, m - 34, r[2], 82, INK, 600, 'lm'); c.t(L, m + 46, f"{r[3]}, {a.replace(' to ', '-')} and {b.replace(' to ', '-')}", 70, MUTE, 400, 'lm')
        s = 1 if q > p else -1; c.d.rectangle([min(X(p), X(q)), m - 11, max(X(p), X(q)), m + 11], fill=SOFT)
        c.mark(X(p), m, 20, MUTE); c.mark(X(q), m, 30, ACC)
        c.t(X(p) - s * 38, m, f'{whole(r, 7, a)}', 80, INK2, 400, 'rm' if s > 0 else 'lm'); c.t(X(q) + s * 48, m, f'{whole(r, 7, b)}', 104, ACCT, 700, 'lm' if s > 0 else 'rm')
        g = r[8]
        if a in g: c.t(xg, m, f'{whole(r, 8, a)} → {whole(r, 8, b)}', 78, GIRL, 400, 'rm')
        elif g: c.t(xg, m, f'now {whole(r, 8, b)}', 78, GIRL, 400, 'rm')
        y += step
    c.foot(y + 5, ['All rows on one scale. Empty at right: no number for girls on our page.', 'Scouts of 2025 include girls and children under 8.', 'Sources: Census Bureau, Labor, Education and Transportation Departments,', 'the Scouts, University of Michigan (V. Singh, NYU). Each row on our page.']); c.save('CARD.png')
def card2():
    three = sorted((r for r in rows() if sort(r)[2] is not None), key=lambda r: -sort(r)[2])[:3]; three.sort(key=lambda r: r[1]); name = {'job': 'A first job', 'shop': 'Shop class', 'degree': 'A degree'}
    sub = {'job': ['have a job,', 'ages 16 to 19'], 'shop': ['graduates with a', 'full shop credit'], 'degree': ["share of new", "bachelor's degrees"]}
    c = Card(3750); c.head('Boys and girls in America, then and now', ['On the way to a living, boys lost', 'more ground than girls.'], [], 210); c.mark(L + 24, 770, 24, ACC); c.t(L + 70, 770, 'boys, men', 88, ACCT, 700, 'lm'); c.mark(L + 620, 770, 24, GIRL); c.t(L + 666, 770, 'girls, women', 88, GIRL, 700, 'lm'); c.t(R, 770, 'percent', 84, MUTE, 400, 'rm')
    y0, y1 = 3020, 1330; Y = lambda p: y0 - p * (y0 - y1) / 60; w = 830; gap = (R - L - 3 * w) / 2
    for i, r in enumerate(three):
        x = L + i * (w + gap); a, b = r[5], r[6]; u, v = x + 185, x + w - 200; c.t(x, 880, name[r[0]], 120, INK, 700)
        for j, l in enumerate(sub[r[0]]): c.t(x, 1030 + j * 92, l, 80, INK2)
        c.d.rectangle([x, y0, x + w, y0 + 4], fill=MUTE); c.t(u, y0 + 35, a, 92, INK2, 600, 'ma'); c.t(v, y0 + 35, b, 92, INK, 700, 'ma')
        at = {(s, k): Y(r[s][k]) for s in (7, 8) for k in (a, b)}
        for k in (a, b):   # numbers that would touch move apart, the dots stay where they are
            hi, lo = sorted((7, 8), key=lambda s: at[s, k]); d = 118 - (at[lo, k] - at[hi, k])
            if d > 0: at[hi, k] -= d / 2; at[lo, k] += d / 2
        for s, col in ((8, GIRL), (7, ACC)):
            p, q = r[s][a], r[s][b]; c.d.line([(u, Y(p)), (v, Y(q))], fill=col, width=20); c.mark(u, Y(p), 30, col); c.mark(v, Y(q), 30, col); t = ACCT if s == 7 else GIRL
            c.t(u - 48, at[s, a], str(whole(r, s, a)), 104, t, 700, 'rm'); c.t(v + 48, at[s, b], str(whole(r, s, b)), 118, t, 700, 'lm')
    c.foot(3210, ['The three widest partings of the ten losses counted for both, on one scale.', 'More men earn a degree than in 1970, and women\'s number grew far faster.', 'Sources: National Center for Education Statistics, Census Bureau, Labor Department.']); c.save('CARD_2.png')
card1(); card2()
