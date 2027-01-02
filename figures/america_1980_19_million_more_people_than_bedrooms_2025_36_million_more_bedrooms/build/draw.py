#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, series, who
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, SOFT, PALE, GREY = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#f1dcd2', '#e9b9a5', '#bdb7aa'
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
    S = series(); c = Card(3750)
    c.head('United States, lived-in homes, 1980 to 2025', ['America in 2025: 36 million', 'more bedrooms than people'], ['People living in homes and the bedrooms in those homes,', 'in millions'])
    x0, x1, y0, y1 = 330, 2740, 2900, 1010; X = lambda y: x0 + (y - 1980) * (x1 - x0) / 45; Y = lambda p: y0 - p * (y0 - y1) / 400
    for p in (0, 100, 200, 300, 400): c.d.rectangle([x0 + (620 if p == 100 else 0), Y(p) - 2, x1 - (680 if p == 100 else 0), Y(p) + 1], fill=LINE); c.t(x0 - 50, Y(p), str(p), 78, MUTE, 400, 'rm')
    ppl = [(X(y), Y(p / 1e6)) for y, (p, b) in S.items()]; bed = [(X(y), Y(b / 1e6)) for y, (p, b) in S.items()]; i = list(S).index(2000)
    c.d.polygon(ppl[:i + 1] + bed[:i + 1][::-1], fill='#dcd8cc'); c.d.polygon(ppl[i:] + bed[i:][::-1], fill=PALE)
    for pts, col, dot in ((ppl, INK2, INK), (bed, ACC, ACCT)):
        c.d.line(pts, fill=col, width=22, joint='curve')
        for x, y in pts: c.d.ellipse([x - 15, y - 15, x + 15, y + 15], fill=col)
        for x, y in (pts[0], pts[-1]): c.d.ellipse([x - 32, y - 32, x + 32, y + 32], fill=dot)
    for y in (1980, 1990, 2000, 2010, 2025): b = y in (1980, 2025); c.t(X(y), y0 + 35, str(y), 84, INK if b else MUTE, 700 if b else 400, 'ma')
    (p0, b0), (p1, b1) = S[1980], S[2025]; m = lambda v: f'{v / 1e6:.0f}'
    c.t(X(1980) - 30, Y(p0 / 1e6) - 130, f'{m(p0)} people', 96, INK, 700, 'ls'); c.t(X(1980) - 30, Y(b0 / 1e6) + 60, f'{m(b0)} bedrooms', 96, ACCT, 700, 'lt')
    c.t(X(2025) + 40, Y(b1 / 1e6) - 60, f'{m(b1)} bedrooms', 96, ACCT, 700, 'rs'); c.t(X(2025) + 40, Y(p1 / 1e6) + 115, f'{m(p1)} people', 96, INK, 700, 'rt')
    c.t(X(1996), Y(S[2000][1] / 1e6) - 130, '2000: one for each', 84, INK2, 600, 'ms')
    c.t(X(1980) + 40, Y(62), m(p0 - b0), 250, INK, 700, 'ls'); c.t(X(1980) + 50, Y(62) + 100, 'million more', 84, INK2, 600, 'ls'); c.t(X(1980) + 50, Y(62) + 195, 'people, 1980', 84, INK2, 600, 'ls')
    c.t(X(2025) - 20, Y(62), m(b1 - p1), 250, ACCT, 700, 'rs'); c.t(X(2025) - 30, Y(62) + 100, 'million more', 84, INK2, 600, 'rs'); c.t(X(2025) - 30, Y(62) + 195, 'bedrooms, 2025', 84, INK2, 600, 'rs')
    c.foot(3065, ['Empty homes left out. More than five bedrooms count as five. The 1980 census asked', "for rooms used mainly for sleeping, now it's rooms that would be listed as bedrooms.", 'Source: Census Bureau, censuses 1980 to 2000, surveys 2010 to 2025 (none in 2020).']); c.save('CARD.png')
def card2():
    O = who(); c = Card(3750); c.head('United States, homes with four or more bedrooms', ['In big homes, people living alone', 'outnumber big families 3 to 1'], ['Homes with four or more bedrooms, by who lives there'])
    base, tall = 2700, 1480; g = (R - L) / 2; b = 440
    for i, (k, l) in enumerate((('one_person_lives_there', ('One person, alone', 'about half are 65 or older, then and now')), ('a_family_with_4_or_more_children', ('A family with four', 'or more children under 18')))):
        mid = L + g * (i + .5)
        for j, (x, col, ink) in enumerate(((mid - b - 14, PALE, INK2), (mid + 14, ACCT, ACCT))):
            v = O[k][j]; h = v / 3.5e6 * tall; c.d.rectangle([x, base - h, x + b, base], fill=col); c.t(x + b / 2, base - h - 28, f'{v / 1e6:.1f} million' if v > 995000 else f'{round(v, -3):,}', 98, ink, 700, 'ms'); c.t(x + b / 2, base + 28, ('1980', '2020-2024')[j], 84, INK if j else MUTE, 700 if j else 400, 'ma')
        for j, t in enumerate(l): c.t(mid, base + 165 + 98 * j, t, 84 if j == 0 else 66, INK, 600 if j == 0 else 400, 'ma')
    c.d.rectangle([L, base, R, base + 4], fill=GREY)
    c.foot(3100, ['Lived-in homes. Children are those of the head of the home, living there.', 'There were 11 million such homes in 1980 and 30 million in 2020-2024.', 'Source: Census Bureau, 1980 census and American Community Survey, samples.']); c.save('CARD_2.png')
card1(); card2()
