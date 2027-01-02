#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, USE, num, has, FIRST, LAST
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, MARK, SOFT, GOLD = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#ffe27a', '#efeadd', '#a87a00'
W, L, R = 3000, 110, 2890
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s): s.i = Image.new('RGB', (W, 3750), PAPER); s.d = ImageDraw.Draw(s.i)
    def t(s, x, y, txt, size, col=INK, wt=400, k='i', a='la'):
        f = font(k, size, wt); b = s.d.textbbox((x, y), txt, font=f, anchor=a); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= 3750, ('runs out', txt, b)
        s.d.text((x, y), txt, font=f, fill=col, anchor=a); return b
    def title(s, y, lines, z):
        while max(s.d.textlength(l, font=font('n', z, 650)) for l, _ in lines) > R - L: z -= 2
        for l, c in lines: s.t(L, y, l, z, c, 650, 'n'); y += int(z * 1.06)
        return y
    def foot(s, y, lines, name):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 36
        for l in lines: s.t(L, y, l, 70, MUTE); y += 90
        i = s.i.crop((0, 0, W, y + 30)); assert i.height <= 1.25 * W, i.height; i.save(f'{ROOT}/{name}', optimize=True); print(name, i.size)
def card1():
    assert has('collins', 'if it is a substitute for butter, unless it is of a pink color') and has('collins', 'a fine of $100')
    c = Card(); y = c.title(75, [('New Hampshire made it a crime', INK), ("to sell margarine that wasn't pink", ACCT)], 250) + 75
    c.t(L, y, 'The law, section 19:', 96, INK2, 600); y += 165; z = 150; f = font('n', z, 500)
    for l in ('"It shall be unlawful to sell ... in this state,', 'any substance ... in imitation of, or as a', 'substitute for, butter or cheese, unless ...', 'and if it is a substitute for butter,'): c.t(L + 30, y, l, z, INK, 500, 'n'); y += 196
    y += 25; z = 222; l = 'unless it is of a pink color."'; f = font('n', z, 650); n = c.d.textlength(l, font=f)
    c.d.rectangle([L + 8, y - 12, L + 30 + n + 28, y + z * 1.14], fill=MARK); c.d.text((L + 30, y), l, font=f, fill=INK); y += 375
    c.d.rectangle([L, y, R, y + 3], fill=LINE); y += 70
    b = c.t(L, y - 30, '$100', 400, ACCT, 750); x = b[2] + 95; q = y + 22
    for l in ('was the fine for an agent who sold', 'one ten-pound package of margarine', 'with the color of butter.'): c.t(x, q, l, 104, INK, 600); q += 134
    y = q + 65
    for l in ('In 1898 the U.S. Supreme Court threw the conviction out:', 'people would refuse pink margarine "at any price".'): c.t(L, y, l, 96, INK2, 500); y += 130
    c.foot(y + 45, ['New Hampshire, Public Statutes of 1891, chapter 127, shortened where the dots stand.', 'The package also had to carry the name "Oleomargarine". The state repealed the law', 'before the ruling. Source: Collins v. New Hampshire, 171 U.S. 30 (1898).'], 'CARD.png')
def card2():
    c = Card(); y = c.title(75, [('Margarine passed butter eight years', INK), ('after Washington dropped its tax', ACCT)], 250) + 25
    c.t(L, y, 'Pounds a person in the United States, each year from 1909', 92, INK2); y += 190
    x0, x1, y1, y0 = 270, 2780, y + 40, 2960; X = lambda v: x0 + (v - 1909) * (x1 - x0) / (LAST - 1909); Y = lambda p: y0 - p * (y0 - y1) / 20
    c.d.rectangle([x0, y1, X(1950.5), y0], fill=SOFT)
    for p in (0, 5, 10, 15, 20): c.d.rectangle([x0, Y(p) - 2, x1, Y(p) + 1], fill=LINE); c.t(x0 - 35, Y(p), str(p), 84, MUTE, 400, 'i', 'rm')
    for i, col in ((0, GOLD), (1, ACCT)):
        pts = [(X(v), Y(num(v, i))) for v in range(1909, LAST + 1)]; c.d.line(pts, fill=col, width=24, joint='curve')
        for q in pts: c.d.ellipse([q[0] - 11, q[1] - 11, q[0] + 11, q[1] + 11], fill=col)
    c.t(X(1910), Y(12.7), 'Butter', 130, GOLD, 700); c.t(X(1910), Y(6.4), 'Margarine', 130, ACCT, 700)
    for j, l in enumerate(('Federal tax on', 'margarine until', 'June 30, 1950')): c.t(X(1910), Y(9.75) + 92 * j, l, 78, INK2, 600)
    c.d.line([(X(FIRST), Y(num(FIRST, 1))), (X(FIRST), Y(13.9))], fill=INK, width=6); q = (X(FIRST), Y(num(FIRST, 1))); c.d.ellipse([q[0] - 32, q[1] - 32, q[0] + 32, q[1] + 32], fill=INK)
    c.t(X(FIRST) + 5, Y(16.9), str(FIRST), 230, INK, 750); c.t(X(FIRST) + 8, Y(14.9), 'margarine is ahead', 88, INK2, 600)
    for v in (1909, 1930, 1950, 1970, 1990, LAST): c.t(X(v), y0 + 35, str(v), 84, INK if v in (1909, 1950, LAST) else MUTE, 700 if v in (1909, 1950, LAST) else 400, 'i', 'ma')
    c.foot(y0 + 190, ['Supply per person, not what was eaten. The tax began in 1886.', 'Wartime rationing of butter helped margarine, too. The margarine', 'numbers end in 2010. Source: U.S. Department of Agriculture.'], 'CARD_2.png')
if __name__ == '__main__': card1(); card2()
