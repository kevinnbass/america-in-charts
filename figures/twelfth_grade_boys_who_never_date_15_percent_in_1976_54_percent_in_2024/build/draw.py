#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, YEARS, NEVER, OUT, nyu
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
        for l in sub: s.t(L, y, l, 90, INK2); y += 115
        return y
    def foot(s, y, src):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 40
        for l in src: s.t(L, y, l, 70, MUTE); y += 90
        s.i = s.i.crop((0, 0, W, y + 40)); s.h = y + 40
    def save(s, n): assert s.h <= 1.25 * W, s.h; s.i.save(f'{ROOT}/{n}', optimize=True)
def line(s, name, kick, title, sub, foot, top, grid, first, last):
    c = Card(3750); c.head(kick, title, sub); x0, x1, y0, y1 = 280, 2750, 3060, 1120; X = lambda y: x0 + (y - 1976) * (x1 - x0) / 48; Y = lambda p: y0 - p * (y0 - y1) / top
    for p in grid: c.d.rectangle([x0, Y(p) - 2, x1, Y(p) + 1], fill=LINE); c.t(x0 - 30, Y(p), f'{p}%', 78, MUTE, 400, 'rm')
    pts = [(X(y), Y(p)) for y, p in s.items()]; c.d.polygon([(x0, y0)] + pts + [(x1, y0)], fill=SOFT); c.d.line(pts, fill=ACC, width=24, joint='curve')
    for y in (1976, 2024): x, z = X(y), Y(s[y]); c.d.ellipse([x - 36, z - 36, x + 36, z + 36], fill=ACCT)
    for y in (1976, 1990, 2007, 2024): b = y in (1976, 2024); c.t(X(y), y0 + 35, str(y), 84, INK if b else MUTE, 700 if b else 400, 'ma')
    for (y, base, a, x, col) in ((1976, first, 'ls', x0 + 10, INK), (2024, last, 'rs', x1 + 60, ACCT)):
        z = Y(base); w = 560
        for p in grid:
            if z - 300 < Y(p) < z + 30: c.d.rectangle([x - 30 if a == 'ls' else x - w, Y(p) - 10, x + w if a == 'ls' else x1 + 1, Y(p) + 10], fill=PAPER)
        c.t(x, z - 100, f'{s[y]:.0f}%', 250, col, 700, a); c.t(x, z, f'in {y}', 92, INK2, 600, a)
    c.foot(3235, foot); c.save(name)
SRC = 'Source: Monitoring the Future, University of Michigan; V. Singh, NYU.'
line(nyu(NEVER), 'CARD.png', 'United States, 12th grade, 1976 to 2024', ['Boys who never date:', '15% in 1976, 54% in 2024'], ['Share of 12th-grade boys who never go out with a date'], ['Every year. National school survey, 3,058 boys in 2024.', SRC], 72, (0, 20, 40, 60), 20.5, 62.5)
line(nyu(OUT), 'CARD_2.png', 'United States, 12th grade, 1976 to 2024', ['Boys out 3 evenings a week:', '57% in 1976, 29% in 2024'], ['Share of 12th-grade boys who go out for fun', 'three or more evenings a week'], ['Every year. National school survey, 3,082 boys in 2024.', SRC], 80, (0, 20, 40, 60), 62, 49.5)
