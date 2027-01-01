#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, gpa, older, scores, credits, quarters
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
def card1():
    m, o, k = gpa(), older(), credits(); c = Card(3750)
    y = c.head('United States, high school graduates', ['High school math GPA rose', f'from {m[1990]} to {m[2019]}'], ['Average grade in math courses, by year of graduation.', 'An A counts 4, a B 3, a C 2, a D 1, an F 0.'])
    x0, x1, y0, y1 = 330, R, y + 1750, y + 110; Y = lambda v: y0 - float(v) * (y0 - y1) / 4; X = lambda t: 590 + (t - 1990) * (2605 - 590) / 29; b = 235
    for v, g in enumerate('FDCBA'): c.d.rectangle([x0, Y(v) - 2, x1, Y(v) + 1], fill=LINE); c.t(L + 30, Y(v), g, 84, MUTE, 400, 'mm'); c.t(x0 - 40, Y(v), str(v), 84, MUTE, 400, 'rm')
    for t, v in m.items():
        e = t in (1990, 2019); col = ACCT if t == 2019 else INK2 if e else SOFT; c.d.rectangle([X(t) - b, Y(v), X(t) + b, y0], fill=col); c.d.rectangle([X(t) - b - 20, Y(v) - (230 if e else 150), X(t) + b + 20, Y(v) - 1], fill=PAPER)
        c.t(X(t), Y(v) - 34, str(v), 240 if e else 130, ACCT if t == 2019 else INK if e else MUTE, 700 if e else 500, 'ms')
        c.t(X(t), y0 + 35, str(t) + ('*' if t == 2019 else ''), 96, INK if e else MUTE, 700 if e else 400, 'ma')
    c.d.rectangle([x0, y0, x1, y0 + 4], fill=GREY)
    c.foot(int(y0) + 185, [f'They also took more math: {k[1990]} credits in 1990, {k[2019]} in 2019.', f'1994, 1998 and 2005 are in an older series only: {o[1994]}, {o[1998]}, {o[2005]}.', '* New course codes. Earlier classes were recoded to match.', 'Standard or honors diploma, no dropouts. 2019 is the latest study. Source: NCES.']); c.save('CARD.png')
def card2():
    m, s, q = gpa(), scores(), quarters(); c = Card(3750)
    y = c.head('United States, high school graduates', ['Math grades went up.', 'Math scores went down.'], ['Class of 2009 against class of 2019. The scores are from the national', '12th grade math test (NAEP), for the graduates who took it.'])
    y0, y1 = y + 1560, y + 330; w = 1270; b = 265
    for x0, name, top, v, d in ((L, 'Math GPA, scale 0 to 4', 4, (m[2009], m[2019]), f'up {m[2019] - m[2009]}'), (R - w, 'Math score, scale 0 to 300', 300, (s[2009][0], s[2019][0]), f'down {s[2009][0] - s[2019][0]} points')):
        c.t(x0, y + 60, name, 92, INK2, 600); Y = lambda a: y0 - float(a) * (y0 - y1) / top
        c.d.rectangle([x0, y1 - 2, x0 + w, y1 + 1], fill=LINE); c.t(x0 + w, y1 + 20, f'top of the scale: {top}', 70, MUTE, 400, 'ra')
        for i, t in enumerate((2009, 2019)):
            x = x0 + w * (.25 + .5 * i); c.d.rectangle([x - b, Y(v[i]), x + b, y0], fill=ACCT if i else INK2); c.t(x, Y(v[i]) - 30, str(v[i]), 210, ACCT if i else INK, 700, 'ms'); c.t(x, y0 + 35, str(t), 96, INK, 700, 'ma')
        c.d.rectangle([x0, y0, x0 + w, y0 + 4], fill=GREY); c.t(x0 + w / 2, y0 + 190, d, 130, INK, 700, 'ma')
    c.foot(int(y0) + 400, ['Both changes are statistically significant. Neither says why.', f'By math grades, the bottom quarter scored {q["Bottom"][2009][0]}, then {q["Bottom"][2019][0]}. The top quarter: {q["Top"][2009][0]}, then', f'{q["Top"][2019][0]}, not significant. Against 2005, no quarter differs significantly.', 'Source: NCES, High School Transcript Study, released in 2022.']); c.save('CARD_2.png')
card1(); card2()
