#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, YEARS, ratio, year
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, SOFT, GREY = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#e6b8a4', '#bdb7aa'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s): s.i = Image.new('RGB', (W, 3750), PAPER); s.d = ImageDraw.Draw(s.i); s.h = 3750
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
    def save(s, n): assert s.h <= 1.25 * W, s.h; s.i.save(f'{ROOT}/{n}', optimize=True); print(n, s.i.size)
def card1():
    _, _, b, p, _ = year(2024); c = Card()
    y = c.head('U.S. hospitals, 2024', ['Hospitals billed $93,689 for a', 'Medicare stay and got $18,728'], ['Average for one hospital stay in Original Medicare']) + 120
    for l, v, col, tc in (('On the bill', b, ACC, PAPER), ("Paid, with the patient's share", p, INK, INK)):
        c.t(L, y, l, 116, INK, 700); y += 165; x = L + (R - L) * v / b; c.d.rectangle([L, y, x, y + 520], fill=col)
        if v == b: c.t(L + 80, y + 260, f'${v:,.0f}', 380, tc, 700, 'lm')
        else: c.t(x + 70, y + 260, f'${v:,.0f}', 380, tc, 700, 'lm')
        y += 640
    c.foot(y + 20, ['Totals of 3,044 hospitals divided by 6.9 million stays. Medicare sets what it pays.', 'The data cover Original Medicare only, not private plans or the uninsured.', 'Source: Centers for Medicare & Medicaid Services, Inpatient Hospitals, 2024.']); c.save('CARD.png')
def card2():
    c = Card(); y = c.head('U.S. hospitals, 2013 to 2024', ['Hospitals billed $5 in 2024', 'for every $1 they were paid'], ['Dollars on the bill for each dollar paid,', 'hospital stays in Original Medicare'])
    x0, x1, y0, y1 = 270, R, 2930, y + 260; n = len(YEARS); st = (x1 - x0) / n; Y = lambda v: y0 - v * (y0 - y1) / 5
    for v in range(0, 6): c.d.rectangle([x0, Y(v) - 2, x1, Y(v) + 1], fill=LINE); c.t(x0 - 30, Y(v), f'${v}', 78, MUTE, 400, 'rm')
    for i, q in enumerate(YEARS):
        v = ratio(q); a = x0 + i * st + 22; e = q in (2013, 2024); c.d.rectangle([a, Y(v), a + st - 44, y0], fill=ACC if q == 2024 else GREY if q == 2013 else SOFT)
        if e or q in (2016, 2020): c.t(a + (st - 44) / 2, y0 + 35, str(q), 84, INK if e else MUTE, 700 if e else 400, 'ma')
    m = lambda i: x0 + i * st + st / 2
    c.t(x0 + 22, Y(ratio(2015)) - 45, f'${ratio(2013):.2f}', 190, INK, 700, 'ls'); c.t(x1 - 22, Y(ratio(2024)) - 45, f'${ratio(2024):.2f}', 190, ACCT, 700, 'rs')
    c.foot(3105, ['Bill and payment are of the same year, so no price index is needed.', 'With the same mix of stays in both years, it went from $3.83 to $4.99.', 'Source: Centers for Medicare & Medicaid Services, Inpatient Hospitals, 2013 to 2024.']); c.save('CARD_2.png')
card1(); card2()
