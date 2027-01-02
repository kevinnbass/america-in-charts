#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, YEAR, MONTH, four
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, GREY = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#c9c3b5'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s, h=3750): s.i = Image.new('RGB', (W, h), PAPER); s.d = ImageDraw.Draw(s.i); s.h = h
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
    c = Card(); c.head('Texas Lottery, the Lotto Texas game, 2023', ['Four shops made 58% of', 'Lotto Texas sales in April 2023'], ['Lotto Texas tickets sold each month, in millions of dollars'])
    x0, x1, y0, y1 = 300, R, 2960, 1130; Y = lambda v: y0 - v * (y0 - y1) / 60e6; g = (x1 - x0) / 12; b = 150
    for p in (0, 20, 40, 60): c.d.rectangle([x0, Y(p * 1e6) - 2, x1, Y(p * 1e6) + 1], fill=LINE); c.t(x0 - 30, Y(p * 1e6), f'${p}', 78, MUTE, 400, 'rm')
    for i, m in enumerate(YEAR):
        x = x0 + g * (i + .5) - b / 2; rest = MONTH[m][0] - four(m); hot = m == '2023-04'
        c.d.rectangle([x, Y(rest), x + b, y0], fill=GREY); c.d.rectangle([x, Y(MONTH[m][0]), x + b, Y(rest)], fill=ACCT)
        c.t(x + b / 2, y0 + 35, 'Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split()[i], 84, INK if hot else MUTE, 700 if hot else 400, 'ma')
    m = '2023-04'; x = x0 + g * 4 + 40; rest = MONTH[m][0] - four(m)
    c.t(x, Y(37e6), 'Four shops:', 104, ACCT, 700, 'ls'); c.t(x, Y(37e6) + 220, f'${four(m) / 1e6:.1f} million', 220, ACCT, 700, 'ls'); c.t(x + 5, Y(37e6) + 325, "where one group's winning tickets were sold", 72, INK2, 400, 'ls')
    c.d.rectangle([x - 25, Y(rest) + 3, x1, Y(rest) + 6], fill=PAPER)
    c.t(x, Y(21.3e6), f'The other {MONTH[m][1] - 4:,} shops: ${rest / 1e6:.1f} million', 88, INK2, 600, 'ls')
    c.foot(3130, ['Whole month, Lotto Texas only. With all lottery games, the four made 4.5% in April.', 'They are not the four biggest sellers. Net sales, unaudited.', 'Source: State of Texas, lottery sales by month, game and shop, read January 1, 2027.']); c.save('CARD.png')
def card2():
    c = Card(); c.head('One shop in Colleyville, Texas, 2023', ['The fly-fishing shop:', '$14,750,793 in April, $104 in May'], ['Lotto Texas tickets sold by a shop that officially sells', 'guided fly-fishing trips to Montana'])
    base, top = 2900, 1450; g = (R - L) / 3; b = 560
    for i, (m, n) in enumerate((('2023-03', 'March'), ('2023-04', 'April'), ('2023-05', 'May'))):
        v = four(m, shop='192446'); h = max(4, v / 14750793 * (base - top)); x = L + g * (i + .5); hot = i == 1
        c.d.rectangle([x - b / 2, base - h, x + b / 2, base], fill=ACCT if hot else GREY); c.t(x, base - h - 35, f'${v:,.0f}', 150, ACCT if hot else INK, 700, 'ms'); c.t(x, base + 35, n, 96, INK if hot else MUTE, 700 if hot else 400, 'ma')
    c.d.rectangle([L, base, R, base + 4], fill=GREY)
    c.foot(3090, ['Lotto Texas only. With all lottery games it sold $8,944 in May.', 'The shop mainly printed lottery tickets for an app. Net sales, unaudited.', 'Sources: State of Texas, lottery sales; Texas Lottery Commission report, Feb. 20, 2025.']); c.save('CARD_2.png')
card1(); card2()
