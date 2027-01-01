#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, YEARS, tests, no, TESTS, NO, USED, PLACES
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, SOFT, GREY = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#f1dcd2', '#d3cdc0'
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
    def save(s, n): assert s.h <= 1.25 * W, s.h; s.i.save(f'{ROOT}/{n}', optimize=True); print(n, s.i.size)
def card1():
    c = Card(3750)
    y = c.head('Southwest border, 2021 to 2024', [f'Only {USED} of {PLACES} border posts', 'used the DNA test for parents'], ["The test shows if an adult is a child's biological parent.", 'Each square is one Border Patrol station or border crossing.']) + 90
    n, gap = 19, 24; w = (R - L - gap * (n - 1)) / n; assert PLACES % n == 0
    for i in range(PLACES):
        x, z = L + (i % n) * (w + gap), y + (i // n) * (w + gap); c.d.rounded_rectangle([x, z, x + w, z + w], 14, fill=ACCT if i < USED else GREY)
    y += int(5 * (w + gap)) + 50
    b = c.t(L, y, str(USED), 300, ACCT, 700); c.t(b[2] + 45, b[3], 'used it', 110, INK2, 600, 'ls')
    b = c.t(1390, y, str(PLACES - USED), 300, INK, 700); c.t(b[2] + 45, b[3], "didn't", 110, INK2, 600, 'ls')
    c.foot(y + 420, ['Agents tested on suspicion, and only if the adult agreed. Officials in Tucson', 'said that interviews were enough. Squares are not in the order of a map.', 'Source: Homeland Security inspector general, July 17, 2025, p. 6.']); c.save('CARD.png')
def card2():
    c = Card(3750)
    top = c.head('U.S. border agency, September 2021 to September 2024', [f'{NO} of {TESTS} DNA tests found', "the adult wasn't the parent"], ['Tests for a biological parent, by fiscal year.', 'The red part: the adult was not the biological parent.']) + 190
    base = top + 1400; Y = lambda v: base - v * (base - top) / 210; w = 470; step = (R - L - w) / 3
    c.d.rectangle([L, base - 2, R, base + 1], fill=LINE)
    for i, y in enumerate(YEARS):
        x = L + i * step; t, n = tests(y), no(y); c.d.rectangle([x, Y(t), x + w, base], fill=GREY)
        if n: c.d.rectangle([x, Y(n), x + w, base], fill=ACCT)
        c.t(x + w / 2, Y(t) - 30, str(t), 150, INK, 700, 'ms'); c.t(x + w / 2, base + 40, y, 92, INK, 700, 'ma')
        c.t(x + w / 2, base + 165, f'{n} not the', 84, ACCT, 700, 'ma'); c.t(x + w / 2, base + 260, 'parent', 84, ACCT, 700, 'ma')
    c.foot(base + 420, ['2021: from September 12 only. Agents tested on suspicion, so this is no', "rate for all families. An adult who isn't the parent can still be a relative or a guardian.", 'Source: Homeland Security inspector general, July 17, 2025, pp. 5-6.']); c.save('CARD_2.png')
card1(); card2()
