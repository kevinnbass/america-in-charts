#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, YEARS, PRICE, PAID, ALL, NATION
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, GREY = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#bdb7aa'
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
    c = Card(3750); c.head('Medicare, one patient\'s wheelchair, 2018 to 2021', [f'Medicare paid ${PAID:,} to repair', f'one wheelchair. A new one: ${PRICE:,}'], ['What Medicare paid one company for repairs, by year, next to', 'what federal auditors say replacing the chair would have cost'])
    y0, y1, top = 2930, 1290, 90000; Y = lambda v: y0 - v * (y0 - y1) / top; w = 400
    X = [L + 30, 800, 1322, 1844, 2366]
    bars = [(PRICE, INK, 'A new one', INK)] + [(v, ACCT if y == 2021 else ACC, str(y), ACCT if y == 2021 else INK) for y, v in YEARS.items()]
    c.d.rectangle([L, y0, R, y0 + 4], fill=INK2)
    for x, (v, col, l, tc) in zip(X, bars):
        c.d.rectangle([x, Y(v), x + w, y0], fill=col); big = v in (PRICE, YEARS[2021])
        c.t(x + w / 2, Y(v) - 42, f'${v:,}', 128 if big else 118, tc, 700, 'ms'); c.t(x + w / 2, y0 + 35, l, 96, INK, 700, 'ma')
    c.t(X[1], 1560, f'${PAID:,}', 250, ACCT, 700, 'ls'); c.t(X[1] + 8, 1685, 'for repairs in all', 96, INK2, 600, 'ls')
    c.foot(3130, ["349 charges, labor included, from May 2018 on. The auditors didn't judge whether the", "repairs were needed. They took $2,418 from Medicare's price list of October 2021.", 'Source: HHS inspector general, audit A-09-22-03003, July 2023, pages 6, 8 and 9.']); c.save('CARD.png')
def card_2():
    c = Card(3750); y = c.head('Medicare, all repairs of 77,774 wheelchairs, 2016 to 2021', ['A third of the repair money came', 'past the recommended cost limit'], ['The limit: repairs of a chair reach 60% of the price of a new one.', 'Federal rules suggest a check then. They don\'t require it.']) + 130
    for i, (l, v, n, k) in enumerate((('All repairs', ALL['paid by Medicare'], ALL['claim lines'], ALL['wheelchairs']), ('Paid after a chair had passed the limit', NATION[2], NATION[1], NATION[0]))):
        c.t(L, y, l, 104, INK, 700); y += 150; x = L + v / ALL['paid by Medicare'] * (R - L); c.d.rectangle([L, y, x, y + 340], fill=ACCT if i else GREY)
        c.t(x + 45 if i else x - 45, y + 170, f'${v / 1e6:.1f} million', 190, ACCT if i else INK, 700, 'lm' if i else 'rm'); c.t(L, y + 375, f'{n:,} charges for {k:,} wheelchairs', 84, INK2); y += 640
    c.foot(y + 10, ["Chairs the patients owned, in their first five years. $16.7 million of the $30.1 million is for", "chairs bought outright, outside that rule. Whether repairs were needed wasn't judged.", 'Source: HHS inspector general, audit A-09-22-03003, July 2023, pages 6 to 11 and 16.']); c.save('CARD_2.png')
card(); card_2()
