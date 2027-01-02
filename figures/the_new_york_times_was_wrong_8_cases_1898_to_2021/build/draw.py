#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, CASES, numbers
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACCT, GREY, MARK = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#9a3e20', '#bdb7aa', '#ffe27a'
W, L, R = 3000, 110, 2890
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s): s.i = Image.new('RGB', (W, 3750), PAPER); s.d = ImageDraw.Draw(s.i)
    def t(s, x, y, txt, size, col=INK, wt=400, a='la', k='i', mark=False, right=W - 40):
        f = font(k, size, wt); b = s.d.textbbox((x, y), txt, font=f, anchor=a); assert b[0] >= 40 and b[2] <= right and b[3] <= 3750, ('runs out', txt, b)
        if mark: s.d.rectangle([b[0] - 14, b[1] - 12, b[2] + 14, b[3] + 14], fill=MARK)
        s.d.text((x, y), txt, font=f, fill=col, anchor=a); return b
    def title(s, y, lines, z):
        while max(s.d.textlength(l, font=font('n', z, 650)) for l, _ in lines) > R - L: z -= 2
        for l, c in lines: s.t(L, y, l, z, c, 650, k='n'); y += int(z * 1.04)
        return y
    def wrap(s, txt, size, wt, width):
        f = font('i', size, wt); out = ['']
        for w in txt.split():
            n = (out[-1] + ' ' + w).strip()
            if s.d.textlength(n, font=f) > width: out.append(w)
            else: out[-1] = n
        return out
    def foot(s, y, lines, name):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 32
        for l in lines: s.t(L, y, l, 68, MUTE); y += 86
        i = s.i.crop((0, 0, W, y + 30)); assert i.height <= 1.25 * W, i.height; i.save(f'{ROOT}/{name}', optimize=True); print(name, i.size)
def card1():
    c = Card(); y = c.title(70, [('The New York Times was', INK), ('sure of itself. It was wrong.', ACCT)], 250) + 55
    x1, x2, z = 560, 1740, 116
    c.t(x1, y, 'What it printed', 84, MUTE, 600); c.t(x2, y, 'What was true', 84, MUTE, 600); y += 130
    for yr, a, b in CASES:
        c.d.rectangle([L, y, R, y + 3], fill=LINE); y += 32
        p, q = c.wrap(a, z, 400, x2 - x1 - 70), c.wrap(b, z, 700, R - x2); n = max(len(p), len(q)); assert n <= 2, (yr, p, q)
        c.t(L, y + 106, yr, 150, INK, 650, 'ls', k='n')
        for j, l in enumerate(p): c.t(x1, y + j * 130, l, z, INK2, 400, right=x2 - 20)
        for j, l in enumerate(q): c.t(x2, y + j * 130, l, z, ACCT, 700, right=R + 4)
        y += 130 * n + 34
    c.foot(y, ['1957: the claims, approved by August 24, 2026, are from people downwind of atomic tests', 'who got cancer, or their families, not from tourists. 2021: the numbers cover different months.', 'Sources: each case, with its address, is in the repository america-in-charts.'], 'CARD.png')
def card2():
    n = dict(numbers()); c = Card(); y = c.title(70, [('The Times told tourists how', INK), ('to watch atomic bombs in 1957', ACCT)], 250) + 60
    c.t(L, y, 'The New York Times, summer of 1957:', 92, INK, 650); y += 155
    c.t(L + 30, y, '"There is virtually no danger', 168, INK, 600, k='n', mark=True); y += 210
    c.t(L + 30, y, 'from radioactive fall-out"', 168, INK, 600, k='n', mark=True); y += 290
    c.t(L, y, 'Strength of the bomb, in kilotons', 92, INK, 650); y += 150
    a, b = n['Hiroshima bomb, kilotons'], n['Hood test, July 5, 1957, kilotons']; x0, full = 1010, 1590
    for l1, l2, v, col in (('Hiroshima', 'August 6, 1945', a, GREY), ('Nevada', 'July 5, 1957', b, ACCT)):
        c.t(L, y + 20, l1, 104, INK, 700); c.t(L, y + 145, l2, 84, INK2); c.d.rectangle([x0, y, x0 + full * v / b, y + 250], fill=col); c.t(x0 + full * v / b + 35, y + 125, f'{v:.0f}', 190, INK if v == a else ACCT, 700, 'lm', k='n'); y += 310
    y += 70; c.t(L, y, f"{n['downwind claims approved']:,.0f} claims", 210, ACCT, 650, k='n'); y += 245
    c.t(L, y, 'approved by August 24, 2026 for people downwind of atomic', 92, INK2); y += 115
    c.t(L, y, 'tests in Nevada and New Mexico who got cancer', 92, INK2); y += 165
    c.foot(y, ['The claims are from people who lived or worked there, or their families, not tourists.', 'The law pays people who may have gotten cancer from the tests.', 'Sources: Longreads, September 29, 2015; Congressional Research Service, R43956.'], 'CARD_2.png')
card1(); card2()
