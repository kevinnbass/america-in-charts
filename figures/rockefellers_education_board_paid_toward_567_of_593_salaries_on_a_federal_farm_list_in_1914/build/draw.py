#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, NAMES, WITH
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACCT, YELLOW, PALE = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#9a3e20', '#ffe45c', '#bdb7aa'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s): s.i = Image.new('RGB', (W, 3750), PAPER); s.d = ImageDraw.Draw(s.i)
    def t(s, x, y, txt, size, col=INK, wt=400, a='la', k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col, anchor=a); b = s.d.textbbox((x, y), txt, font=f, anchor=a); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= 3750, ('runs out', txt, b); return b
    def head(s, kick, title, sub=()):
        s.t(L, 95, kick.upper(), 72, MUTE, 600); s.d.rectangle([L, 205, R, 208], fill=LINE); y = 250; z = 236
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in title) > R - L: z -= 2
        for l in title: s.t(L, y, l, z, INK, 650, k='n'); y += int(z * 1.05)
        y += 40
        for l in sub: s.t(L, y, l, 84, INK2); y += 108
        return y
    def foot(s, y, src, name):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 40
        for l in src: s.t(L, y, l, 70, MUTE); y += 90
        y += 40; assert y <= 1.25 * W, y; s.i.crop((0, 0, W, y)).save(f'{ROOT}/{name}', optimize=True); print(name, W, y)
def card1():
    c = Card(); y = c.head("A page by the board's chairman, 1913", ["Rockefeller's education board dreamed", "small for other people's children"]) + 10
    m = Image.open(f'{ROOT}/sources/gates_1913_page_6_passage.png').convert('L'); x0, y0, x1 = 46, 183, 1246; n = 12; k = (R - L) / (x1 - x0)
    # yellow marks in the picture's own pixels: line of the crop, from x, to x
    for ln, a, b in ((0, 322, 1236), (1, 52, 1236), (4, 726, 1236), (5, 56, 1032), (9, 1072, 1236), (10, 56, 1236), (11, 52, 322)):
        c.d.rectangle([L + (a - x0) * k, y + (ln * 50 + 2) * k, L + (b - x0) * k, y + (ln * 50 + 49) * k], fill=YELLOW)
    ink = m.crop((x0, y0, x1, y0 + n * 50 + 2)); ink = ink.resize((R - L, int(ink.height * k)), Image.LANCZOS).point(lambda v: 255 - v)
    c.i.paste(Image.new('RGB', ink.size, INK), (L, y), ink); y += ink.height + 35
    c.t(L, y, 'The next lines: a child of genius "will surely bud and not be blighted".', 80, INK2); y += 150
    c.d.rectangle([L, y, R, y + 3], fill=LINE); y += 50
    b = c.t(L, y, f'{WITH} of {NAMES}', 265, ACCT, 700); x = b[2] + 70
    for j, l in enumerate(('names on a federal farm list of 1914', "had a monthly sum from Rockefeller's", 'board beside them')): c.t(x, y + 25 + j * 102, l, 74, INK, 600)
    y += 375
    c.foot(y, ["The page doesn't show that the dream was carried out. The list: names paid wholly", 'or in part by the board, many also by state or county. Sources: F. T. Gates,', '"The Country School of To-morrow", page 6; Congressional Record, April 14, 1914.'], 'CARD.png')
def card2():
    c = Card(); y = c.head('The list that the Senate asked for, April 1914', ["Rockefeller's board paid toward 567", 'of 593 salaries on a federal list'], ['Each square is one name on the list of people in the farm work of the', 'Department of Agriculture in the South. The Department paid $1 a year.']) + 40
    g = (R - L) / 33
    for i in range(NAMES):
        x, t = L + (i % 33) * g, y + (i // 33) * g
        if i < WITH: c.d.rectangle([x + 6, t + 6, x + g - 6, t + g - 6], fill=ACCT)
        else: c.d.rectangle([x + 6, t + 6, x + g - 6, t + g - 6], outline=MUTE, width=6)
    y += int(18 * g) + 45
    b = c.t(L, y, str(WITH), 250, ACCT, 700); c.t(b[2] + 50, y + 50, 'with a monthly sum from', 84, INK, 600); c.t(b[2] + 50, y + 152, "Rockefeller's board", 84, INK, 600)
    b = c.t(1950, y, str(NAMES - WITH), 250, MUTE, 700); c.t(b[2] + 50, y + 50, 'without', 84, INK, 600); c.t(b[2] + 50, y + 152, 'one', 84, INK, 600)
    c.foot(y + 345, ['"Wholly or in part": many were also paid by state or county, some for only one to', "four months a year. 321 of the 593 stand under girls' clubs.", 'Counted from the Congressional Record, April 14, 1914, pages 6653 to 6657.'], 'CARD_2.png')
card1(); card2()
