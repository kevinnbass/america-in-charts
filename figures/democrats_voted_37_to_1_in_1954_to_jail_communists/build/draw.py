#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, senate, house
from collections import Counter
from PIL import Image, ImageChops, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, BLUE, RED, GREY, YEL = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#2456a6', '#b8322a', '#77736a', '#ffe14d'
TINT = {BLUE: '#e6ecf6', RED: '#f8e6e3', GREY: '#eeece5'}
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s, h=3900): s.i = Image.new('RGB', (W, h), PAPER); s.d = ImageDraw.Draw(s.i); s.h = h
    def w(s, txt, size, wt=400, k='i'): return s.d.textlength(txt, font=font(k, size, wt))
    def t(s, x, y, txt, size, col=INK, wt=400, a='la', k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col, anchor=a); b = s.d.textbbox((x, y), txt, font=f, anchor=a); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= s.h, ('runs out', txt, b); return b
    def head(s, title, sub):
        y, z = 90, 262
        while max(s.w(l, z, 650, 'n') for l in title) > R - L: z -= 2
        for l in title: s.t(L, y, l, z, INK, 650, k='n'); y += int(z * 1.03)
        y += 42
        for l in sub:
            q = 84
            while s.w(l, q) > R - L: q -= 1
            s.t(L, y, l, q, INK2); y += 108
        return y
    def foot(s, y, src):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 36
        for l in src: s.t(L, y, l, 66, MUTE); y += 84
        s.i = s.i.crop((0, 0, W, y + 36)); s.h = y + 36
    def save(s, n): assert s.h <= 1.25 * W, s.h; s.i.save(f'{ROOT}/{n}', optimize=True); print(n, s.i.size)
BIG = {'Kennedy': 'Kennedy', 'Johnson, Tex.': 'L. Johnson', 'Humphrey': 'Humphrey', 'Gore': 'Gore Sr.', 'McCarthy': 'McCarthy', 'Goldwater': 'Goldwater'}
SMALL = {'Johnson, Colo.': 'E. Johnson', 'Johnston, S. C.': 'Johnston', 'Smith, Maine': 'Smith (Maine)', 'Smith, N. J.': 'Smith (N.J.)'}
GAP = 50; HALF = (R - L - GAP) // 2; COL = (HALF - 30) // 4
def cell(c, x, y, names, col, h, what):
    full = len(names) > 9; c.d.rounded_rectangle([x, y, x + HALF, y + h], 24, fill=TINT[col] if full else '#f3f1ea')
    q = c.t(x + 34, y + 178, str(len(names)), 190, col, 800, 'ls'); c.t(q[2] + 28, y + 178, what, 72, INK2, 600, 'ls')
    b = [n for n in BIG if n in names]; rest = [n for n in names if n not in BIG]; cy = y + 262
    for i, n in enumerate(b):
        cx = x + 50 + i * COL; c.d.ellipse([cx - 27, cy - 27, cx + 27, cy + 27], fill=col); c.t(cx + 34, cy, BIG[n], 47, INK, 800, 'lm')
    if b: cy += 78
    for i, n in enumerate(rest):
        cx = x + 50 + i % 4 * COL; q = cy + i // 4 * 62; c.d.ellipse([cx - 19, q - 19, cx + 19, q + 19], fill=col); c.t(cx + 30, q, SMALL.get(n, n), 42, INK2, 500, 'lm')
def scan(box, marks, w):
    """A piece of the scanned page, enlarged, the marked names in yellow."""
    p = Image.open(f'{ROOT}/sources/congressional_record_1954_page_14726.jpg').convert('L').crop(box); k = w / p.width
    p = p.resize((w, round(p.height * k)), Image.LANCZOS).point(lambda v: max(0, min(255, int((v - 45) * 255 / 155)))).convert('RGB')
    m = Image.new('RGB', p.size, '#ffffff'); d = ImageDraw.Draw(m)
    for a, b, e, f in marks: d.rectangle([(a - box[0]) * k, (b - box[1]) * k, (e - box[0]) * k, (f - box[1]) * k], fill=YEL)
    return ImageChops.multiply(p, m)
