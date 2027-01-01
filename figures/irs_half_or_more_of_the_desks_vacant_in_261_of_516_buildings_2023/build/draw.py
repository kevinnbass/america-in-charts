#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, YEARS, HALF, MORE, ALL, share, W as DESKS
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
    c = Card(3750); y = c.head('Internal Revenue Service (IRS), September 2023', ['Half of IRS buildings had at least', 'half their desks empty'], [f'All {ALL} office buildings of the IRS, one square each,', 'sorted by the share of desks listed as vacant']) + 70
    n, pitch, size = 15, 86, 70; bottom = 0
    for x0, k, col, big, l in ((L, HALF, ACCT, ACCT, ('buildings: half or more', 'of the desks vacant')), (1590, MORE, GREY, INK, ('buildings: fewer than half', 'of the desks vacant'))):
        c.t(x0 - 8, y + 230, str(k), 290, big, 700, 'ls')
        for i, t in enumerate(l): c.t(x0, y + 340 + 100 * i, t, 90, INK if i == 0 else INK2, 600, 'ls')
        for i in range(k):
            a, b = x0 + (i % n) * pitch, y + 510 + (i // n) * pitch; c.d.rectangle([a, b, a + size, b + size], fill=col); bottom = max(bottom, b + size)
    c.foot(bottom + 75, ['From IRS records, not a headcount. Large and small buildings count the same.', 'Across all buildings, 40% of desks were vacant. No warehouses or parking lots.', 'Count and source: Treasury Inspector General for Tax Administration, June 2024.']); c.save('CARD.png')
def card2():
    c = Card(3750); c.head('Internal Revenue Service (IRS), 2018 to 2023', ['Vacant desks at the IRS:', '35% in 2018, 40% in 2023'], ['Share of all desks listed as vacant, each September.', f'The IRS gave up {DESKS[2018]["total"] - DESKS[2023]["total"]:,} desks in those years.'])
    x0, x1, y0, y1 = 280, 2865, 2900, 1230; Y = lambda p: y0 - p * (y0 - y1) / 40
    for p in (0, 10, 20, 30, 40): c.d.rectangle([x0, Y(p) - 2, x1, Y(p) + 1], fill=LINE); c.t(x0 - 30, Y(p), f'{p}%', 78, MUTE, 400, 'rm')
    step = (x1 - x0) / 6
    for i, y in enumerate(YEARS):
        a = x0 + i * step + 40; b = a + step - 80; e = y == 2023; c.d.rectangle([a, Y(share(y)), b, y0], fill=ACCT if e else GREY)
        c.t((a + b) / 2, Y(share(y)) - 30, f'{share(y):.0f}%', 150 if y in (2018, 2023) else 100, ACCT if e else INK, 700, 'ms'); c.t((a + b) / 2, y0 + 35, str(y), 84, INK if y in (2018, 2023) else MUTE, 700 if y in (2018, 2023) else 400, 'ma')
    a = x0 + 5 * step + 40; b = a + step - 80; c.d.rectangle([a, Y(20) - 7, b, Y(20) + 7], fill=PAPER)
    for i, (t, z) in enumerate((('Limit set', 70), ('that month:', 62), ('20%', 120))): c.t((a + b) / 2, Y(20) + 90 + 85 * i + (45 if i == 2 else 0), t, z, PAPER, 700, 'ms')
    c.foot(3070, ['From IRS records, not a headcount. The limit came with up to four years to meet it', 'and counts offices too. Vacant desks: 32,758 in 2018, 32,558 in 2023.', 'Source: Treasury Inspector General for Tax Administration, June 2024.']); c.save('CARD_2.png')
card1(); card2()
