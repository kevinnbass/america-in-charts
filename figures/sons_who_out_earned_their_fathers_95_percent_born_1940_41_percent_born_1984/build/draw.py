#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, YEARS, SONS, KIDS, FIFTHS, fifth, r0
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
    c = Card(3750); c.head('United States, sons born 1940 to 1984', ['95% of sons matched or', 'beat their fathers. Then 41%.'], ['Share with at least as much income at 30 as their father had', 'at about that age, by the son\'s year of birth. After inflation.'])
    x0, x1, y0, y1 = 280, 2760, 3070, 1200; X = lambda y: x0 + (y - 1940) * (x1 - x0) / 44; Y = lambda p: y0 - p * (y0 - y1) / 100
    for p in (0, 25, 50, 75, 100): c.d.rectangle([x0, Y(p) - 2, x1, Y(p) + 1], fill=LINE); c.t(x0 - 30, Y(p), f'{p}%', 78, MUTE, 400, 'rm')
    pts = [(X(y), Y(SONS[y])) for y in YEARS]; c.d.polygon([(x0, y0)] + pts + [(x1, y0)], fill=SOFT)
    c.d.rectangle([x0, Y(50) - 2, x1, Y(50) + 1], fill='#cfc9bb'); c.d.line(pts, fill=ACC, width=24, joint='curve')
    for y in YEARS: c.d.ellipse([X(y) - 13, Y(SONS[y]) - 13, X(y) + 13, Y(SONS[y]) + 13], fill=ACC)
    for y in (1940, 1984): x, z = X(y), Y(SONS[y]); c.d.ellipse([x - 36, z - 36, x + 36, z + 36], fill=ACCT)
    for y in (1940, 1950, 1961, 1970, 1984): b = y in (1940, 1984); c.t(X(y), y0 + 35, str(y), 84, INK if b else MUTE, 700 if b else 400, 'ma')
    c.t(X(1940) + 70, Y(28), f'{r0(SONS[1940])}%', 270, INK, 700, 'ls'); c.t(X(1940) + 80, Y(28) + 110, 'of sons born in 1940', 92, INK2, 600, 'ls')
    c.t(X(1984) - 40, Y(12), f'{r0(SONS[1984])}%', 270, ACCT, 700, 'rs'); c.t(X(1984) - 40, Y(12) + 110, 'of sons born in 1984', 92, INK2, 600, 'rs')
    c.foot(3245, ['Every year of birth. Each man\'s own income, not his household\'s.', 'Source: Opportunity Insights, Harvard University; census, survey, tax records.']); c.save('CARD.png')
def card2():
    c = Card(3750); c.head('United States, sons born 1940 and 1984', ['Middle-income fathers: 96%', 'of sons did as well. Then 39%.'], ['Share of sons with at least as much income at 30 as their', 'father had at about that age, by the father\'s income'])
    x0, x1, y0, y1 = 150, 2850, 2960, 1400; w = (x1 - x0) / 5; Y = lambda p: y0 - p * (y0 - y1) / 100; names = ('Lowest', 'Second', 'Middle', 'Fourth', 'Highest')
    c.d.rectangle([x0, y0, x1, y0 + 3], fill='#cfc9bb')
    c.d.rectangle([L, 1160, L + 70, 1230], fill='#a39e92'); c.t(L + 100, 1195, 'Born in 1940', 84, INK2, 600, 'lm'); c.d.rectangle([L + 800, 1160, L + 870, 1230], fill=ACCT); c.t(L + 900, 1195, 'Born in 1984', 84, INK2, 600, 'lm')
    for k in range(5):
        m = x0 + w * (k + .5); a, b = fifth(1940, k), fifth(1984, k); mid = k == 2
        c.d.rectangle([m - 215, Y(a), m - 10, y0], fill='#77736a' if mid else '#c3beb2'); c.d.rectangle([m + 10, Y(b), m + 215, y0], fill=ACCT if mid else '#dc9a80')
        c.t(m - 116, Y(a) - 24, f'{r0(a)}%', 88, INK if mid else INK2, 700 if mid else 600, 'ms'); c.t(m + 116, Y(b) - 24, f'{r0(b)}%', 88, ACCT if mid else INK2, 700 if mid else 600, 'ms')
        c.t(m, y0 + 35, names[k], 88, INK if mid else MUTE, 700 if mid else 400, 'ma'); c.t(m, y0 + 140, 'fifth', 78, INK if mid else MUTE, 400, 'ma')
    c.foot(3240, ['Fathers of each year, sorted by income; those with none left out.', 'Source: Opportunity Insights, Harvard University. Our average of each fifth.']); c.save('CARD_2.png')
card1(); card2()
