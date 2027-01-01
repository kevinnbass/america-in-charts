#!/usr/bin/env python3
"""Draws CARD.png: abortions a year beside the ten largest causes of death. Needs Pillow."""
import os, sys
sys.dont_write_bytecode = True; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, WHO_SAYS, TOP, ALL
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20'
W, H, L, R = 3000, 3750, 135, 2865
PLAIN = {'Ischaemic heart disease': 'Coronary disease', 'Stroke': 'Stroke', 'Chronic obstructive pulmonary disease': 'Lung disease (COPD)', 'Lower respiratory infections': 'Lung infections', 'Alzheimer disease and other dementias': 'Dementia', 'Diabetes mellitus': 'Diabetes', 'Trachea, bronchus, lung cancers': 'Lung cancer', 'Hypertensive heart disease': 'High blood pressure*', 'Kidney diseases': 'Kidney disease', 'Diarrhoeal diseases': 'Diarrhea'}
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
im = Image.new('RGB', (W, H), PAPER); d = ImageDraw.Draw(im)
def t(x, y, s, size, col=INK, wt=400, a='la', k='i'):
    f = font(k, size, wt); b = d.textbbox((x, y), s, font=f, anchor=a); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= H, ('text runs out', s, b); d.text((x, y), s, font=f, fill=col, anchor=a); return b
t(L, 95, 'THE WHOLE WORLD', 72, MUTE, 600); d.rectangle([L, 205, R, 208], fill=LINE)
title = ['Abortion ends more lives', 'than every cause of', 'death combined']; z = 262; y = 250
while max(d.textlength(s, font=font('n', z, 650)) for s in title) > R - L: z -= 2
for s in title: t(L, y, s, z, INK, 650, k='n'); y += int(z * 1.05)
t(L, y + 35, 'Millions a year', 92, INK2); y += 190
X0, X1 = 1130, 2480; X = lambda q: X0 + (X1 - X0) * q / WHO_SAYS
h = 185; t(L, y + h / 2, 'Abortion', 150, ACCT, 700, 'lm'); d.rectangle([X0, y, X(WHO_SAYS), y + h], fill=ACC); t(X1 + 40, y + h / 2, f'{WHO_SAYS:.0f}', 250, ACCT, 700, 'lm'); y += h + 50
for v, n in TOP:
    q = v / 1e6; t(L, y + 50, PLAIN[n], 92, INK, 400, 'lm'); d.rectangle([X0, y, X(q), y + 100], fill=INK2); t(X(q) + 35, y + 50, f'{q:.1f}', 92, INK, 600, 'lm'); y += 146
d.rectangle([L, y + 5, R, y + 8], fill=LINE); y += 50
t(L, y + h / 2, 'All deaths', 120, INK, 700, 'lm'); q = ALL / 1e6; d.rectangle([X0, y, X(q), y + h], fill=INK2); t(X(q) + 40, y + h / 2, f'{q:.0f}', 200, INK, 700, 'lm'); y += h + 55
d.rectangle([L, y, R, y + 3], fill=LINE); y += 32
for s in ('Deaths in 2023. Abortions: yearly average, 2015 to 2019. *Heart disease from it.', 'Source: World Health Organization, 2025 and 2026.'): t(L, y, s, 72, MUTE); y += 92
im = im.crop((0, 0, W, y + 30)); assert im.size[1] <= 1.25 * W, im.size
im.save(os.path.join(ROOT, 'CARD.png'), optimize=True); print('CARD.png', im.size)
