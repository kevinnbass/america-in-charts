#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, ROOMS, SEATS, PUPILS, BIRTHS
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
def card1():
    c = Card(3750); y = c.head('Chicago, Douglass Academy, fall 2026', ['This high school had more', 'classrooms than students'], [f'Each box is a classroom, {ROOMS} in all. Each dot is a seat.', f'The {PUPILS} dark dots are the students.']) + 50
    per = SEATS // ROOMS; assert per * ROOMS == SEATS; cols, bw, bh, gx, gy = 8, 318, 222, (R - L - 8 * 318) / 7, 30; n = 0
    for k in range(ROOMS):
        x, z = L + (k % cols) * (bw + gx), y + (k // cols) * (bh + gy); c.d.rounded_rectangle([x, z, x + bw, z + bh], 16, fill='#f1ede3', outline=GREY, width=3)
        for j in range(per):
            a, b = x + 34 + (j % 6) * 50, z + 36 + (j // 6) * 50; r = 21 if n < PUPILS else 13; c.d.ellipse([a - r, b - r, a + r, b + r], fill=ACCT if n < PUPILS else '#cfc9bb'); n += 1
    assert n == SEATS; y += 6 * (bh + gy) + 40
    c.t(L, y, str(PUPILS), 330, ACCT, 700); c.t(L + 470, y + 65, 'students', 110, INK, 700); c.t(L + 470, y + 195, 'seven of them freshmen', 84, INK2)
    c.t(1560, y, f'{SEATS:,}', 330, INK, 700); c.t(2330, y + 65, 'seats', 110, INK, 700); c.t(2330, y + 195, 'district\'s count', 76, INK2)
    c.foot(y + 400, ['The students are spread over the grades, not sitting in two rooms as drawn.', 'Seats: the district\'s "ideal capacity", 24 a classroom. A school year earlier: 27 students.', 'Source: Chicago Public Schools, space use and 20th-day counts, 2026-27.']); c.save('CARD.png')
def card2():
    c = Card(3750); c.head('Chicago, 2007 to 2023', ['Chicago\'s missing babies:', '42% fewer in 16 years'], ['Babies born in a year to mothers living in the city'])
    x0, x1, y0, y1 = L + 20, R - 20, 2900, 1230; st = (x1 - x0) / len(BIRTHS); Y = lambda v: y0 - v * (y0 - y1) / 50000
    for i, (yr, v) in enumerate(BIRTHS.items()):
        e = yr in (2007, 2023); x = x0 + i * st; c.d.rectangle([x + 14, Y(v), x + st - 14, y0], fill=ACCT if yr == 2023 else INK2 if e else GREY)
        if yr in (2007, 2011, 2015, 2019, 2023): c.t(x + st / 2, y0 + 35, str(yr), 84, INK if e else MUTE, 700 if e else 400, 'ma')
    c.d.rectangle([x0, y0, x1, y0 + 4], fill=INK2); c.t(x0 + 14, Y(BIRTHS[2007]) - 35, f'{BIRTHS[2007]:,}', 190, INK, 700, 'ls'); c.t(x1 - 14, Y(BIRTHS[2019]) - 35, f'{BIRTHS[2023]:,}', 190, ACCT, 700, 'rs')
    c.foot(3085, ['Births fell, and families left the city too. 2023 is the last year in these tables.', 'Most of these children were too young for high school in 2026.', 'Source: Illinois Department of Public Health, births by place of residence.']); c.save('CARD_2.png')
card1(); card2()
