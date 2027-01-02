#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/printed_numbers.tsv (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, N, R as ROWS
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, SOFT, PALE, GREY = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#f1dcd2', '#e9b9a5', '#bdb7aa'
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
    c = Card(3750); c.head("EntreMed's stock, closing prices", ['The discovery moved the stock 28%.', 'The Times front page: 330%.'], ['The same company and the same cancer research in mice.', 'The front page came more than five months later.'])
    base, tall = 2860, 1560; b = 400
    for x, pair, name, pct, big in ((L + 60, (('nov26', 'Nov. 26'), ('nov28', 'Nov. 28')), 'The discovery, 1997', 'up 28%', 150), (1800, (('may1', 'May 1'), ('may4', 'May 4')), 'The front page, 1998', 'up 330%', 150)):
        last = 'may4' in (pair[1][0],)
        for i, (k, day) in enumerate(pair):
            h = N[k] / 52 * tall; q = x + i * (b + 70); col = (ACCT if last else GREY) if i else PALE if last else SOFT
            c.d.rectangle([q, base - h, q + b, base], fill=col); c.t(q + b / 2, base - h - 28, f'${N[k]:.2f}', 120, ACCT if last and i else INK, 700, 'ms'); c.t(q + b / 2, base + 28, day, 84, MUTE, 400, 'ma')
        c.t(x + b + 35, base + 150, name, 92, INK, 600, 'ma')
        if last: c.t(x + b + 20, base - 760, pct, 190, ACCT, 700, 'rs')
        else: c.t(x + b + 35, base - 760, pct, 190, INK, 700, 'ms')
    c.d.rectangle([L, base, R, base + 4], fill=GREY)
    c.foot(3170, ['The stock fell back to $33.25 by May 8, 1998. Dollars of the day. Source: Huberman and', 'Regev, The Journal of Finance, February 2001, pages 390 and 391.']); c.save('CARD.png')
def card2():
    c = Card(3750); c.head('Monday, May 4, 1998', ['Seven other biotech stocks rose 75%', 'the day after the front page'], ['Rise on the first trading day after The New York Times put', "EntreMed's two cancer drugs on its front page"])
    y = 1180; x0 = L; full = R - L - 480
    for k, a, col in (('up_front_page', 'EntreMed, the company with the rights to the drugs', ACCT), ('seven', 'The seven other biotech stocks that rose most', ACC), ('index', 'All 134 other stocks in the biotech index, on average', GREY), ('nasdaq', 'The whole Nasdaq', GREY)):
        c.t(x0, y, a, 92, INK, 600); w = max(6, N[k] / 330 * full); c.d.rectangle([x0, y + 130, x0 + w, y + 330], fill=col); c.t(x0 + w + 35, y + 230, ROWS[k]['value'] + '%', 150, ACCT if col == ACCT else INK, 700, 'lm'); y += 470
    c.foot(3110, ['The seven are those that gained more than 25% that day, weighted by value.', 'Source: Huberman and Regev, The Journal of Finance, 2001, pages 391 to 394.']); c.save('CARD_2.png')
card1(); card2()
