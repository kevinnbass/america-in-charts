#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, YEARS, LIM, SV, PERIODS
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
    c = Card(3750); c.head('United States, the DEA\'s yearly limit', ["Washington let Ritalin's limit go", 'from 1,768 kilograms to 69,503'], ["The most of Ritalin's ingredient that drug makers may produce", 'for sale in a year, in kilograms, 1990 to 2026'])
    x0, x1, y0, y1 = 330, R, 2960, 1230; w = (x1 - x0) / len(YEARS); Y = lambda v: y0 - v * (y0 - y1) / 100000
    for v in (0, 25000, 50000, 75000, 100000): c.d.rectangle([x0, Y(v) - 2, x1, Y(v) + 1], fill=LINE); c.t(x0 - 25, Y(v), f'{v:,}', 66, MUTE, 400, 'rm')
    for i, y in enumerate(YEARS):
        v, how = LIM[y]; col = ACCT if y in (1990, 2026) else PALE if how == 'chart' else ACC; c.d.rectangle([x0 + i * w + 7, Y(v), x0 + (i + 1) * w - 7, y0], fill=col)
    mid = lambda y: x0 + (YEARS.index(y) + .5) * w
    for y in (1990, 2000, 2010, 2026): b = y in (1990, 2026); c.t(min(max(mid(y), x0 + 60), R - 95), y0 + 35, str(y), 84, INK if b else MUTE, 700 if b else 400, 'ma')
    c.t(x0 + 20, Y(33500), '1,768', 250, INK, 700, 'ls'); c.t(x0 + 30, Y(33500) + 110, 'kilograms in 1990', 92, INK2, 600, 'ls')
    c.t(R, Y(78500), '69,503', 190, ACCT, 700, 'rs'); c.t(R, Y(78500) + 92, 'in 2026', 80, INK2, 600, 'rs')
    c.t(mid(2012) - 40, Y(94000), '96,750 from 2013 to 2015', 78, INK2, 600, 'rs')
    c.foot(3135, ['A limit, not what anybody swallowed. It covers adults and exports, too. Since 2021 the', 'DEA counts apart what is turned into another drug, and that is not in the bars.', 'Pale: read off a DEA chart. Source: DEA, Federal Register; General Accounting Office.']); c.save('CARD.png')
def card2():
    c = Card(3750); a, z = '1997-1999', '2016-2018'
    c.head('United States, National Health Interview Survey', ['One boy in ten had an ADHD', 'diagnosis. Then one in seven.'], ['Children whose parents said that a doctor or other health', 'professional had told them so'])
    base, tall = 2800, 1420; g = (R - L) / 2; b = 430
    for i, (s, l) in enumerate((('Male', 'Boys'), ('Female', 'Girls'))):
        mid = L + g * (i + .5)
        for y, x, col, ink in ((a, mid - b - 15, PALE, INK2), (z, mid + 15, ACCT, ACCT)):
            p = SV[s, y]; h = p / 16 * tall; c.d.rectangle([x, base - h, x + b, base], fill=col); c.t(x + b / 2, base - h - 28, f'{p}%', 170, ink, 700, 'ms'); c.t(x + b / 2, base + 28, y[:5] + y[7:], 84, INK2, 400, 'ma')
        c.t(mid, base + 150, l, 110, INK, 700, 'ma')
    c.d.rectangle([L, base, R, base + 4], fill=GREY)
    c.foot(3130, ['Parents\' reports, not a medical test. Source: National Center for Health Statistics,', 'National Health Interview Survey, averages of three years.']); c.save('CARD_2.png')
card1(); card2()
