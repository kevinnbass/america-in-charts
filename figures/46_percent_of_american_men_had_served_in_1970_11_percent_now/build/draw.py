#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, series, by_age, pct
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, SOFT = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#f1dcd2'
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
        for l in sub: s.t(L, y, l, 90, INK2); y += 115
        return y
    def foot(s, y, src):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 40
        for l in src: s.t(L, y, l, 70, MUTE); y += 90
        s.i = s.i.crop((0, 0, W, y + 40)); s.h = y + 40
    def save(s, n): assert s.h <= 1.25 * W, s.h; s.i.save(f'{ROOT}/{n}', optimize=True)
def card1():
    s = {y: pct(x) for y, x in series().items() if y != 2005}; c = Card(3750); c.head('United States, 1960 to 2025', ['Nearly half of American men', "had served. Now it's 1 in 9."], ['Share of men 18 and over who had served in the military'])
    x0, x1, y0, y1 = 280, 2770, 3060, 1180; X = lambda y: x0 + (y - 1960) * (x1 - x0) / 65; Y = lambda p: y0 - p * (y0 - y1) / 60
    for p in (0, 20, 40): c.d.rectangle([x0, Y(p) - 2, x1, Y(p) + 1], fill=LINE); c.t(x0 - 30, Y(p), f'{p}%', 78, MUTE, 400, 'rm')
    pts = [(X(y), Y(p)) for y, p in s.items()]; c.d.polygon([(x0, y0)] + pts + [(x1, y0)], fill=SOFT); c.d.line(pts, fill=ACC, width=24, joint='curve')
    for y in (1960, 1970, 1980, 1990, 2000, 2025): r = 36 if y in (1970, 2025) else 22; x, z = X(y), Y(s[y]); c.d.ellipse([x - r, z - r, x + r, z + r], fill=ACCT if r == 36 else ACC)
    for y in (1960, 1970, 1980, 1990, 2000, 2010, 2025): b = y in (1970, 2025); c.t(X(y), y0 + 35, str(y), 84, INK if b else MUTE, 700 if b else 400, 'ma')
    c.t(X(1970), Y(s[1970]) - 185, f'{s[1970]:.0f}%', 250, INK, 700, 'ms'); c.t(X(1970), Y(s[1970]) - 85, 'in 1970', 92, INK2, 600, 'ms')
    c.t(X(2025) + 30, Y(s[2025]) - 440, f'{s[2025]:.0f}%', 250, ACCT, 700, 'rs'); c.t(X(2025) + 30, Y(s[2025]) - 340, 'in 2025', 92, INK2, 600, 'rs')
    c.foot(3235, ['Civilian men. Census to 2000, then the yearly survey from 2006 (none in 2020).', 'Source: U.S. Census Bureau, decennial census and American Community Survey.']); c.save('CARD.png')
def card2():
    a, b = by_age(1970), by_age(2025); c = Card(3750); y = c.head('United States, 1970 and 2025', ['At 35 to 54, 71% of men', 'had served. Now 7%.'], ['Share of men who had served in the military, by age'])
    y += 30; c.d.rectangle([L, y + 12, L + 70, y + 82], fill=INK2); e = c.t(L + 100, y, '1970', 90, INK, 600); c.d.rectangle([e[2] + 90, y + 12, e[2] + 160, y + 82], fill=ACC); c.t(e[2] + 190, y, '2025', 90, ACCT, 600)
    x0, x1, y0, top = L, R, 2980, y + 290; Y = lambda p: y0 - p * (y0 - top) / 72; g = (x1 - x0) / 5
    for i, k in enumerate(a):
        x = x0 + i * g + 38; w = (g - 76) / 2; big = k == '35 to 54'
        for j, (v, col, tc) in enumerate(((pct(a[k]), INK2, INK), (pct(b[k]), ACC, ACCT))):
            c.d.rectangle([x + j * w + 4, Y(v), x + (j + 1) * w - 4, y0], fill=col); c.t(x + (j + .5) * w, Y(v) - 28, f'{v:.0f}%', (150 if j == 0 else 118) if big else 108, tc, 700, 'ms')
        c.t(x0 + (i + .5) * g, y0 + 40, k.replace('75 and over', '75 and up'), 92, INK if big else INK2, 700 if big else 400, 'ma')
    c.d.rectangle([x0, y0, x1, y0 + 4], fill=INK2); c.t((x0 + x1) / 2, y0 + 160, 'Age', 84, MUTE, 400, 'ma')
    c.foot(3290, ['Civilian men. Men still in uniform are left out in both years.', 'Source: U.S. Census Bureau, 1970 census and American Community Survey 2025.']); c.save('CARD_2.png')
card1(); card2()
