#!/usr/bin/env python3
"""Draws CARD.png (boys and girls, every test, 1992 to 2024) and CARD_2.png (grades up, reading down). Needs Pillow."""
import os, sys
sys.dont_write_bytecode = True; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, BB, LINE, grades
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINEC, ACC, ACCT = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s, h): s.i = Image.new('RGB', (W, h), PAPER); s.d = ImageDraw.Draw(s.i); s.h = h
    def t(s, x, y, txt, size, col=INK, wt=400, a='la', k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col, anchor=a); b = s.d.textbbox((x, y), txt, font=f, anchor=a); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= s.h, ('text runs out', txt, b); return b
    def head(s, kick, title, sub):
        s.t(L, 95, kick.upper(), 72, MUTE, 600); s.d.rectangle([L, 205, R, 208], fill=LINEC); y = 250; z = 230
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in title) > R - L: z -= 2
        for l in title: s.t(L, y, l, z, INK, 650, k='n'); y += int(z * 1.05)
        for l in sub: s.t(L, y + 25, l, 92, INK2); y += 118
        return y + 40
    def foot(s, y, lines):
        s.d.rectangle([L, y, R, y + 3], fill=LINEC); y += 40
        for l in lines: s.t(L, y, l, 72, MUTE); y += 92
        s.i = s.i.crop((0, 0, W, y + 40)); assert s.i.size[1] <= 1.25 * W
    def line(s, pts, col, w, big, small):
        s.d.line(pts, fill=col, width=w, joint='curve')
        for i, (x, y) in enumerate(pts): z = big if i in (0, len(pts) - 1) else small; s.d.ellipse([x - z, y - z, x + z, y + z], fill=col)
    def save(s, n): s.i.save(os.path.join(ROOT, n), optimize=True); print(n, s.i.size)
def card1():
    c = Card(3750); top = c.head('American 12th graders', ['Boys below the lowest', 'reading level: 25% then,', '37% now'], ['Share of 12th graders, national reading test, 1992 to 2024'])
    X0, X1, Y0, Y1 = 330, 2330, 3030, top + 130; X = lambda y: X0 + (y - 1992) * (X1 - X0) / 32; Y = lambda p: Y0 - p * (Y0 - Y1) / 40
    for p in (0, 10, 20, 30, 40): c.d.rectangle([X0, Y(p) - 2, X1, Y(p) + 1], fill=LINEC); c.t(X0 - 62, Y(p), f'{p}%', 76, MUTE, a='rm')
    for y in (1992, 2002, 2013, 2024): e = y in (1992, 2024); c.t(X(y), Y0 + 40, str(y), 84 if e else 76, INK if e else MUTE, 700 if e else 400, 'ma')
    for s, n, col, tc, w, z1, z2 in (('Female', 'girls', INK2, INK2, 15, 150, 84), ('Male', 'boys', ACC, ACCT, 28, 220, 110)):
        v = [(y, BB[y, f, s][0]) for y, f in LINE]; c.line([(X(y), Y(p)) for y, p in v], col, w, 36 if n == 'boys' else 26, 21 if n == 'boys' else 15)
        c.t(X(1992) + (30 if n == 'boys' else 4), Y(v[0][1]) + (190 if n == 'boys' else 185), f'{v[0][1]:.0f}%', 165 if n == 'boys' else 120, tc, 700, 'ls')
        c.t(X1 + 70, Y(v[-1][1]), f'{v[-1][1]:.0f}%', z1 - 10, tc, 700, 'lm'); c.t(X1 + 76, Y(v[-1][1]) + z1 * .52, n, z2, tc, 700 if n == 'boys' else 600, 'la')
    c.foot(3220, ['Each dot is a test. The lowest level is called "Basic".', 'Source: U.S. Department of Education, NAEP reading, grade 12.']); c.save('CARD.png')
def card2():
    c = Card(3750); top = c.head('American boys at the end of high school', ["Boys' grades went up.", 'Their reading went down.'], ['Report cards on the left, the national test on the right'])
    g = grades()['Male']; v = {y: 100 - BB[y, f, 'Male'][0] for y, f in LINE}
    Y0, Y1 = 2900, top + 440
    for x0, x1, d, lo, hi, col, tc, h1, h2, fm in ((L + 60, 1330, g, 2.4, 3.2, INK2, INK2, 'Average grade', 'boys who graduated, 4 = A', '{:.2f}'), (1690, R - 60, v, 58, 80, ACC, ACCT, 'Reach the lowest level', 'boys in 12th grade, reading', '{:.0f}%')):
        ys = sorted(d); X = lambda y: x0 + (y - ys[0]) * (x1 - x0) / (ys[-1] - ys[0]); Y = lambda p: Y0 - (p - lo) * (Y0 - Y1) / (hi - lo)
        c.t(x0 - 60, top + 20, h1, 100, INK, 700); c.t(x0 - 60, top + 150, h2, 78, MUTE)
        c.d.rectangle([x0 - 60, Y0 + 90, x1 + 60, Y0 + 93], fill=LINEC); c.line([(X(y), Y(d[y])) for y in ys], col, 28, 38, 22)
        a, b = d[ys[0]], d[ys[-1]]; up = b > a
        c.t(X(ys[0]) - 40, Y(a) + (-90 if not up else 210), fm.format(a), 170, tc, 700, 'ls'); c.t(X(ys[-1]) + 40, Y(b) + (-90 if up else 250), fm.format(b), 210, tc, 700, 'rs')
        c.t(X(ys[0]) - 40, Y0 + 120, str(ys[0]), 90, INK, 700, 'la'); c.t(X(ys[-1]) + 40, Y0 + 120, str(ys[-1]), 90, INK, 700, 'ra')
    c.foot(3200, ['Each chart has its own scale, and neither starts at zero.', 'Source: U.S. Department of Education, transcript study and NAEP reading.']); c.save('CARD_2.png')
card1(); card2()
