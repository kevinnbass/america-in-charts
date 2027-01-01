#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, OUT, REM, OPEN
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, SOFT, GREY = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#f1dcd2', '#bdb7aa'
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
def card():
    c = Card(3750); c.head('ICE, the U.S. deportation agency', ['Final deportation orders', 'outnumbered six years of removals'], ['People with a final order who were not in ICE detention on', 'September 30, 2024, against all ICE removals since October 2018'])
    base, k = 2870, 1450 / OUT; H = lambda n: n * k
    c.d.rectangle([L, base - H(OUT), L + 650, base], fill=ACCT); c.t(L, base - H(OUT) - 45, f'{OUT:,}', 230, ACCT, 700, 'ls')
    c.t(L, base + 30, 'final orders, not detained', 84, INK, 600)
    x, w, y = 1330, 650, base; who = {2019: 'Trump', 2020: 'Trump', 2021: 'Trump, Biden', 2022: 'Biden', 2023: 'Biden', 2024: 'Biden'}
    for i, (yr, n) in enumerate(sorted(REM.items())):
        top = y - H(n); c.d.rectangle([x, top + 3, x + w, y - 3], fill=INK2 if i % 2 == 0 else MUTE); m = (top + y) / 2
        c.t(x + w + 40, m, str(yr), 66, INK, 700, 'lm'); c.t(x + w + 490, m, f'{n:,}', 66, INK2, 600, 'rm'); c.t(x + w + 530, m, who[yr], 56, MUTE, 400, 'lm'); y = top
    c.t(x, y - 45, f'{sum(REM.values()):,}', 190, INK, 700, 'ls'); c.t(x, base + 30, 'ICE removals, six years together', 84, INK, 600)
    c.d.rectangle([L, base, R, base + 4], fill=GREY)
    c.foot(3060, ['Can include people who by law cannot be sent home, are in other custody or have left.', 'Removals are events and include returns. Fiscal years run from October to September.', 'Source: ICE, Fiscal Year 2024 Annual Report, figures 20 and 23.']); c.save('CARD.png')
def card_2():
    c = Card(3750); c.head('U.S. southwest border, fiscal years 2014 to 2023', ['Border stops left 662,670 removal', 'orders that were not carried out'], ['Orders still not carried out on December 31, 2023, by the fiscal year', 'in which the person was stopped at the border'])
    base, top = 2860, 1330; g = (R - L) / len(OPEN); b = 220; k = (base - top) / max(OPEN.values())
    for i, (y, n) in enumerate(OPEN.items()):
        m = L + g * (i + .5); c.d.rectangle([m - b / 2, base - n * k, m + b / 2, base], fill=ACC)
        c.t(m, base - n * k - 25, f'{n:,}', 66, INK, 700, 'ms'); c.t(m, base + 30, str(y), 84, INK2, 600, 'ma')
    c.d.rectangle([L, base, R, base + 4], fill=GREY)
    c.foot(3060, ['Border stops, not people, rounded to tens. An order can come years after the stop.', 'Later years had less time to get an order. No confirmed departure; some may have left.', 'Source: Homeland Security, FY 2023 Enforcement Lifecycle Report, appendix tables.']); c.save('CARD_2.png')
card(); card_2()
