#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, PAIRS, share
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, PALE, GREY = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#e9b9a5', '#a39d90'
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
SUB = ['Share who agree: it\'s much better if the man works outside', 'the home and the woman takes care of the home and family']
def card1():
    c = Card(3750); c.head('American men, 1977 to 2024', ['On wives at home, young men', 'answered like old men by 2024'], SUB)
    x0, x1, top, base = 330, 2560, 1130, 3130
    X = lambda ys: x0 + (sum(ys) / len(ys) - 1977) / (2023 - 1977) * (x1 - x0); Y = lambda p: base - p / 100 * (base - top)
    for g in (0, 25, 50, 75, 100): c.d.rectangle([x0, Y(g) - 1, x1 + 40, Y(g) + 2], fill=LINE if g else GREY); c.t(x0 - 45, Y(g), f'{g}%', 76, MUTE, 400, 'rm')
    for g, col, dark in (('men 65 and older', '#5b574e', INK), ('men under 30', ACC, ACCT)):
        p = [(X(k), Y(share(k, g)[0])) for k in PAIRS]; c.d.line(p, fill=col, width=22, joint='curve')
        for i, (x, y) in enumerate(p): q = 36 if i in (4, len(p) - 1) else 18; c.d.ellipse([x - q, y - q, x + q, y + q], fill=dark if q > 18 else col)
    a, b = PAIRS[4], PAIRS[-1]; v = lambda k, g: round(share(k, g)[0])
    c.t(X(a), Y(75) - 75, f"{v(a, 'men 65 and older')}%", 190, INK, 700, 'ms'); c.t(X(a), Y(25) + 65, f"{v(a, 'men under 30')}%", 190, ACCT, 700, 'mt')
    c.t(X((2003,)) + 110, Y(75) - 95, 'Men 65 and older', 104, INK, 700, 'ls'); c.t(X((1995,)) + 235, Y(25) + 110, 'Men under 30', 104, ACCT, 700, 'lt')
    c.t(R + 50, Y(share(b, 'men under 30')[0]) - 50, f"{v(b, 'men under 30')}%", 190, ACCT, 700, 'rs'); c.t(R + 50, Y(share(b, 'men 65 and older')[0]) + 65, f"{v(b, 'men 65 and older')}%", 190, INK, 700, 'rt')
    for k, t, h in (((1977,), '1977', 0), (a, '1994 and 1996', 1), ((2010, 2012), '2010 and 2012', 0), (b, '2022 and 2024', 1)): c.t(X(k) if k != b else R + 50, base + 45, t, 80, INK if h else MUTE, 700 if h else 400, 'mt' if k != b else 'rt')
    c.foot(3330, ['37 and 34 are a tie: 314 young and 504 older men answered. Most dots join 2 surveys.', 'Source: General Social Survey, NORC, release of July 2026, our count.']); c.save('CARD.png')
def card2():
    c = Card(3750); c.head('Americans, mid-1990s and 2022-2024', ['Young men used to answer', 'like the women their own age'], SUB)
    base, tall = 2960, 1650; a, b = PAIRS[4], PAIRS[-1]
    for i, (g, l) in enumerate((('women under 30', 'Women under 30'), ('men under 30', 'Men under 30'), ('men 65 and older', 'Men 65 and older'))):
        x = L + 20 + i * 940; e = i == 1
        for j, k in enumerate((a, b)):
            v = share(k, g)[0]; h = v / 80 * tall; q = x + j * 420; f = (PALE if e else '#d2ccbe') if j == 0 else (ACCT if e else '#5b574e')
            c.d.rectangle([q, base - h, q + 380, base], fill=f); c.t(q + 190, base - h - 30, f'{v:.0f}%', 150, ACCT if e else INK, 700, 'ms')
            c.t(q + 190, base + 32, '1994, 1996' if j == 0 else '2022, 2024', 66, MUTE, 400, 'mt')
        c.t(x + 400, base + 130, l, 100, ACCT if e else INK, 700, 'mt')
    c.d.rectangle([L, base, R, base + 4], fill=GREY)
    c.foot(3290, ['In 2014 and 2016 it was the other way around: 22% of young men, 30% of young women.', 'Source: General Social Survey, NORC, release of July 2026, our count.']); c.save('CARD_2.png')
card1(); card2()
