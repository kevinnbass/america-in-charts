#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, degrees, departments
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
    d = degrees(); c = Card(3750)
    c.head('United States, new teachers of shop and trades', ['Colleges all but quit training', 'men to teach a trade'], ["Men who earned a bachelor's degree to teach shop or a trade,", 'in the school year that ended in'])
    base, tall, b = 2960, 1740, 640; g = (R - L) / 3
    for i, (y, col, ink, s) in enumerate(((1971, INK2, INK, '{:,}'), (1992, PALE, INK2, '{:,}'), (2022, ACCT, ACCT, 'about {:,}'))):
        m = d[y][2]; mid = L + g * (i + .5); h = m / d[1971][2] * tall; c.d.rectangle([mid - b / 2, base - h, mid + b / 2, base], fill=col)
        c.t(mid, base - h - 58, s.format(m), 210 if y != 2022 else 176, ink, 700, 'ms'); c.t(mid, base + 35, str(y), 110, INK, 700, 'ma')
    c.d.rectangle([L, base, R, base + 4], fill=GREY)
    c.foot(3165, ['1992 and 2022: our sums of three lines, as the list of subjects changed. Farm teaching is', 'left out. Trade teachers can also come without this degree. Source: U.S. Education', 'Department statistics, Earned Degrees 1970-71, Digests of 1995 and 2023.']); c.save('CARD.png')
def card2():
    D = departments(); c = Card(3750); y = c.head('College departments that trained shop teachers', ['Shop departments kept their size', 'and lost most future teachers'], ['Degrees that these departments gave, by year'])
    c.d.rectangle([L, y + 25, L + 70, y + 95], fill=ACCT); c.t(L + 95, y + 18, 'to teach shop', 84, ACCT, 700); c.d.rectangle([L + 800, y + 25, L + 870, y + 95], fill=PALE); c.t(L + 895, y + 18, 'other fields, mostly industrial technology', 84, INK2, 600)
    base, tall = 2960, 1620; top = max(r['shop_teaching_total'] + r['other_degrees_total'] for r in D); g = (R - L) / 5; b = 430
    for i, r in enumerate(D):
        mid = L + g * (i + .5); a, o = r['shop_teaching_total'], r['other_degrees_total']; ha, ho = a / top * tall, o / top * tall
        c.d.rectangle([mid - b / 2, base - ha, mid + b / 2, base], fill=ACCT); c.d.rectangle([mid - b / 2, base - ha - ho, mid + b / 2, base - ha - 6], fill=PALE)
        c.t(mid, base - ha / 2, f'{a:,}', 118, PAPER, 700, 'mm'); c.t(mid, base - ha - ho / 2, f'{o:,}', 118 if ho > 250 else 96, INK, 700, 'mm'); c.t(mid, base + 35, str(r['year']), 100, INK, 700, 'ma')
    c.d.rectangle([L, base, R, base + 4], fill=GREY)
    c.foot(3165, ["Men and women, bachelor's to doctor's degrees, 203 universities in 1970, 174 in 1990,", 'as they told a directory; the author estimated missing data. Source: Kenneth S. Volk,', 'Journal of Technology Education, Spring 1993, table 1.']); c.save('CARD_2.png')
card1(); card2()
