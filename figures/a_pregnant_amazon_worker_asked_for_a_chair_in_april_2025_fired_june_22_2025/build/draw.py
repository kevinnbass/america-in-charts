#!/usr/bin/env python3
"""Draws CARD.png from sources/ (Python 3 and Pillow). The passage is the complaint's own page, cut into pieces at its word gaps and set in shorter lines; only the yellow is added."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT
from PIL import Image, ImageChops, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, DEEP, MARK = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3c1e', '#ffe27a'
W, L, R = 3000, 135, 2865
PT, OX, OY = 18, 71, 549                       # pixels a point, and the cut's upper left corner on the page, in points
ROWS = [551.9, 579.5]                          # the two printed lines of point 84, top, in points
# (printed line, from, to, marked), in points on the page; each inner list is one line on the card
SET = [[(0, 189.0, 329.2, 0)], [(0, 331.0, 428.2, 0), (0, 431.2, 470.8, 1)], [(0, 472.8, 536.2, 1), (1, 71.9, 131.2, 1)], [(1, 133.2, 250.2, 1)]]
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s): s.i = Image.new('RGB', (W, 4600), PAPER); s.d = ImageDraw.Draw(s.i)
    def t(s, x, y, txt, size, col=INK, wt=400, k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col); b = s.d.textbbox((x, y), txt, font=f); assert b[2] <= R + 5, ('runs out', txt, b); return b[2]
def passage(c, y):
    src = Image.open(f'{ROOT}/sources/complaint_page_20_point_84.png').convert('RGB'); h = 14 * PT; step = h + 46; gap = 2 * PT
    c.d.rectangle([L + 50, y, R, y + 4 * step + 74], fill='#ffffff', outline=LINE, width=4); c.d.rectangle([L, y, L + 16, y + 4 * step + 74], fill=ACC); y += 50
    for row in SET:
        x = L + 95
        for n, a, b, m in row:
            p = piece(src, n, a, b, h)
            if m: p = ImageChops.multiply(p, Image.new('RGB', p.size, MARK))
            c.i.paste(p, (x, y)); x += p.width
            if (n, a, b, m) != row[-1]:
                nxt = row[row.index((n, a, b, m)) + 1]
                if m and nxt[3]: c.d.rectangle([x, y, x + gap, y + h - 1], fill=MARK)
                x += gap
        y += step
    return y + 24 + 74
def piece(src, n, a, b, h):
    top = round((ROWS[n] - OY) * PT); return src.crop((round((a - OX) * PT), top, round((b - OX) * PT), top + h))
def one():
    c = Card(); y = 75; z = 222; lines = ['America wants babies, then makes', 'pregnant women beg for a chair']
    while max(c.d.textlength(l, font=font('n', z, 650)) for l in lines) > R - L: z -= 2
    for l in lines: c.t(L, y, l, z, INK, 650, 'n'); y += int(z * 1.03)
    y += 70; c.t(L, y, 'By her lawsuit, point 84: an Amazon manager tells her', 100, INK, 700); y += 150
    y = passage(c, y)
    c.t(L, y, 'By her lawsuit: what happened in 2025', 100, INK, 700); y += 165; top = y
    steps = [('April', 'She asks for a chair', INK), ('June 16', 'Out in a wheelchair, to a hospital', INK), ('June 17', 'Warned: she could be fired', INK), ('June 22', 'Fired', DEEP)]
    c.d.rectangle([L + 19, top + 75, L + 27, top + 3 * 172 + 75], fill=ACC)
    for d, w, col in steps:
        c.d.ellipse([L - 4, y + 48, L + 50, y + 102], fill=ACC); c.t(L + 105, y + 9, d, 112, col, 700); c.t(L + 660, y + 9, w, 134, col, 650, 'n'); y += 172
    y += 50; c.d.rectangle([L, y, R, y + 3], fill=LINE); y += 30
    for l in ['Amazon says that the accounts "contain inaccuracies and omit important details".', 'No court has ruled on them. Line breaks of the passage changed, yellow added.', 'Sources: complaint of September 8, 2026, federal court in Brooklyn, 1:26-cv-05531,', 'points 81, 84, 92, 93 and 97; The Next Web, September 9, 2026.']: c.t(L, y, l, 64, MUTE); y += 82
    i = c.i.crop((0, 0, W, y + 30)); assert i.height <= 1.25 * W, i.height; i.save(f'{ROOT}/CARD.png', optimize=True); print('CARD.png', i.size)
one()
