#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, Y, FIELDS, pct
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
    c = Card(3750); c.head('United States, 1975 to 2025', ['Foreign students earned 1 in 9', 'new PhDs. Now 1 in 3.'], ['Share of all new doctorates from American universities that', 'went to students on temporary visas'])
    x0, x1, y0, y1 = 280, 2760, 3070, 1230; X = lambda y: x0 + (y - 1975) * (x1 - x0) / 50; V = lambda p: y0 - p * (y0 - y1) / 40
    for p in (0, 10, 20, 30, 40): c.d.rectangle([x0, V(p) - 2, x1, V(p) + 1], fill=LINE); c.t(x0 - 30, V(p), f'{p}%', 78, MUTE, 400, 'rm')
    pts = [(X(y), V(pct(y))) for y in Y]; c.d.polygon([(x0, y0)] + pts + [(x1, y0)], fill=SOFT); c.d.line(pts, fill=ACC, width=24, joint='curve')
    for x, z in pts: c.d.ellipse([x - 15, z - 15, x + 15, z + 15], fill=ACC)
    for y in (1975, 2025): x, z = X(y), V(pct(y)); c.d.ellipse([x - 36, z - 36, x + 36, z + 36], fill=ACCT)
    for y in (1975, 1990, 2007, 2025): b = y in (1975, 2025); c.t(X(y), y0 + 35, str(y), 84, INK if b else MUTE, 700 if b else 400, 'ma')
    c.t(X(1975) + 20, V(22.8), '1 in 9', 250, INK, 700, 'ls'); c.t(X(1975) + 30, V(22.8) + 110, 'in 1975', 92, INK2, 600, 'ls')
    c.t(X(2025) - 60, V(11), '1 in 3', 250, ACCT, 700, 'rs'); c.t(X(2025) - 60, V(11) + 110, 'in 2025', 92, INK2, 600, 'rs')
    c.foot(3245, ['Every year. Citizenship was recorded more completely from 1990 on.', 'Source: Survey of Earned Doctorates, National Science Foundation.']); c.save('CARD.png')
SHORT = {'Computer and information sciences': 'Computer science*', 'Mathematics and statistics': 'Math and statistics', 'Agricultural sciences and natural resources': 'Agriculture', 'Other non-science and engineering': 'Other fields', 'Geosciences, atmospheric, and ocean sciences': 'Earth, air and ocean', 'Biological and biomedical sciences': 'Biology', 'Humanities and arts': 'Humanities and arts'}
def card2():
    c = Card(3750); c.head('United States, 1975 and 2025', ['Foreign students earn half of new', 'engineering PhDs. It was 27%.'], ['Share of new doctorates that went to students on temporary visas'])
    x0, x1, top, step = 1130, 2740, 1180, 143; X = lambda p: x0 + p * (x1 - x0) / 60; bot = top + step * len(FIELDS)
    for p in (0, 20, 40, 60): c.d.rectangle([X(p) - 2, top - 30, X(p) + 1, bot - 20], fill=LINE); c.t(X(p), top - 55, f'{p}%', 74, MUTE, 400, 'ms')
    for i, (f, (a, p, q, _, _)) in enumerate(FIELDS.items()):
        y = top + step * i + 50; b = f == 'Engineering'; c.t(x0 - 60, y, SHORT.get(f, f), 80, INK if b else INK2, 700 if b else 400, 'rm')
        c.d.rectangle([X(p), y - 9, X(q), y + 8], fill=ACC if b else '#e3b29e'); c.d.ellipse([X(p) - 27, y - 27, X(p) + 27, y + 27], fill=MUTE); c.d.ellipse([X(q) - 33, y - 33, X(q) + 33, y + 33], fill=ACCT)
        c.t(X(q) + 55, y, f'{q:.0f}%', 84, ACCT if b else INK2, 700 if b else 600, 'lm')
    y = bot + 45; c.d.ellipse([L, y - 27, L + 54, y + 27], fill=MUTE); c.t(L + 80, y, '1975', 80, INK2, 600, 'lm'); c.d.ellipse([L + 360, y - 33, L + 426, y + 33], fill=ACCT); c.t(L + 455, y, '2025', 80, INK2, 600, 'lm')
    c.foot(y + 90, ['* Computer science: from 1978, the first year with a number.', 'Source: Survey of Earned Doctorates, National Science Foundation.']); c.save('CARD_2.png')
card1(); card2()
