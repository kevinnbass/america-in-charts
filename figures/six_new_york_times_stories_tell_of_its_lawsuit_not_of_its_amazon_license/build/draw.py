#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/articles.tsv (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, NAMED, TEN, day
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, SOFT = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#f1dcd2'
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
    def wrap(s, txt, size, wt, width):
        f = font('i', size, wt)
        def lay(m):
            out = ['']
            for w in txt.split(' '):
                n = (out[-1] + ' ' + w).strip()
                if s.d.textlength(n, font=f) > m: out.append(w)
                else: out[-1] = n
            return out
        k = len(lay(width)); m = width
        while m > 400 and len(lay(m - 20)) == k and max(s.d.textlength(l, font=f) for l in lay(m - 20)) <= width: m -= 20
        return lay(m)
    def foot(s, y, src):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 40
        for l in src: s.t(L, y, l, 70, MUTE); y += 90
        s.i = s.i.crop((0, 0, W, y + 40)); s.h = y + 40
    def save(s, n): assert s.h <= 1.25 * W, s.h; s.i.save(f'{ROOT}/{n}', optimize=True); print(n, s.i.size)
C1, C2 = 2130, 2650
def card1():
    c = Card(); y = c.head('The New York Times, June 2025 to December 2026', ['Ten New York Times stories mention', "its lawsuit, not Amazon's money"], ['Each story names Amazon, which pays the Times', 'for a license to use its articles in A.I.']) + 20
    for x, a in ((C1 + 60, ('Tells you of', 'its lawsuit')), (C2, ('Tells you of', 'the license'))):
        c.t(x, y, a[0], 74, INK2, 500, 'ma'); c.t(x, y + 88, a[1], 84, INK, 700, 'ma')
    y += 215
    for a in NAMED:
        hot = a['date'] == '2025-11-03'; ls = c.wrap(a['headline_on_the_card'], 68, 600, 1300); H = 218
        if hot: c.d.rectangle([L - 45, y, R + 45, y + H], fill=SOFT)
        c.d.rectangle([L, y, R, y + 3], fill=LINE)
        c.t(L, y + H / 2, day(a['date'], True).replace('January', 'Jan.').replace('October', 'Oct.'), 66, ACCT if hot else MUTE, 700 if hot else 600, 'lm')
        for j, l in enumerate(ls): assert j < 2, l; c.t(650, y + H / 2 + (j - (len(ls) - 1) / 2) * 84, l, 68, INK, 600, 'lm')
        for x, v in ((C1 + 60, a['tells_of_the_lawsuit']), (C2, a['tells_of_the_amazon_license'])): c.t(x, y + H / 2, v.upper(), 118, INK if v == 'yes' else ACCT, 700, 'mm')
        y += H
    c.foot(y + 10, ['At least ten other Times pieces do tell of the Amazon license, from the day it was', 'announced, May 29, 2025. Headlines partly shortened. Counted by reading each story.', 'Source: The New York Times.']); c.save('CARD.png')
def card2():
    c = Card(); y = c.head('The New York Times, May 2025 to December 2026', ['These ten Times pieces do tell', 'you about the Amazon deal'], ['Nine of the ten tell you of its A.I. lawsuits in the same piece']) + 60
    for a in TEN:
        c.d.rectangle([L, y, R, y + 3], fill=LINE); c.t(L, y + 42, day(a['date'], True), 76, MUTE, 600)
        ls = c.wrap(a['headline'], 80, 600, R - 720)
        for j, l in enumerate(ls): assert j < 2, l; c.t(720, y + 38 + j * 92, l, 80, INK, 600)
        y += 170 + 92 * (len(ls) - 1)
    c.foot(y + 15, ['Ten is a floor: others may tell of it, too. The one without a lawsuit is the briefing,', 'a single line. Source: The New York Times.']); c.save('CARD_2.png')
if __name__ == '__main__': card1(); card2()
