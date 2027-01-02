#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, row, share, cause, n
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, GREY, MARK = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#bdb7aa', '#ffe27a'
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
        for l in sub: b = s.t(L, y, l, 84, INK2); assert b[2] <= R, l; y += 108
        return y
    def quote(s, y, who, lines):
        """lines: each a list of (words, marked); the marked words get a yellow ground"""
        top = y; s.t(L + 75, y, who, 80, INK2, 600); y += 120; f = font('n', 116, 500)
        for l in lines:
            x = L + 75
            for w, m in l:
                e = x + s.d.textlength(w, font=f)
                if m: s.d.rectangle([x - 8, y - 12, e + 8, y + 122], fill=MARK)
                s.d.text((x, y), w, font=f, fill=INK); x = e
            assert x <= R, ('runs out', l); y += 146
        s.d.rectangle([L, top + 8, L + 16, y - 10], fill=ACC); return y
    def foot(s, y, src):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 40
        for l in src: s.t(L, y, l, 70, MUTE); y += 90
        s.i = s.i.crop((0, 0, W, y + 40)); s.h = y + 40
    def save(s, name): assert s.h <= 1.25 * W, s.h; s.i.save(f'{ROOT}/{name}', optimize=True)
def card1():
    c = Card(3900); c.head('United States, 1867 to 1924', ['Wives got two of every three', 'divorces after the Civil War'], ['Of every 100 divorces, granted to the wife and to the husband'])
    base, tall = 2480, 1330; g = (R - L) / 3; b = 415
    for i, y in enumerate(('1867 to 1886', '1887 to 1906', '1924')):
        mid = L + g * (i + .5)
        for x, k, who, col, ink in ((mid - b - 10, 'wife', 'Wife', ACC, ACCT), (mid + 10, 'husband', 'Husband', GREY, INK2)):
            p = share(row(y), k); h = p / 70 * tall; c.d.rectangle([x, base - h, x + b, base], fill=col)
            c.t(x + b / 2, base - h - 28, f'{p:.0f}', 230 if k == 'wife' else 170, ink, 700, 'ms'); c.t(x + b / 2, base - 50, who, 84, PAPER if k == 'wife' else INK, 700, 'ms')
        c.t(mid, base + 35, y, 100, INK, 700, 'ma')
    c.d.rectangle([L, base, R, base + 5], fill=INK2)
    y = c.quote(2700, 'The Census Bureau in 1909, on 1887 to 1906:', [[('"In other words, ', 0), ('divorces obtained by the wife', 1)], [('are twice as numerous', 1), (' as those obtained', 0)], [('by the husband."', 0)]])
    c.foot(y + 40, ['Who got the divorce, not who wanted the marriage to end. Who filed, in 1987, in', '31 states and Washington, D.C.: the wife in 61 of 100, the husband in 33.', 'Sources: Census Bureau, 1909 and 1924; Center for Health Statistics, 1990.']); c.save('CARD.png')
def card2():
    q = cause('Neglect to provide'); w, h = n(q, 'wife'), n(q, 'husband')
    c = Card(3900); c.head('U.S. divorces for neglect to provide, 1887 to 1906', ['34,664 wives got a divorce for', 'nonsupport. Six husbands did.'], ['Divorces in 20 years with nonsupport as the only ground'])
    base, tall = 2480, 1250; b = 1000
    for x, v, who, col, ink in ((L + 190, w, 'Granted to the wife', ACC, ACCT), (R - 190 - b, h, 'Granted to the husband', GREY, INK)):
        t = v / w * tall; c.d.rectangle([x, base - t, x + b, base], fill=col); c.t(x + b / 2, base - t - 60, f'{v:,}', 250, ink, 700, 'ms'); c.t(x + b / 2, base + 35, who, 96, INK, 700, 'ma')
    c.d.rectangle([L, base, R, base + 5], fill=INK2)
    y = c.quote(2700, 'The Census Bureau in 1909, on nonsupport:', [[('"... which, for the husband seeking divorce,', 0)], [('is ', 0), ('not ordinarily an available ground', 1), (' ..."', 0)]])
    c.foot(y + 40, ['All six husbands were in Utah. Divorces on several grounds at once are not in it.', 'Source: Census Bureau, "Marriage and Divorce, 1867-1906", 1909, pages 24 to 28.']); c.save('CARD_2.png')
if __name__ == '__main__': card1(); card2()
