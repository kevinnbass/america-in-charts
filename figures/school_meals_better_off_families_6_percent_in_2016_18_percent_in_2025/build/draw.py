#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import POOR, ROOT, TOP, YEARS, share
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
    m = {y: share(y) for y in YEARS}; c = Card(3750)
    y = c.head('United States, children aged 6 to 17', ['Free or reduced-cost school', 'meals in better-off families:', '6% then, 18% now'], ['Share of children whose family got them in the past 12 months.', 'Better-off: income at least four times the poverty line.'])
    assert [round(m[k]) for k in (2016, 2025)] == [6, 18]
    x0, x1, y1 = 280, 2750, y + 190; y0 = y1 + 1560; X = lambda y: x0 + (y - 2016) * (x1 - x0) / 9; Y = lambda p: y0 - p * (y0 - y1) / 25
    for p in (0, 5, 10, 15, 20, 25): c.d.rectangle([x0, Y(p) - 2, x1, Y(p) + 1], fill=LINE); c.t(x0 - 30, Y(p), f'{p}%', 78, MUTE, 400, 'rm')
    pts = [(X(y), Y(p)) for y, p in m.items()]; c.d.polygon([(x0, y0)] + pts + [(x1, y0)], fill=SOFT); x = X(2021.5)
    for z in range(int(Y(25)), int(y0), 44): c.d.rectangle([x - 3, z, x + 3, z + 24], fill=MUTE)
    for i, t in enumerate(('From 2022 the form asks', 'about school meal debit', 'or EBT cards separately')): c.t(x - 35, Y(24.2) + 92 * i, t, 76, INK2, 400, 'ra')
    c.d.line(pts, fill=ACC, width=24, joint='curve')
    for y, p in m.items():
        b = y in (2016, 2025); r = 36 if b else 22; c.d.ellipse([X(y) - r, Y(p) - r, X(y) + r, Y(p) + r], fill=ACCT if b else ACC)
        c.t(X(y), y0 + 35, str(y), 84, INK if b else MUTE, 700 if b else 400, 'ma')
        if not b: low, left = y in (2019, 2023), y in (2020, 2021); c.t(X(y) - 30 * left, Y(p) + (50 if low else -45 + 20 * left), f'{p:.0f}%', 84, INK2, 600, 'ma' if low else 'rs' if left else 'ms')
    c.t(X(2016) + 30, Y(12), f'{m[2016]:.0f}%', 250, INK, 700, 'ls'); c.t(X(2016) + 40, Y(12) + 110, 'in 2016', 92, INK2, 600, 'ls')
    c.t(X(2025) - 30, Y(8), f'{m[2025]:.0f}%', 250, ACCT, 700, 'rs'); c.t(X(2025) - 40, Y(8) + 110, 'in 2025', 92, INK2, 600, 'rs')
    c.foot(y0 + 175, ['A caregiver answers for anyone in the family, even for one month. Some schools', 'serve all students free, whatever the income. The 2025 survey ran to March 2026.', "Source: Census Bureau, National Survey of Children's Health, counted from its files."]); c.save('CARD.png')
def card2():
    c = Card(3750); y = c.head('United States, children aged 6 to 17', ['School meal aid still reaches', 'poor families most:', '72% against 18%'], ['Share of children whose family got free or reduced-cost', 'school meals in the past 12 months'])
    v = [[share(k, b) for k in (2016, 2025)] for b in (POOR, TOP)]; assert [round(p[1]) for p in v] == [72, 18]; base = y + 1560; g = (R - L) / 2; b = 500
    for i, (p, l) in enumerate(zip(v, (('Income below', 'the poverty line'), ('Income at least four', 'times the poverty line')))):
        for j, q in enumerate(p):
            x = L + g * i + g / 2 + (j - 1) * (b + 50) + 25; h = q / 80 * 1260; c.d.rectangle([x, base - h, x + b, base], fill=ACCT if j else '#e9b9a5')
            c.t(x + b / 2, base - h - 28, f'{q:.0f}%', 200, ACCT if j else INK2, 700, 'ms'); c.t(x + b / 2, base + 32, ('2016', '2025')[j], 92, INK if j else MUTE, 700 if j else 400, 'ma')
        for j, t in enumerate(l): c.t(L + g * i + g / 2, base + 175 + 105 * j, t, 88, INK2, 600, 'ma')
    c.d.rectangle([L, base, R, base + 4], fill='#bdb7aa')
    c.foot(base + 450, ['A caregiver answers for anyone in the family, even for one month.', "Source: Census Bureau, National Survey of Children's Health, counted from its files."]); c.save('CARD_2.png')
card1(); card2()
