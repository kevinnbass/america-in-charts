#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, churches, farm
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, SOFT = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#e3b9a6'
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
    def bars(s, rows, top, base, width, hi):
        n = len(rows); step = (R - L) / n; m = max(v for _, _, v in rows)
        for i, (name, under, v) in enumerate(rows):
            x = L + step * (i + .5); y = base - (base - top) * v / m; on = i in hi
            s.d.rectangle([x - width / 2, y, x + width / 2, base], fill=ACC if on else SOFT); s.t(x, y - 30, f'{v:.1f}', 230, ACCT if on else INK, 700, 'ms')
            for j, l in enumerate(name): s.t(x, base + 40 + j * 100, l, 88, INK, 700, 'ma')
            for j, l in enumerate(under): s.t(x, base + 50 + len(name) * 100 + j * 92, l, 76, INK2, 400, 'ma')
        s.d.rectangle([L, base, R, base + 4], fill=INK2)
    def foot(s, y, src):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 40
        for l in src: s.t(L, y, l, 70, MUTE); y += 90
        s.i = s.i.crop((0, 0, W, y + 40)); s.h = y + 40
    def save(s, n): assert s.h <= 1.25 * W, s.h; s.i.save(f'{ROOT}/{n}', optimize=True)
def card1():
    c = Card(3750); v = churches(); c.head('Amish families around Holmes County, Ohio', ['The stricter the Amish church,', 'the bigger the family'], ['Children born per wife, by church'])
    c.bars([(['New Order'], ['mildest'], v['New Order'][0]), (['Old Order'], [], v['Old Order'][0]), (['Dan church'], [], v['Dan church'][0]), (['Hostetler'], ['strictest', 'of the four'], v['Hostetler'][0])], 1290, 2760, 470, {3})
    c.foot(3160, ['Wives born before 1974. Families: 263, 2,247, 314 and 71 (Hostetler).', 'An even stricter church, the Swartzentruber, was counted another way.', 'Source: Henry Troyer, Journal of Plain Anabaptist Communities, 2022, table 1.']); c.save('CARD.png')
def card2():
    c = Card(3750); v = churches(); f = farm(); c.head('Amish families around Holmes County, Ohio', ['The stricter church has more children', 'than the farm families'], ['Children born per wife'])
    c.bars([(['Old Order'], ['no farm'], f['no farm'][0]), (['Old Order'], ['farm'], f['farm'][0]), (['Dan church'], ['stricter,', 'farm or no farm'], v['Dan church'][0])], 1290, 2760, 600, {2})
    c.foot(3160, ['Wives born before 1974. Families: 1,660, 144 and 314. Part-time farmers of the', 'Old Order are in neither of its two bars.', 'Source: Henry Troyer, Journal of Plain Anabaptist Communities, 2022, tables 1, 2.']); c.save('CARD_2.png')
if __name__ == '__main__': card1(); card2()
