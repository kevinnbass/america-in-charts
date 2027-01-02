#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, ladder
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, SOFT, GREY = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#f1dcd2', '#bdb7aa'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s, h): s.i = Image.new('RGB', (W, h), PAPER); s.d = ImageDraw.Draw(s.i); s.h = h
    def t(s, x, y, txt, size, col=INK, wt=400, a='la', k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col, anchor=a); b = s.d.textbbox((x, y), txt, font=f, anchor=a); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= s.h, ('runs out', txt, b); return b
    def head(s, kick, title, sub):
        s.t(L, 95, kick.upper(), 72, MUTE, 600); s.d.rectangle([L, 205, R, 208], fill=LINE); y = 245; z = 236
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in title) > R - L: z -= 2
        for l in title: s.t(L, y, l, z, INK, 650, k='n'); y += int(z * 1.05)
        y += 25
        for l in sub: s.t(L, y, l, 84, INK2); y += 108
        return y
    def foot(s, y, src):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 36
        for l in src: s.t(L, y, l, 70, MUTE); y += 88
        s.i = s.i.crop((0, 0, W, y + 36)); s.h = y + 36
    def save(s, n): assert s.h <= 1.25 * W, s.h; s.i.save(f'{ROOT}/{n}', optimize=True)
LAB = (('No high school', 'diploma'), ('High school', 'diploma'), ('Some college or', 'two-year degree'), ("Bachelor's", 'degree'), ("Master's or", 'higher'))
K = lambda v: f'${round(v, -3) / 1000:.0f},000'
def card(out, sex, one, title, rows, hot, foot, note):
    """five steps of schooling, two bars each: never married above, married below, so that a step's lower bar stands over the next step's upper one; both cards on one dollar scale"""
    c = Card(3900); y = c.head(f'American {sex} aged 45 to 54', title, [f'Median earnings in 2024, {sex} without work counted too']) + 45
    for x, col, l in ((L, GREY, 'Never married'), (L + 850, ACC, one)): c.d.rectangle([x, y, x + 74, y + 74], fill=col); c.t(x + 105, y + 37, l, 92, INK, 700, 'lm')
    y += 150; x0, top, b = 980, M[4][1], 158; X = lambda v: x0 + v * (2380 - x0) / top; pos = {}
    for i, ((a1, a2), (_, h, _, n, _)) in enumerate(zip(LAB, rows)):
        m = y + b + 4; c.t(x0 - 45, m - 54, a1, 86, INK, 600, 'rm'); c.t(x0 - 45, m + 54, a2, 86, INK, 600, 'rm')
        for j, (v, col, big) in enumerate(((n, GREY, (i, 'n') in hot), (h, ACC, (i, 'h') in hot))):
            z = y + j * (b + 8); c.d.rectangle([x0, z, X(v), z + b], fill=(ACCT if j else MUTE) if big else col); pos[i, 'nh'[j]] = c.t(X(v) + 28, z + b / 2, K(v), 124 if big else 92, (ACCT if j else INK) if big else INK2, 700 if big else 600, 'lm')
        y += 2 * b + 8 + 62
    p, q = (pos[k] for k in hot); x = max(p[2], q[2]) + 45; u, v = sorted(((p[1] + p[3]) / 2, (q[1] + q[3]) / 2))
    c.d.rectangle([x, u, x + 34, u + 8], fill=INK); c.d.rectangle([x, v, x + 34, v + 8], fill=INK); c.d.rectangle([x + 34, u, x + 42, v + 8], fill=INK)
    for i, l in enumerate(note): c.t(x + 75, (u + v) / 2 + 4 + (i - (len(note) - 1) / 2) * 104, l, 90, INK, 700, 'lm')
    c.foot(y + 5, foot); c.save(out)
M, F = ladder('men'), ladder('women'); SRC = 'Source: Census Bureau, American Community Survey 2024, person file.'
gap = lambda a: f'${round(abs(a), -3) // 1000},000'
card('CARD.png', 'men', 'Husbands', ['One step behind in school,', 'husbands still out-earned', 'never-married men'], M, ((2, 'h'), (3, 'n')), ['Half of each group earned more, half less. It shows who earned more, not why.', 'Among men working full time all year, the marked two were about level.', SRC], (gap(M[2][1] - M[3][3]), 'more'))
card('CARD_2.png', 'women', 'Wives', ['For women, one more step', 'of school beat the ring'], F, ((2, 'h'), (3, 'n')), ['Half of each group earned more, half less. It shows who earned more, not why.', 'Of wives with some college, 58 in 100 worked full time all year.', SRC], (gap(F[2][1] - F[3][3]), 'more'))
