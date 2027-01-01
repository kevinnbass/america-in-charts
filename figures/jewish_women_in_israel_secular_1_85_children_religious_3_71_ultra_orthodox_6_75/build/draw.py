#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, israel
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0'
RAMP = ['#dba388', '#d07f5c', '#bd5834', '#983f1e', '#6b240c']        # secular to Haredi, one color from light to dark
NAMES = [['Secular'], ['Traditional,', 'not so', 'religious'], ['Traditional', 'and', 'religious'], ['Religious'], ['Ultra-', 'Orthodox', '(Haredi)']]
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
        y += 40
        for l in sub: s.t(L, y, l, 90, INK2); y += 115
        return y
    def foot(s, y, src):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 40
        for l in src: s.t(L, y, l, 70, MUTE); y += 90
        s.i = s.i.crop((0, 0, W, y + 40)); s.h = y + 40
    def save(s, n): assert s.h <= 1.25 * W, s.h; s.i.save(f'{ROOT}/{n}', optimize=True)
SRC = 'Source: Israel Central Bureau of Statistics, in the Israel Democracy Institute\'s'
def card1():
    v = israel()[2022, 2024][:0:-1]; c = Card(3750); c.head('Jewish women in Israel, 2022 to 2024', ['In Israel, more faith', 'goes with more children'], ['Children per woman, by how religious she calls herself'])
    y0, k, step, bw = 2790, 240, 546, 420
    for i, (x, n) in enumerate(zip(v, NAMES)):
        m = L + step * i + step / 2; top = y0 - x * k; c.d.rounded_rectangle([m - bw / 2, top, m + bw / 2, y0], 14, fill=RAMP[i], corners=(True, True, False, False))
        c.t(m, top - 30, f'{x:.2f}', 176, INK, 700, 'ms')
        for j, l in enumerate(n): c.t(m, y0 + 40 + j * 96, l, 80, INK, 600, 'ma')
    c.d.rectangle([L, y0, R, y0 + 5], fill=INK2)
    c.foot(3160, ['At the birth rates of those three years. The survey has a few hundred Haredi', 'women; a second count, from administrative records, puts them at 6.04.', SRC, 'yearbook of 2026, table A/6 and box 1.']); c.save('CARD.png')
def card2():
    a = israel(); c = Card(3750); c.head('Jewish women in Israel, 1979 to 2024', ['In Israel, faith and children', 'have gone together since 1979'], ['Children per woman, by how religious she calls herself'])
    x0, x1, y0, y1 = 240, 1960, 2960, 1130; X = lambda y: x0 + (y - 1980) * (x1 - x0) / 43; Y = lambda p: y0 - p * (y0 - y1) / 8
    for p in range(0, 9, 2): c.d.rectangle([x0, Y(p) - 2, x1, Y(p) + 1], fill=LINE); c.t(x0 - 35, Y(p), str(p), 80, MUTE, 400, 'rm')
    lab = [1.42, 2.06, 2.76, 3.71, 6.75]; names = [['Secular'], ['Traditional,', 'not so religious'], ['Traditional, religious'], ['Religious'], ['Ultra-Orthodox']]
    for i in range(5):
        pts = [(X((p + q) / 2), Y(v[5 - i])) for (p, q), v in a.items()]; c.d.line(pts, fill=RAMP[i], width=18, joint='curve')
        for x, y in pts: c.d.ellipse([x - 16, y - 16, x + 16, y + 16], fill=RAMP[i])
        x, y = pts[-1]; c.d.ellipse([x - 30, y - 30, x + 30, y + 30], fill=RAMP[i], outline=PAPER, width=5)
        b = c.t(x1 + 65, Y(lab[i]), f'{a[2022, 2024][5 - i]:.2f}', 92, INK, 700, 'lm'); [c.t(b[2] + 24, Y(lab[i]) + j * 78 - 39 * (len(names[i]) - 1), l, 72, INK2, 600, 'lm') for j, l in enumerate(names[i])]
    for y in (1980, 1990, 2000, 2010, 2023): c.t(X(y), y0 + 35, str(y), 84, MUTE, 400, 'ma')
    c.foot(3130, ['24 periods of three years, each drawn at its middle year. Some overlap.', SRC, 'yearbooks of 2024, 2025 and 2026, table A/6.']); c.save('CARD_2.png')
card1(); card2()
