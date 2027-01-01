#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, CHART, S, ounce
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, PALE, MARK = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#e9b9a5', '#ffe27a'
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
    def quote(s, y, words, marked, size=118, gap=168):
        """a passage word for word, the marked words on yellow; stops if it isn't in the source"""
        f = font('n', size, 450); x = L + 70; top = y; sp = s.d.textlength(' ', font=f); ws = words.split(' '); ms = marked.split(' ')
        at = next(i for i in range(len(ws)) if ws[i:i + len(ms)] == ms); place = []
        for i, w in enumerate(ws):
            n = s.d.textlength(w, font=f)
            if x + n > R: x = L + 70; y += gap
            place.append((x, y, n, w, at <= i < at + len(ms))); x += n + sp
        for i, (x, y, n, w, m) in enumerate(place):
            if m: e = sp if i + 1 < len(place) and place[i + 1][4] and place[i + 1][1] == y else 0; s.d.rectangle([x - 8, y - 8, x + n + e + 8, y + size + 24], fill=MARK)
        for x, y, n, w, m in place: s.t(x, y, w, size, INK, 450, k='n')
        s.d.rectangle([L, top, L + 14, y + size + 24], fill=ACC); return y + gap
    def save(s, n): assert s.h <= 1.25 * W, s.h; s.i.save(f'{ROOT}/{n}', optimize=True)
def card1():
    c = Card(3750); y = c.head("United States, the FDA's food defect list", ['Washington wrote down how', 'many bugs are too many'], ['Pieces of insect in one ounce of food: at this number,', 'the FDA calls the food adulterated']) + 60
    x0, top = 1180, max(ounce(k) for _, k, _ in CHART); step = 258
    for name, key, what in CHART:
        v = ounce(key); own = what == 'pieces of insect'; n = f'{v:.0f}' if v >= 10 else f'{v:.1f}'; x1 = x0 + v / top * (R - x0 - 330)
        c.t(x0 - 50, y + (95 if own else 68), name, 98, INK, 600, 'rm')
        if not own: c.t(x0 - 50, y + 148, {'fly eggs': 'fly eggs', 'whole aphids, thrips and mites': 'whole aphids, thrips, mites'}[what], 76, INK2, 400, 'rm')
        c.d.rectangle([x0, y + 10, x1, y + 180], fill=ACCT if own and v > 200 else ACC if own else PALE); c.t(x1 + 35, y + 97, n, 150, ACCT if own and v > 200 else INK, 700, 'lm'); y += step
    c.d.rectangle([x0 - 4, y - step * len(CHART) - 10, x0, y - step + 200], fill=INK2)
    c.foot(y + 10, ['Averages over several samples. A line, not what is usually there: the FDA says real', 'averages are "much lower". Highest lines: hops, 7,100 aphids, and ground oregano,', 'marjoram and thyme, 2,600 to 3,500. Some other spices are above pepper, too.', 'Ounces are our arithmetic.', 'Source: FDA, Food Defect Levels Handbook, revised May 1998.']); c.save('CARD.png')
def card2():
    a, b = S['intro_premise'], S['whole_pepper_hazard']; c = Card(3750); y = c.head('One FDA handbook, two passages', ["The FDA's list says no hazard,", 'then warns of salmonella'], []) + 50
    c.t(L, y, 'The introduction, on the whole list', 92, MUTE, 600); y = c.quote(y + 150, a, 'no inherent hazard to health') + 110
    c.t(L, y, 'The entry for whole pepper', 92, MUTE, 600); y = c.quote(y + 150, b, 'may contain salmonella') + 110
    x = c.t(L, y, '1 mg', 330, ACCT, 700)[2] + 80
    for i, l in enumerate(('of animal droppings in a pound', 'of whole pepper: at this average,', 'the FDA calls it adulterated')): c.t(x, y + 40 + 112 * i, l, 92, INK, 600 if i == 0 else 400)
    c.foot(y + 470, ['"Mammalian excreta" are the droppings of mammals. A line, not what is usually there:', 'the FDA says real averages are "much lower".', 'Source: FDA, Food Defect Levels Handbook, revised May 1998.']); c.save('CARD_2.png')
card1(); card2()
