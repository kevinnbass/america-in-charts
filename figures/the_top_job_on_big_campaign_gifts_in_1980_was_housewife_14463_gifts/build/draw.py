#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, A, B, pct
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, SOFT, GREY = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#f1dcd2', '#bdb7aa'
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
def panels(c, y, rows, top, step, bar):
    """two blocks of bars on one scale, drawn from zero"""
    for year, r in (('1980', A), ('2024', B)):
        c.t(L, y, year, 150, INK, 700); y += 205
        for g, name in rows:
            e = g == 'homemaker'; v = pct(r, g); x0 = 1010; x = x0 + v / top * (R - x0 - 330)
            c.t(L, y + bar / 2, name, 96, INK if e else INK2, 700 if e else 400, 'lm'); c.d.rectangle([x0, y, max(x, x0 + 6), y + bar], fill=ACCT if e else GREY)
            c.t(max(x, x0 + 6) + 35, y + bar / 2, f'{v:.0f}' if v >= 0.5 else 'under 1', (190 if e else 130) if v >= 0.5 else 96, ACCT if e else INK2, 700, 'lm'); y += step
        y += 75
    return y
def card1():
    c = Card(3750); y = c.head('Big gifts in federal politics, 1980 and 2024', ['The top job among big campaign', 'donors in 1980: housewife'], ['Of every 100 big gifts with an occupation or employer', 'filled in, how many said ...']) + 70
    y = panels(c, y, [('homemaker', 'Housewife'), ('retired', 'Retired'), ('lawyer', 'Lawyer')], 17, 235, 185)
    c.foot(y - 10, ['Gifts of $500 or more in 1980, $2,000 or more in 2024: about the same money.', 'Housewife includes homemaker. Some named only an employer. The files don’t', 'say whose money it was. Source: our count of Federal Election Commission files.']); c.save('CARD.png')
def card2():
    c = Card(3750); y = c.head('Big gifts in federal politics, 1980 and 2024', ['By 2024, “not employed” beat', '“homemaker” seven to one'], ['Of every 100 big gifts with an occupation or employer', 'filled in, how many said ...']) + 70
    y = panels(c, y, [('homemaker', 'Homemaker'), ('not_employed', 'Not employed')], 17, 270, 215)
    c.foot(y - 10, ['Gifts of $500 or more in 1980, $2,000 or more in 2024: about the same money.', 'Homemaker includes housewife. The file doesn’t say how many of the “not', 'employed” were at home with children. In 2024 most of those gifts went to', 'Democratic committees. Source: our count of Federal Election Commission files.']); c.save('CARD_2.png')
card1(); card2()
