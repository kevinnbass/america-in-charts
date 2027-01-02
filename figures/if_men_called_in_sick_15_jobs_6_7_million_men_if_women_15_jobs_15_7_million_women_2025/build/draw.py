#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, MEN, WOMEN, ALL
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
def card(S, k, who, title, col, ink, soft, foot, out):
    c = Card(3900); y = c.head('United States, 2025', title, [f'{who} out of every 100 workers in the job']) + 30
    x0, x1, step, b = 1400, 2600, 153, 112
    for n, v, a, t, s in [(s, j[k], col, ink, soft) for _, s, j in S] + [('All American workers', ALL[k], GREY, INK2, LINE)]:
        if a == GREY: y += 22
        m = y + b / 2; c.t(x0 - 40, m, n, 92, INK if a == col else INK2, 600, 'rm'); c.d.rectangle([x0, y, x1, y + b], fill=s); c.d.rectangle([x0, y, x0 + (x1 - x0) * v / 100, y + b], fill=a); c.t(R, m, f'{v:.0f}', 116, t, 700, 'rm'); y += step
    c.foot(y + 25, foot); c.save(out)
SRC = 'Source: Census Bureau, American Community Survey 2025.'
card(MEN, 'menp', 'Men', ["If America's men called in sick,", 'the country would stop by lunch'], ACC, ACCT, SOFT, ['Fifteen jobs we chose, done by 6.7 million men. Estimates from a survey.', SRC], 'CARD.png')
card(WOMEN, 'womenp', 'Women', ["If America's women called in sick,", 'the country would stop, too'], '#3f7d78', '#1f5551', '#d5e5e2', ['Fifteen jobs we chose, done by 15.7 million women. Estimates from a survey.', SRC], 'CARD_2.png')
