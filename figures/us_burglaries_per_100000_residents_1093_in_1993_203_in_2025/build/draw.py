#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import NUM, POP, RATE, ROOT, YEARS, fall
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, SOFT, PALE = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#f1dcd2', '#e9b9a5'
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
def mark(c, x, top, base, ty):
    """the national estimates change here"""
    for z in range(int(top), int(base), 44): c.d.rectangle([x - 3, z, x + 3, min(z + 24, base)], fill=INK2)
    c.t(x - 35, ty, '2021', 92, INK, 700, 'rs')
    for i, l in enumerate(('Count moves to', 'a new reporting', 'system')): c.t(x - 35, ty + 96 * (i + 1), l, 80, INK2, 600, 'rs')
TICKS = (1993, 2000, 2005, 2010, 2015, 2020, 2025)
def card1():
    m = RATE; c = Card(3750)
    c.head('United States, 1993 to 2025', ['Burglary in America is', f'down {fall(m, 1993):.0f}% since 1993'], ['Burglaries known to police per 100,000 residents,', 'homes and businesses together'])
    x0, x1, y0, y1 = 350, 2750, 3060, 1240; X = lambda y: x0 + (y - 1993) * (x1 - x0) / 32; Y = lambda p: y0 - p * (y0 - y1) / 1200
    for p in (0, 300, 600, 900, 1200): c.d.rectangle([x0, Y(p) - 2, x1, Y(p) + 1], fill=LINE); c.t(x0 - 30, Y(p), f'{p:,}', 78, MUTE, 400, 'rm')
    pts = [(X(y), Y(p)) for y, p in m.items()]; c.d.polygon([(x0, y0)] + pts + [(x1, y0)], fill=SOFT)
    mark(c, X(2020.5), Y(860), Y(300), Y(815)); c.d.line(pts, fill=ACC, width=24, joint='curve')
    for y in YEARS: e = y in (1993, 2025); r = 36 if e else 17; c.d.ellipse([X(y) - r, Y(m[y]) - r, X(y) + r, Y(m[y]) + r], fill=ACCT if e else ACC)
    for y in TICKS: b = y in (1993, 2025); c.t(X(y), y0 + 35, str(y), 84, INK if b else MUTE, 700 if b else 400, 'ma')
    c.t(X(1993) + 50, Y(400), f'{m[1993]:,.0f}', 250, INK, 700, 'ls'); c.t(X(1993) + 60, Y(400) + 150, 'in 1993', 92, INK2, 600, 'ls')
    c.t(X(2025) + 50, Y(992), f'{m[2025]:.0f}', 250, ACCT, 700, 'rs'); c.t(X(2025) + 40, Y(992) + 110, 'in 2025', 92, INK2, 600, 'rs')
    c.foot(3235, ['National estimates. Burglaries that police never heard of are not in it.', 'Source: Bureau of Justice Statistics and FBI.']); c.save('CARD.png')
def card2():
    m = NUM; c = Card(3750); top = m[1993]
    c.head('United States, 1993 to 2025', ['2.8 million burglaries in', f'1993, {m[2025] / 1000:.0f},000 in 2025'], [f'Burglaries known to police each year. Over the same time', f'the country grew from {POP[1993] / 1e6:.0f} to {POP[2025] / 1e6:.0f} million residents.'])
    x0, x1, y0, y1 = L, R, 3060, 1420; s = (x1 - x0) / 33; X = lambda y: x0 + (y - 1993 + .5) * s; Y = lambda p: y0 - p * (y0 - y1) / top
    for y in YEARS: e = y in (1993, 2025); c.d.rectangle([X(y) - s * .4, Y(m[y]), X(y) + s * .4, y0], fill=ACCT if e else PALE)
    c.d.rectangle([x0, y0, x1, y0 + 4], fill=MUTE); mark(c, X(2020.5), 1560, y0, 1630)
    for y in TICKS: e = y in (1993, 2025); c.t(L if y == 1993 else R if y == 2025 else X(y), y0 + 35, str(y), 84, INK if e else MUTE, 700 if e else 400, 'la' if y == 1993 else 'ra' if y == 2025 else 'ma')
    c.t(L, Y(top) - 40, '2.8 million', 150, INK, 700, 'ls'); c.t(R, Y(top) - 40, f'{m[2025] / 1000:.0f},000', 150, ACCT, 700, 'rs')
    c.foot(3235, ['National estimates, homes and businesses. Burglaries that police never heard of', 'are not in it. Source: Bureau of Justice Statistics and FBI.']); c.save('CARD_2.png')
if __name__ == '__main__': card1(); card2()
