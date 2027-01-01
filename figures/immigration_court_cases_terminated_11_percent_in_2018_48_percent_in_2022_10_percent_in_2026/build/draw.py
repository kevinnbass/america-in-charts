#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, SHARE, THREE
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
def card():
    c = Card(3750); c.head('U.S. immigration courts, fiscal years 2018 to 2026', ['In 2022, nearly half of closed', 'immigration cases got no answer'], ['Share of first cases that were terminated: no removal order,', 'no official permission to stay'])
    x0, x1, y0, y1, top = 330, 2865, 2790, 1180, 50; Y = lambda v: y0 - v * (y0 - y1) / top; n = len(SHARE); w = (x1 - x0) / n
    for v in range(0, top + 1, 10): c.d.rectangle([x0, Y(v) - 2, x1, Y(v) + 1], fill=LINE); c.t(x0 - 30, Y(v), f'{v}%', 78, MUTE, 400, 'rm')
    for i, y in enumerate(sorted(SHARE)):
        m = x0 + w * (i + .5); peak = y == 2022; big = peak or y in (2018, 2026)
        c.d.rectangle([m - 104, Y(SHARE[y]), m + 104, y0], fill=ACCT if peak else ACC if y < 2024 else SOFT)
        c.d.rectangle([m - 125, Y(SHARE[y]) - (150 if peak else 120), m + 125, Y(SHARE[y]) - 8], fill=PAPER)
        c.t(m, Y(SHARE[y]) - 22, f'{SHARE[y]:.0f}%', 148 if peak else 112, ACCT if peak else INK if y < 2024 else INK2, 700, 'ms')
        c.t(m, y0 + 32, str(y), 84, INK if big else MUTE, 700 if big else 400, 'ma')
    # who was President: a fiscal year starts on October 1, the office changes hands on January 20 (day 112 of 365)
    cut = [x0, x0 + w * (3 + 111 / 365), x0 + w * (7 + 111 / 365), x1]
    for k, name in enumerate(('Trump', 'Biden', 'Trump')):
        a, b = cut[k] + (0 if k == 0 else 12), cut[k + 1] - (0 if k == 2 else 12); c.d.rectangle([a, y0 + 160, b, y0 + 170], fill=GREY); c.t((a + b) / 2, y0 + 190, name, 84, INK2, 600, 'ma')
    c.foot(3110, ['Light bars: later counts, terminations and dismissals together. First cases only.', 'Sources: Bureau of Justice Statistics; Congressional Research Service', "(2024, 2025); Immigration Analytics' copy of the courts' table (2026)."]); c.save('CARD.png')
def card_2():
    c = Card(3750); c.head('U.S. immigration courts, fiscal 2021 to 2023', ['More cases were terminated', 'than ended in a removal order'], ['How 887,293 first cases ended in those three years'])
    rows = [('Terminated', 'termination', ACCT), ('Removal order', 'removal', GREY), ('Relief, such as asylum', 'relief', GREY), ('Voluntary departure', 'voluntary_departure', GREY), ('Other', 'other', GREY)]
    y = 1010; full = 1990
    for name, k, col in rows:
        v = THREE[k]; c.t(L, y, name, 100, INK, 600); c.d.rectangle([L, y + 135, L + max(6, full * v / 4e5), y + 295], fill=col)
        c.t(L + full * v / 4e5 + 40, y + 215, f'{v:,}', 150, col if col == ACCT else INK, 700, 'lm'); y += 405
    c.foot(3090, ['In 2023 alone, removal orders were ahead: 230,997 to 207,819.', 'A terminated case can be brought again.', 'Source: Bureau of Justice Statistics, September 2026, table 2.']); c.save('CARD_2.png')
card(); card_2()
