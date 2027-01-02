#!/usr/bin/env python3
"""Draws CARD.png out of the count (Python 3 and Pillow). The bars start at zero."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, prices
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, MARK, PALE = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#ffe27a', '#b9b3a6'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
i = Image.new('RGB', (W, 4600), PAPER); d = ImageDraw.Draw(i)
def t(x, y, txt, size, col=INK, wt=400, a='la', k='i'):
    f = font(k, size, wt); d.text((x, y), txt, font=f, fill=col, anchor=a); b = d.textbbox((x, y), txt, font=f, anchor=a); assert b[0] >= 40 and b[2] <= R + 5, ('runs out', txt, b); return b
def rule(y): d.rectangle([L, y, R, y + 3], fill=LINE)
y = 75; title = ["She'd charge the least for a birth.", 'Her rivals had to sign']; z = 250
while max(d.textlength(l, font=font('n', z, 650)) for l in title) > R - L: z -= 2
for l in title: t(L, y, l, z, INK, 650, k='n'); y += int(z * 1.03)
y += 45; t(L, y, 'Charge for a simple birth without insurance, by her complaint', 84, INK2); y += 165
P = prices(); x = 980; step = (R - x - 520) / max(v for _, v in P)
for n, v in P:
    me = n == 'Her birth center'
    t(L, y + 100, n, 96, ACCT if me else INK, 700 if me else 600, 'lm')
    d.rectangle([x, y, x + v * step, y + 200], fill=ACC if me else PALE)
    t(x + v * step + 36, y + 100, f'${v:,}', 128 if me else 112, ACCT if me else INK, 750, 'lm'); y += 250
y += 25; rule(y); y += 55
t(L, y, 'Her complaint of 2022 on birth centers in Georgia:', 84, INK2); y += 135
QS = 142; f = font('n', QS, 600)
for row in ([('"... their operation is effectively', 0)], [('conditioned on ', 0), ('getting permission from', 1)], [('their direct competitors: hospitals."', 1)]):
    X = L
    for s, m in row:
        n = d.textlength(s, font=f); assert X + n <= R, (s, X + n)
        if m: d.rectangle([X - 12, y - 8, X + n + 12, y + 162], fill=MARK)
        d.text((X, y), s, font=f, fill=INK); X += n
    y += 186
y += 40; rule(y); y += 32
for l in ['Hers was planned. The hospitals: the three in Augusta, from the state\'s 2020 questionnaire,', 'our sums from her complaint. One signature was enough, and none of the three signed.', 'In December 2021 the state said no; by the judge\'s order it named other reasons, too.', 'Sources: Chubb v. Noggle, 1:22-cv-03289, complaint, points 2, 29 and 51; order, pages 2 to 4.']: t(L, y, l, 62, MUTE); y += 80
i = i.crop((0, 0, W, y + 30)); assert i.height <= 1.25 * W, i.height; i.save(f'{ROOT}/CARD.png', optimize=True); print('CARD.png', i.size)
