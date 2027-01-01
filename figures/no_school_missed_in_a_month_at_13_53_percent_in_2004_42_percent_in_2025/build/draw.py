#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, YEARS, none, three
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACCT, SOFT, GREY = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#9a3e20', '#e9b9a5', '#bdb7aa'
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
def card(name, title, sub, share, tall, beside=False):
    """one bar for each survey, standing at its year, from zero; the years without a survey stay empty.
    beside: the last number stands to the right of its bar, because the bar before it is taller"""
    c = Card(3750); y = c.head('United States, students aged 13', title, sub); b, room, z = (170, 440, 76) if beside else (190, 0, 84); top = max(map(share, YEARS)); base = y + 270 + tall
    X = lambda yr: L + b / 2 + (yr - YEARS[0]) * (R - room - L - b) / (YEARS[-1] - YEARS[0])
    for yr in YEARS:
        v = share(yr); x = X(yr); h = v / top * tall; e = yr in (YEARS[0], YEARS[-1])
        c.d.rectangle([x - b / 2, base - h, x + b / 2, base], fill=ACCT if e else SOFT)
        if yr == YEARS[0]: c.t(L - 8, base - h - 32, f'{v:.0f}%', 210, ACCT, 700, 'ls')
        elif yr == YEARS[-1] and beside: c.t(x + b / 2 + 22, base - h - 6, f'{v:.0f}%', 210, ACCT, 700, 'lt')
        elif yr == YEARS[-1]: c.t(R + 8, base - h - 32, f'{v:.0f}%', 210, ACCT, 700, 'rs')
        else: c.t(x, base - h + 32, f'{v:.0f}%', z, INK2, 600, 'ma')
        c.t(x, base + 32, str(yr), z, INK if e else MUTE, 700 if e else 400, 'ma')
    c.d.rectangle([L, base, R, base + 4], fill=GREY)
    c.foot(int(base) + 185, ['Students’ own answers about one month. No survey in the years between the bars.', 'The 2025 survey asked at age 13 from October to December 2024.', 'Source: National Center for Education Statistics, NAEP long-term trend, reading.']); c.save(name)
card('CARD.png', ['Fewer 13-year-olds go a month', 'without missing school'], ['Share who said they missed no school day in the last month:', f'{none(2004):.0f}% in 2004, {none(2025):.0f}% in 2025'], none, 1560)
card('CARD_2.png', ['More 13-year-olds miss three', 'school days or more in a month'], ['Share who said they missed three days or more in the last month:', f'{three(2004):.0f}% in 2004, {three(2025):.0f}% in 2025'], three, 1400, True)
