#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, SUM, LOSS, TERMS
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
def bars(c, data, y0, y1, top, ticks, tick, big, num, light=(), notes={}):
    """one bar a school year, from zero; big = the year that stands out"""
    x0, x1 = 330, R; Y = lambda v: y0 - v * (y0 - y1) / top; n = len(data); w = (x1 - x0) / n
    for v in ticks: c.d.rectangle([x0, Y(v) - 2, x1, Y(v) + 1], fill=LINE); c.t(x0 - 30, Y(v), tick(v), 78, MUTE, 400, 'rm')
    for i, (y, v) in enumerate(data.items()):
        m = x0 + w * (i + .5); b = w * .39; e = y == big
        c.d.rectangle([m - b, Y(v), m + b, y0], fill=ACCT if e else SOFT if y in light else ACC)
        f = font('i', 250 if e else 118, 700); t = num(v); g = c.d.textbbox((m, Y(v) - (50 if e else 30)), t, font=f, anchor='ms'); s = max(0, g[2] - R); g = c.d.textbbox((m - s, Y(v) - (50 if e else 30)), t, font=f, anchor='ms')
        c.d.rectangle([g[0] - 12, g[1] - 12, g[2] + 12, g[3] + 12], fill=PAPER); c.t(m - s, Y(v) - (50 if e else 30), t, 250 if e else 118, ACCT if e else INK, 700, 'ms')
        c.t(m, y0 + 35, y, 84 if n < 7 else 77, INK if e else INK2, 700 if e else 500, 'ma')
        for k, l in enumerate(notes.get(y, ())): c.t(m, y0 + 140 + 82 * k, l, 70, MUTE, 400, 'ma')
def card():
    c = Card(3750); y = c.head('Three California community colleges, 2020 to 2025', ['At three California colleges,', 'fraud got the seat,', 'students got the waitlist'], ['Times a student marked as fraudulent held a place in a class', 'while another student was on its waitlist'])
    part = [y for y in SUM if TERMS[y] != 'full year']
    bars(c, SUM, 2930, y + 330, 2309, (0, 500, 1000, 1500, 2000), lambda v: f'{v:,}', '2024-25', lambda v: f'{v:,}', part, {'2019-20': ('without', 'summer, fall'), '2025-26': ('summer,', 'fall only')})
    c.foot(3280, ['Class places, not people. Suspected and confirmed fraud, as marked by the', 'colleges. One of the three colleges had 1,792 of the 2,309. Light: part of a year.', 'Source: California State Auditor, December 2026, table 4, colleges added up.']); c.save('CARD.png')
def card_2():
    d = {y: v for y, v in LOSS.items() if y[0] == '2'}; c = Card(3750); y = c.head('All community colleges in California', ['California community colleges', 'reported $33 million lost', 'to fraud in five years'], ['Losses that the colleges reported to their state office,', 'by school year'])
    bars(c, d, 2990, y + 330, 16.407e6, (0, 5e6, 1e7, 1.5e7), lambda v: f'${v / 1e6:.0f}M' if v else '0', '2024-25', lambda v: f'${v / 1e6:.1f}M')
    c.foot(3160, ['As reported by the colleges. The Auditor says the real amount may be higher.', 'A count of its own, not to be added to the class places at the three colleges.', 'Source: California State Auditor, December 2026, table 5.']); c.save('CARD_2.png')
card(); card_2()
