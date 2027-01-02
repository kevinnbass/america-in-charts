#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, N, SCHOOL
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
def bars(c, rows, top, base, full, size):
    g = (R - L) / len(rows); b = g * .62
    for i, (v, txt, col, ink, l) in enumerate(rows):
        mid = L + g * (i + .5); h = v / full * (base - top); c.d.rectangle([mid - b / 2, base - h, mid + b / 2, base], fill=col); c.t(mid, base - h - 64, txt, size, ink, 700, 'ms')
        for j, t in enumerate(l): c.t(mid, base + 40 + 104 * j, t, 92, INK if j == 0 else INK2, 700 if j == 0 else 400, 'ma')
    c.d.rectangle([L, base, R, base + 4], fill=GREY)
def card1():
    c = Card(3750); c.head('Steps a day, counted with step counters', ['Amish men averaged 18,425 steps', 'a day. American adults averaged 5,117.'], ['The Old Order Amish farm without driving cars'])
    bars(c, [(N['amish_men_steps'], f"{N['amish_men_steps']:,.0f}", ACCT, ACCT, ('Amish men', 'Ontario, Canada')), (N['amish_women_steps'], f"{N['amish_women_steps']:,.0f}", ACC, INK, ('Amish women', 'Ontario, Canada')), (N['us_adults_steps_pedometer'], f"{N['us_adults_steps_pedometer']:,.0f}", GREY, INK, ('American adults', 'in 2003'))], 1240, 2780, 18425, 210)
    c.foot(3060, ['Two studies. 98 Amish adults in one community, published 2004; 1,136 American adults.', 'Newer wrist devices count more steps: 8,818 for American adults in 2011-2014.', 'Sources: Bassett and others 2004 and 2010; Shreves and others 2026.']); c.save('CARD.png')
def card2():
    c = Card(3750); c.head('United States, kindergarten through eighth grade', ['Walked or biked to school:', '48% in 1969, 10% in 2022'], ['Share of children who usually walked or biked to school,', 'in the years shown by the government\'s travel survey'])
    bars(c, [(p, f'{p:.0f}%', ACCT if y == 1969 else PALE if y < 2022 else ACC, ACCT if y == 1969 else INK, (str(y),)) for y, p in SCHOOL], 1320, 2840, 48, 210)
    c.foot(3040, ['2022 is counted here from the survey file: 1,689 children aged 5 to 14, 9.7%.', 'The survey changed its methods over the years. Sources: National Center for', 'Safe Routes to School; Federal Highway Administration, 2022 survey.']); c.save('CARD_2.png')
card1(); card2()
