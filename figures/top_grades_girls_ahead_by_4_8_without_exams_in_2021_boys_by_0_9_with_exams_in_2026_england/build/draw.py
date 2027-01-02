#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, WHO, OFQ, lead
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
TC, GC = ACCT, GREY
def bars(c, y, vals, up, down, zero_up, label_from, marks, bw, size, zlab):
    n = len(vals); step = (R - L) / n; z = y + zero_up; k = zero_up / up
    for (yr, v, teach) in vals:
        i = [q[0] for q in vals].index(yr); x = L + step * i + step / 2; e = z - v * k
        if teach: c.d.rectangle([L + step * i, y - marks, L + step * (i + 1), z + down * k + 20], fill=SOFT)
    for i, (yr, v, teach) in enumerate(vals):
        x = L + step * i + step / 2; e = z - v * k; col = TC if teach else GC
        if v: c.d.rectangle([x - bw / 2, min(z, e), x + bw / 2, max(z, e)], fill=col)
        if yr >= label_from: c.t(x, e - 22 if v >= 0 else e + 20, zlab if v == 0 else (f'{abs(v):.1f}' if yr >= 2018 else f'{abs(v):.0f}'), size, TC if teach else INK2, 700, 'ms' if v >= 0 else 'mt')
    c.d.rectangle([L, z - 4, R, z + 4], fill=INK)
    return z, k, step
def card1():
    c = Card(3750); y = c.head('England, final high school exams, 2010 to 2026', ['Exams canceled, girls shot ahead.', 'Exams back, boys caught up.'], ['Points by which girls or boys led in grades of A or A* (the top two)'])
    y += 300; vals = [(yr, lead(yr), yr in WHO) for yr in range(2010, 2027)]
    z, k, step = bars(c, y, vals, 4.9, 1.6, 1180, 2010, 190, 118, 84, '0')
    c.t(L + step * 10 - 40, y - 30, 'Teachers set', 104, TC, 700, 'ra'); c.t(L + step * 10 - 40, y + 90, 'the grades,', 104, TC, 700, 'ra'); c.t(L + step * 10 - 40, y + 210, 'no exams', 104, TC, 700, 'ra')
    c.t(L, z - 740, 'Girls ahead \u2191', 92, INK2, 700); c.t(L, z + 300, 'Boys ahead \u2193', 92, INK2, 700)
    yy = z + int(1.6 * k) + 60
    for yr in (2010, 2014, 2019, 2021, 2026): c.t(min(L + step * (yr - 2010) + step / 2, R - 95), yy, str(yr), 88, TC if yr == 2021 else INK if yr in (2019, 2026) else MUTE, 700 if yr in (2019, 2021, 2026) else 400, 'ma')
    c.foot(yy + 170, ["In 2020 and 2021 nearly all grades came from teachers, and everybody's went up.", 'Ages 16 to 18. Until 2017 in whole points. 2026 is provisional.', 'Source: Department for Education, England, November 12, 2026.']); c.save('CARD.png')
def card2():
    c = Card(3750); y = c.head('England, A levels, 2018 to 2022', ['At similar earlier grades,', 'boys led only with exams'], ["Who was likelier to get an A or A*, in points, among students with", 'similar earlier grades, family background and school'])
    y += 260; q = OFQ['A level, grade A or above']; vals = [(yr, 0 - q[yr], yr in WHO) for yr in range(2018, 2023)]
    z, k, step = bars(c, y, vals, 2.6, 3.9, 620, 2018, 130, 330, 150, 'even')
    c.t(L, z - 190, 'Girls ahead \u2191', 92, INK2, 700); c.t(R, z + 380, 'Boys', 92, INK2, 700, 'ra'); c.t(R, z + 490, 'ahead \u2193', 92, INK2, 700, 'ra')
    yy = z + int(3.9 * k) + 60
    for i, (yr, v, t) in enumerate(vals): c.t(L + step * i + step / 2, yy, str(yr), 104, TC if t else INK, 700, 'ma'); c.t(L + step * i + step / 2, yy + 120, 'teachers' if t else 'exams', 84, TC if t else INK2, 400, 'ma')
    c.foot(yy + 290, ['Ofqual says it is impossible to separate the effect of the pandemic', 'from the effect of the new grading.', 'Source: Ofqual, equalities analysis for 2022, January 2023, page 44.']); c.save('CARD_2.png')
card1(); card2()
