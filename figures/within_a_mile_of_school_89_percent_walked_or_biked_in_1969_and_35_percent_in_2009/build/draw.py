#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, ROAD, T3, printed, share, near17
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
    c = Card(3750); y = c.head('United States, children aged 5 to 14', ['The same mile to school,', 'and most children', 'no longer walked it'], ['Of the children who lived within a mile of school,', 'how many usually walked or biked there'])
    base, top = 3020, y + 330; tall = base - top; b = 640; g = (R - L) / 3
    vals = [(1969, printed((T3, '1969 | less than 1 mile | walk or bicycle')), PALE, INK), (2009, printed((T3, '2009 | less than 1 mile | walk or bicycle')), ACCT, ACCT), (2017, share(2017, near17)[0], ACC, ACC)]
    for i, (yr, p, col, ink) in enumerate(vals):
        m = L + g * (i + .5); h = tall * p / 88.6
        c.d.rectangle([m - b / 2, base - h, m + b / 2, base], fill=col); c.t(m, base - h - 30, f'{p:.0f}%', 250, ink, 700, 'ms'); c.t(m, base + 30, str(yr), 104, INK, 700, 'ma')
    c.d.rectangle([L, base, R, base + 4], fill=GREY)
    c.foot(3200, ['Source: federal travel survey. 1969 and 2009 as published in 2011, 2017 counted here', 'from the public file. In 2022 and 2025 the survey has only the miles of each trip: of the', 'trips from home to school under a mile, 35% were walked or biked in both years.']); c.save('CARD.png')
def card2():
    c = Card(3750); a, z = ROAD[0], ROAD[-1]
    c.head('United States, children under 13', ['Traffic killed 1,632 children', 'on foot in 1975, 138 in 2024'], ['Children under 13 killed on foot in crashes with motor vehicles,', 'every year from 1975 to 2024'])
    x0, x1, base, top = 330, R, 2960, 1240; s = (x1 - x0) / len(ROAD); Y = lambda v: base - v * (base - top) / 1700
    for v in (0, 500, 1000, 1500): c.d.rectangle([x0, Y(v) - 2, x1, Y(v) + 1], fill=LINE); c.t(x0 - 30, Y(v), f'{v:,}', 78, MUTE, 400, 'rm')
    for i, r in enumerate(ROAD):
        e = r in (a, z); c.d.rectangle([x0 + i * s + 6, Y(r['on_foot']), x0 + (i + 1) * s - 6, base], fill=ACCT if e else ACC)
        if r['year'] in (1975, 1990, 2005, 2024): c.t(x0 + (i + .5) * s, base + 35, str(r['year']), 84, INK if e else MUTE, 700 if e else 400, 'ma')
    c.t(x0 + 560, Y(1230), f"{a['on_foot']:,}", 250, INK, 700, 'ls'); c.t(x0 + 570, Y(1230) + 110, 'in 1975', 92, INK2, 600, 'ls')
    c.t(R - 10, Y(740), str(z['on_foot']), 250, ACCT, 700, 'rs'); c.t(R - 20, Y(740) + 110, 'in 2024', 92, INK2, 600, 'rs')
    c.foot(3135, ['Deaths, not danger per mile walked: fewer children walked, too. Source: Insurance', 'Institute for Highway Safety, June 2026, from the federal count of deadly crashes.']); c.save('CARD_2.png')
card1(); card2()
