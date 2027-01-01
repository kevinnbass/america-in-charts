#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, YEARS, total
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, SOFT, GREY, YEL = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#f1dcd2', '#bdb7aa', '#ffe27a'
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
    c = Card(3750); a, z = YEARS[0], YEARS[-1]
    c.head('Children adopted from abroad', ['In 2004 Americans adopted', '22,911 orphans from abroad.', 'Then the doors closed.'], ['Orphans from other countries adopted by Americans, each year,', 'and the year in which a country shut its door to them'])
    x0, x1, y0, y1 = 150, 2850, 3160, 1400; step = (x1 - x0) / len(YEARS); Y = lambda n: y0 - n * (y0 - y1) / 24000; X = lambda y: x0 + (y - a) * step
    for y in YEARS: c.d.rectangle([X(y) + 7, Y(total(y)), X(y) + step - 7, y0], fill=ACCT if y in (2004, z) else ACC)
    c.d.rectangle([x0, y0, x1, y0 + 4], fill=GREY)
    c.t(X(2004) + step / 2, Y(total(2004)) - 58, f'{total(2004):,}', 190, INK, 700, 'ms')
    for y in (a, 2004, 2014, z): b = y in (2004, z); c.t(X(y) + step / 2, y0 + 35, str(y), 84, INK if b else MUTE, 700 if b else 400, 'ma')
    c.t(R - 10, Y(total(z)) - 125, f'{total(z):,}', 190, ACCT, 700, 'rs')
    for y, top, l in ((2008, 20600, 'Guatemala, 2008'), (2013, 17000, 'Russia, 2013'), (2018, 13400, 'Ethiopia, 2018'), (2024, 9800, 'China, 2024')):
        x = X(y) + step / 2; c.d.rectangle([x - 2, Y(top), x + 2, Y(total(y)) - (28 if y != 2024 else 340)], fill=GREY)
        c.t(x + (-14 if y != 2024 else 20), Y(top) - 18, l, 88, INK, 600, 'ls' if y != 2024 else 'rs')
    c.foot(3325, ['The fall began before these laws, and the yearbooks give no cause. Fiscal years, 2023', 'and 2024 to the nearest 10. Source: Department of Homeland Security, yearbooks.']); c.save('CARD.png')
def card2():
    c = Card(3750); y = c.head('Letter to the White House, November 1, 2024', ['About 300 children in China', 'had American families.', 'China ended the program.'], ['Members of Congress from both parties on the children who', 'had already been matched with a family in America'])
    c.t(L, y + 50, '300', 640, ACCT, 700); c.t(L + 1290, y + 330, 'children matched with', 104, INK2, 600); c.t(L + 1290, y + 455, 'American families', 104, INK2, 600)
    y += 850; f = font('n', 156, 450); lines = [[('"Many of ', 0), ('these children know', 1)], [('that they have a home', 1), (', which in', 0)], [('many cases have been ', 0), ('prepared', 1)], [('for their arrival', 1), (' ...', 0), ('"', 0)]]
    c.d.rectangle([L, y - 5, L + 14, y + 4 * 205 - 35], fill=ACC)
    for l in lines:
        x = L + 80
        for txt, m in l:
            w = c.d.textlength(txt, font=f)
            if m: c.d.rectangle([x - 10, y - 8, x + w + 10, y + 172], fill=YEL)
            c.d.text((x, y + 95), txt, font=f, fill=INK, anchor='lm'); x += w
        assert x < W - 40, l; y += 205
    c.foot(y + 70, ['The letter says "roughly three-hundred". China made an exception for blood relatives.', 'Source: Senators Grassley and Cardin and others, letter to the President, pages 1 and 2.']); c.save('CARD_2.png')
card1(); card2()
