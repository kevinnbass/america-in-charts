#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, YEARS, SHARE, SIZES, OLD, NEW, r0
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
    c = Card(3900); y = c.head('U.S. public schools, 1999–2000 to 2021–22', ['19% of public schools', 'used security cameras.', 'By 2021–22, 93% did.'], ['Share of public schools that said they used', 'one or more security cameras to monitor the school'])
    tall = 1560; base = y + 200 + tall; b = 176; step = (R - L - b) / 22; H = lambda p: float(p) / 100 * tall
    for q in YEARS:
        e = q in (YEARS[0], YEARS[-1]); x = L + step * (int(q[:4]) - 1999); h = H(SHARE[q]); m = x + b / 2; other = q == '2013-14'
        c.d.rectangle([x, base - h, x + b, base], fill=ACCT if e else SOFT)
        if other:  # another survey: only an outline
            c.d.rectangle([x, base - h, x + b, base], fill=PAPER, outline=ACC, width=8)
        star = {'2013-14': '*', '2019-20': '†'}.get(q, '')
        if not e: c.t(m, base - h - 24, f'{r0(SHARE[q])}%{star}', 84, INK2, 600, 'ms')
        elif q == YEARS[0]: c.t(x - 6, base - h - 30, f'{r0(SHARE[q])}%', 200, ACCT, 700, 'ls')
        else: c.t(R + 8, base - h - 150, f'{r0(SHARE[q])}%', 250, ACCT, 700, 'rs')
        c.t(m, base + 28, q[:5].replace('-', '–'), 76, INK if e else MUTE, 700 if e else 400, 'ma'); c.t(m, base + 116, q[5:], 76, INK if e else MUTE, 700 if e else 400, 'ma')
    c.d.rectangle([L, base, R, base + 4], fill=GREY)
    c.foot(base + 250, ['No column, no survey. * Another, smaller survey. † Disrupted by the pandemic.', 'The principal, or whoever knew most about school safety, answered for the school.', 'In 2021–22, 60% of the schools in the sample took part (weighted).', 'Source: National Center for Education Statistics, table 233.50 and survey manual.']); c.save('CARD.png')
def card2():
    c = Card(3750); y = c.head('U.S. public schools by number of students', ['Small schools using cameras:', '10%, then 92%'], ['Share of public schools that used security cameras']); y += 20
    for x, col, l in ((L, SOFT, '1999–2000'), (L + 640, ACCT, '2021–22')): c.d.rectangle([x, y + 12, x + 70, y + 82], fill=col); c.t(x + 95, y, l, 84, INK2, 600)
    tall = 1480; base = y + 330 + tall; g = (R - L) / 4; b = 270
    for i, s in enumerate(SIZES):
        m = L + g * (i + .5); k = i == 0
        for v, x, col, tx in ((OLD[s], m - b - 8, SOFT, INK2), (NEW[s], m + 8, ACCT, ACCT)):
            h = float(v) / 100 * tall; c.d.rectangle([x, base - h, x + b, base], fill=col); c.t(x + b / 2, base - h - 26, f'{r0(v)}%', 150 if k else 110, tx, 700 if k else 600, 'ms')
        a, z = {0: ('Under 300', 'students'), 1: ('300 to 499', ''), 2: ('500 to 999', ''), 3: ('1,000', 'or more')}[i]
        c.t(m, base + 30, a, 92, INK if k else MUTE, 700 if k else 400, 'ma'); c.t(m, base + 135, z, 92, INK if k else MUTE, 700 if k else 400, 'ma')
    c.d.rectangle([L, base, R, base + 4], fill=GREY)
    c.foot(base + 285, ['Schools are counted here, not students. What the schools reported themselves.', 'Source: National Center for Education Statistics, tables 28 and 233.60.']); c.save('CARD_2.png')
card1(); card2()
