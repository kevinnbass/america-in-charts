#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
from decimal import Decimal, ROUND_HALF_UP
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, BLIND, TEACHER, COUNTRIES, F
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, SOFT, GREY = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#f1dcd2', '#bdb7aa'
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
TWO = lambda v: str(abs(Decimal(str(round(v, 4)))).quantize(Decimal('0.01'), ROUND_HALF_UP))  # 0.075 is 0.08, as in school
SIGN = lambda v: ('+' if v > 0 else '\u2212') + TWO(v)
def card1():
    c = Card(3750); y = c.head('France, sixth graders, math', ['Graded blind, boys led in math.', 'Graded by their teacher, girls did.'], ['Average math score of boys and girls. The line is the average of all pupils.'])
    z0, k = y + 1010, 590 / 0.09
    for x0, q, a, b in ((L, BLIND, 'Graded blind', 'The graders saw no names'), (1560, TEACHER, 'Graded by their teacher', 'The same pupils, the same fall')):
        c.t(x0, y + 70, a, 112, INK, 700); c.t(x0, y + 205, b, 80, INK2)
        for i, (who, col) in enumerate((('boys', ACCT), ('girls', GREY))):
            v = F(q, who); x = x0 + 60 + i * 620; e = z0 - v * k; c.d.rectangle([x, min(z0, e), x + 520, max(z0, e)], fill=col)
            up = v > 0; c.t(x + 260, z0 + (-v * k) / 2, SIGN(v), 168, PAPER if who == 'boys' else INK, 700, 'mm')
            c.t(x + 260, z0 + (45 if up else -45), who.capitalize(), 116, ACCT if who == 'boys' else INK2, 700, 'ma' if up else 'ms')
        c.d.rectangle([x0, z0 - 4, x0 + 1260, z0 + 4], fill=INK)
    c.foot(z0 + 700, ['4,490 pupils in 35 middle schools, most of them in poor areas. In standard', 'deviations: both gaps are modest. In French class girls led both ways.', 'Source: Camille Terrier, Economics of Education Review 77 (2020), Table 1.']); c.save('CARD.png')
def card2():
    c = Card(3750); y = c.head('Math test and math grade', ['In three countries, the math', 'lead flipped to the girls'], ['Who was ahead on the test, and who in the grades from the teacher'])
    m, k = 1500, 1050 / 0.20; y += 70; c.t(m - 50, y, 'Girls ahead', 92, INK2, 700, 'ra'); c.t(m + 50, y, 'Boys ahead', 92, ACCT, 700, 'la'); y += 170; top = y
    for name, who, a, b in COUNTRIES:
        c.t(L, y, name, 104, INK, 700); c.t(R, y + 12, who, 78, MUTE, 400, 'ra'); y += 150
        for v, lab in ((a, 'Test'), (b, "Teacher's grade")):
            e = m - v * k; c.d.rectangle([min(m, e), y, max(m, e), y + 190], fill=ACCT if v < 0 else GREY)
            c.t((m + e) / 2, y + 95, TWO(v), 124, PAPER if v < 0 else INK, 700, 'mm')
            if v < 0: c.t(m - 50, y + 95, lab, 88, INK, 600, 'rm')
            else: c.t(m + 50, y + 95, lab, 88, INK, 600, 'lm')
            y += 210
        y += 75
    c.d.rectangle([m - 4, top + 130, m + 4, y - 80], fill=INK)
    c.foot(y, ['In standard deviations. In France and Germany the test graders saw no names.', 'Denmark is different: in high school math, teachers graded boys more kindly.', 'Sources: Terrier 2020; Otten 2026; Cornwell and others 2011; Sievertsen 2022.']); c.save('CARD_2.png')
card1(); card2()
