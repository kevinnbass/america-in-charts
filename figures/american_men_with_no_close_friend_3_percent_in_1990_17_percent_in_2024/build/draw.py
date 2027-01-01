#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, num
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
def card(name, kick, title, sub, panels, foot):
    im = Image.new('RGB', (W, 3750), PAPER); d = ImageDraw.Draw(im)
    def t(x, y, s, size, col=INK, wt=400, a='la', k='i'):
        f = font(k, size, wt); b = d.textbbox((x, y), s, font=f, anchor=a); assert b[0] >= 40 and b[2] <= W - 40, ('runs out', s, b); d.text((x, y), s, font=f, fill=col, anchor=a)
    t(L, 95, kick.upper(), 72, MUTE, 600); d.rectangle([L, 205, R, 208], fill=LINE); y = 255; z = 236
    while max(d.textlength(l, font=font('n', z, 650)) for l in title) > R - L: z -= 2
    for l in title: t(L, y, l, z, INK, 650, k='n'); y += int(z * 1.05)
    y += 30
    for l in sub: t(L, y, l, 90, INK2); y += 115
    y += 60
    gap = 190; pw = (R - L - gap) / 2; cw = pw / 10; ch = 166
    for i, (p, year, col) in enumerate(panels):
        x0 = L + i * (pw + gap); t(x0, y, f'{p}%', 330, col, 700); t(x0, y + 360, f'in {year}', 100, INK2, 600)
        for k in range(100):                                  # a hundred men, filled from the top left
            cx = x0 + (k % 10 + .5) * cw; cy = y + 540 + (k // 10) * ch; c = (ACC if k < p else '#d6d0c2')
            d.ellipse([cx - 25, cy, cx + 25, cy + 50], fill=c); d.rounded_rectangle([cx - 38, cy + 58, cx + 38, cy + 138], radius=30, fill=c); d.rectangle([cx - 38, cy + 100, cx + 38, cy + 138], fill=c)
    y += 540 + 10 * ch + 45; d.rectangle([L, y, R, y + 3], fill=LINE); y += 40
    for l in foot: t(L, y, l, 70, MUTE); y += 90
    im = im.crop((0, 0, W, y + 40)); assert im.height <= 1.25 * W, im.height; im.save(f'{ROOT}/{name}', optimize=True)
n = num()
card('CARD.png', 'United States, 1990 and 2024', ['Men with no close friend:', f"{n['g90_men_none']}% in 1990, {n['s24_men_none']}% in 2024"], ['Out of every 100 men, how many have no close friend'],
     [(n['g90_men_none'], 1990, INK), (n['s24_men_none'], 2024, ACCT)],
     ['1990: Gallup, by phone. 2024: Survey Center on American Life.', f"Pew asked in other words: {n['p23_men_none']}% of men in 2023, {n['p24_men_none']}% in 2024."])
card('CARD_2.png', 'United States, 1990 and 2021', ['Men with six close friends:', f"{n['g90_men_six']}% in 1990, {n['s21_men_six']}% in 2021"], ['Out of every 100 men, how many have six or more close friends'],
     [(n['g90_men_six'], 1990, INK), (n['s21_men_six'], 2021, ACCT)],
     ['1990: Gallup, by phone.', '2021: Survey Center on American Life, online.'])