def card1():
    rows = senate(); g = lambda p, v: [r[0] for r in rows if r[4] == p and r[5] == v]
    c = Card(); y = c.head(['Democrats voted 37 to 1', 'to jail Communists'], ['The Senate, August 17, 1954, on prison for members of the Communist Party: 41 to 39']) + 30
    x2 = L + HALF + GAP
    for p, name, col in (('D', 'Democrats', BLUE), ('R', 'Republicans', RED)):
        a, b = g(p, 'yes'), g(p, 'no'); h = 262 + 78 + 62 * 8 + 52; full = p == 'D'
        one = lambda n: name if n > 1 else name[:-1]
        cell(c, L, y, a, col, h, one(len(a)) + ' for prison'); cell(c, x2, y, b, col, h, one(len(b)) + ' against')
        y += h + 26
        if full:
            c.d.ellipse([L + 50 - 19, y + 36 - 19, L + 50 + 19, y + 36 + 19], fill=GREY); c.t(L + 80, y + 36, 'Morse, independent, for prison', 50, INK2, 600, 'lm'); y += 92
    y += 14; w = 790; im = [scan((762, 193, 1108, 404), [(886, 294, 952, 309)], w), scan((764, 401, 1110, 604), [(887, 584, 960, 600)], w)]
    th = max(q.height for q in im)
    for i, q in enumerate(im): c.d.rectangle([L + i * (w + 40), y, L + i * (w + 40) + w, y + th], fill='#ffffff'); c.i.paste(q, (L + i * (w + 40), y)); c.d.rectangle([L + i * (w + 40), y, L + i * (w + 40) + w, y + th], outline=MUTE, width=3)
    tx = L + 2 * (w + 40) + 20
    for i, (l, z, wt, k) in enumerate((('The roll call', 88, 750, INK), ('as it was printed:', 88, 750, INK), ('Kennedy yes,', 76, 500, INK2), ('McCarthy no', 76, 500, INK2))): c.t(tx, y + 20 + i * 108, l, z, k, wt)
    y += th + 40
    c.foot(y, ['The crime of membership was dropped two days later; the rest became the Communist', 'Control Act. Minutes after this vote, the Senate passed the whole bill 81 to 1.', 'Source: Congressional Record, August 17, 1954, page 14726. 16 senators didn\'t vote.']); c.save('CARD.png')
def card2():
    n = Counter((r[3], r[4]) for r in house()); c = Card()
    y = c.head(['House Democrats voted', 'for it too: 151 to 1'], ['The House, August 17, 1954: should its negotiators accept', 'the Senate\'s prison clause for Communist Party members?']) + 70
    k = (R - L - 50) / (n['D', 'yes'] + n['R', 'no']); ax = L + round(n['D', 'yes'] * k) + 13
    c.t(ax - 30, y, 'For prison', 88, INK, 750, 'ra'); c.t(ax + 30, y, 'Against', 88, INK, 750); y += 150
    for p, name, col in (('D', 'Democrats', BLUE), ('R', 'Republicans', RED)):
        a, b = n[p, 'yes'], n[p, 'no']; c.t(L, y, name, 92, col, 750); y += 125; h = 330
        c.d.rectangle([ax - 12 - a * k, y, ax - 12, y + h], fill=col); c.d.rectangle([ax + 12, y, ax + 12 + b * k, y + h], fill=col)
        c.t(ax - 50, y + h // 2, str(a), 240, PAPER, 800, 'rm')
        if b > 9: c.t(ax + 50, y + h // 2, str(b), 240, PAPER, 800, 'lm')
        else: c.t(ax + 12 + b * k + 45, y + h // 2, str(b), 240, col, 800, 'lm')
        y += h + 70
    c.d.rectangle([ax - 3, y - 2 * 330 - 2 * 70 - 125 - 20, ax + 3, y - 50], fill=INK)
    y += 25; c.t(L, y, 'What came out on August 19', 96, INK, 750); y += 145
    for l in ('"upon conviction, be punished" was struck out. Members became', '"subject to all the provisions and penalties of the', 'Internal Security Act of 1950" instead.', 'The Senate passed that 79 to 0, the House 265 to 2.'): c.t(L, y, l, 84, INK2); y += 112
    c.foot(y + 50, ['One independent voted yes: 208 to 100 in all. 124 members didn\'t vote.', 'Source: Congressional Record, August 17, 1954, page 14851 (roll call 144),', 'and August 19, pages 15121, 15236 and 15237. Parties: lists of the 83rd Congress.']); c.save('CARD_2.png')
if __name__ == '__main__': card1(); card2()
