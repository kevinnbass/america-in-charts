#!/usr/bin/env python3
"""Draws CARD.png (the letter, from build/card.json) and CARD_2.png (the price index, from sources/). Python 3 and Pillow."""
import json, os, sys
from pathlib import Path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, YEARS, H, D, rise
import passage
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACCT, GREY = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#9a3e20', '#8f897c'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(f'{ROOT}/build/fonts/' + ('newsreader' if kind == 'n' else 'inter') + '.woff2', size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
def card1():
    d = json.loads(Path(ROOT, 'build', 'card.json').read_text(encoding='utf-8')); bad = passage.rules(d); assert not bad, bad
    im, _ = passage.Card(passage.curl(d)).draw(Path(ROOT, 'build')); im.save(f'{ROOT}/CARD.png', optimize=True)
def card2():
    i = Image.new('RGB', (W, 3450), PAPER); d = ImageDraw.Draw(i)
    def t(x, y, s, size, col=INK, wt=400, a='la', k='i'):
        f = font(k, size, wt); b = d.textbbox((x, y), s, font=f, anchor=a); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= 3450, (s, b); d.text((x, y), s, font=f, fill=col, anchor=a)
    t(L, 95, 'UNITED STATES, MEDICARE AGENCY’S PRICE INDEX', 72, MUTE, 600); d.rectangle([L, 205, R, 208], fill=LINE)
    title = ['Hospital prices rose 41%', 'from 2010 to 2025, doctors’', 'and clinics’ 13%']; z = 236
    while max(d.textlength(l, font=font('n', z, 650)) for l in title) > R - L: z -= 2
    y = 255
    for l in title: t(L, y, l, z, INK, 650, k='n'); y += int(z * 1.05)
    t(L, y + 30, 'Rise in prices since 2010, the year of the law', 84, INK2)
    x0, x1, y0, y1 = 300, 2330, 2860, 1270; X = lambda v: x0 + (v - 2010) * (x1 - x0) / 15; Y = lambda p: y0 - p * (y0 - y1) / 45
    for p in (0, 10, 20, 30, 40): d.rectangle([x0, Y(p) - 2, x1, Y(p) + 1], fill=LINE); t(x0 - 30, Y(p), f'{p}%', 78, MUTE, 400, 'rm')
    for s, col, name in ((D, GREY, ('Doctors', 'and clinics')), (H, ACCT, ('Hospitals',))):
        pts = [(X(v), Y(rise(s, 2010, v))) for v in YEARS]; d.line(pts, fill=col, width=26, joint='curve')
        for x, yy in pts: d.ellipse([x - 20, yy - 20, x + 20, yy + 20], fill=col)
        x, yy = pts[-1]; d.ellipse([x - 36, yy - 36, x + 36, yy + 36], fill=col)
        t(x + 70, yy + 40, f'{rise(s, 2010, 2025):.0f}%', 220, col if s is H else INK2, 700, 'ls')
        for j, n in enumerate(name): t(x + 76, yy + 135 + 92 * j, n, 80, INK2, 600, 'ls')
    for v in (2010, 2015, 2020, 2025): b = v in (2010, 2025); t(X(v), y0 + 35, str(v), 84, INK if b else MUTE, 700 if b else 400, 'ma')
    y = 3050; d.rectangle([L, y, R, y + 3], fill=LINE); y += 40
    for l in ('Hospital prices rose 45% in the ten years before, so one law doesn’t explain it.', 'Percentages counted from the index. Source: Centers for Medicare & Medicaid', 'Services, National Health Expenditures, Table 23, 1980 to 2025.'): t(L, y, l, 70, MUTE); y += 90
    i.crop((0, 0, W, y + 40)).save(f'{ROOT}/CARD_2.png', optimize=True)
card1(); card2()
