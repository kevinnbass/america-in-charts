#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, groups, yearly
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, SOFT, GREY = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#e9b9a5', '#bdb7aa'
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
def card1():
    g = [x for x in groups() if x[0] >= 1976]; n = len(g); c = Card(3750); y = c.head('Sweden, first births 1976 to 2015', ['Swedish mothers lose less pay', 'than they did in the 1970s']); s = (R - L) / n; b = s * .78
    def row(y, label, vals, fmt, top, dark, light, tall):
        c.t(L, y, label, 92, INK2, 600); base = y + 300 + tall
        for i, v in enumerate(vals):
            e = i in (0, n - 1); x = L + s * i + (s - b) / 2; h = v / top * tall; c.d.rectangle([x, base - h, x + b, base], fill=dark if e else light)
            c.t(x + b / 2, base - h - 22, fmt(v), 128 if e else 84, dark if e else MUTE, 700 if e else 400, 'ms')
        c.d.rectangle([L, base, R, base + 4], fill=GREY); return base
    y = row(y + 40, 'Pay a mother lost over the ten years after her first child', [x[1] for x in g], lambda v: f'{v:.0f}%', 51.3, ACCT, SOFT, 1300)
    for i, x in enumerate(g): e = i in (0, n - 1); c.t(L + s * i + s / 2, y + 30, f'{x[0]}', 84, INK if e else MUTE, 700 if e else 400, 'ma'); c.t(L + s * i + s / 2, y + 122, f'to {x[0] + 4}', 76, INK if e else MUTE, 600 if e else 400, 'ma')
    c.foot(y + 250, ['Average loss against what she would have earned. Leave benefits not counted.', 'Most numbers are measured from the graph. Source: Sundberg, IFAU 2024, figure 4.']); c.save('CARD_2.png')
def card2():
    m = yearly(); c = Card(3750); c.head('Sweden, 1960 to 2025', ['Paid leave. Cheap day care.', 'Lowest birth rate since 1960.'], ['Children per woman at the birth rates of each year'])
    x0, x1, y0, y1 = 280, 2750, 2960, 1180; X = lambda y: x0 + (y - 1960) * (x1 - x0) / 65; Y = lambda p: y0 - p * (y0 - y1) / 2.5
    for p in (0, .5, 1, 1.5, 2, 2.5): c.d.rectangle([x0, Y(p) - 2, x1, Y(p) + 1], fill=LINE); c.t(x0 - 30, Y(p), f'{p:g}', 78, MUTE, 400, 'rm')
    pts = [(X(y), Y(p)) for y, p in sorted(m.items())]; c.d.polygon([(x0, y0)] + pts + [(x1, y0)], fill='#f1dcd2')
    for y, l in ((1974, ('Paid leave', 'for both', 'parents')), (2002, ('Day care', 'fees capped'))):
        x = X(y); c.d.rectangle([x - 3, Y(m[y]), x + 3, y0], fill=INK2); c.t(x + 35, Y(1.02), str(y), 110, INK, 700, 'ls')
        for i, t in enumerate(l): c.t(x + 35, Y(1.02) + 100 + 96 * i, t, 84, INK2, 600, 'ls')
    c.d.line(pts, fill=ACC, width=24, joint='curve')
    for y in (1960, 1974, 2002, 2025): r = 36 if y in (1960, 2025) else 26; c.d.ellipse([X(y) - r, Y(m[y]) - r, X(y) + r, Y(m[y]) + r], fill=ACCT if y in (1960, 2025) else INK2)
    for y in (1960, 1980, 2000, 2025): e = y in (1960, 2025); c.t(X(y), y0 + 35, str(y), 84, INK if e else MUTE, 700 if e else 400, 'ma')
    c.t(X(2025) + 50, Y(2.2), f'{m[2025]:.2f}', 250, ACCT, 700, 'rs'); c.t(X(2025) + 40, Y(2.2) + 110, 'in 2025', 92, INK2, 600, 'rs')
    c.foot(3135, ['Sources: World Bank to 2024, Statistics Sweden for 2025;', 'years of the reforms: Sundberg, IFAU 2024, and Mörk and others, IFAU 2008.']); c.save('CARD.png')
card1(); card2()
