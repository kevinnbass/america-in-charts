#!/usr/bin/env python3
"""python3 build/draw.py : draws CARD.png and its two smaller copies from the same rows that count.py counts (needs Pillow)."""
import os, sys
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from count import rows, ROOT
from PIL import Image, ImageDraw, ImageFont
W, L, R = 3000, 110, 2890
PAPER, INK, SEC, RUST, GRAY, LIGHT, RULE = '#faf9f5', '#141413', '#4a4843', '#9a3e20', '#a59f92', '#e4dfd1', '#cfc9bb'
def font(n, w, serif=False):
    f = ImageFont.truetype(f"{HERE}/fonts/{'newsreader' if serif else 'inter'}.woff2", n); f.set_variation_by_axes([w, 48] if serif else [24, w]); return f
im = Image.new('RGB', (W, 3400), PAPER); g = ImageDraw.Draw(im); y = 60
def spans(x, y, parts, f):
    for s, c in parts: g.text((x, y), s, font=f, fill=c, anchor='ls'); x += f.getlength(s)
f = font(163, 650, True)
for l in ([('Seven European countries take ', INK), ('more', RUST)], [('before the paycheck', RUST), (' than out of it', INK)]): y += 176; spans(L, y, l, f)
f = font(62, 520); y += 116; g.text((L, y), 'Of every 100 that a worker costs the boss. Single, average wage, 2025.', font=f, fill=SEC, anchor='ls')
y += 62; f = font(62, 620); x = L
for c, s in ((RUST, 'gone before the paycheck'), (GRAY, 'taxes out of the paycheck'), (LIGHT, 'reaches the worker')):
    g.rectangle((x, y, x+62, y+62), fill=c); g.text((x+84, y+31), s, font=f, fill=RUST if c == RUST else INK, anchor='lm'); x += 84 + f.getlength(s) + 80
y += 118; rs = rows(); H, half, colw, gap = 119, 19, 1345, 90
nf, nb, vf, sf = font(58, 560), font(58, 760), font(84, 650, True), font(50, 600)
for i, r in enumerate(rs):
    c0 = L + (i // half) * (colw + gap); t = y + (i % half) * H; m = t + H/2; us = r['code'] == 'USA'; top = i < 7
    if us: g.rectangle((c0-24, t+3, c0+colw+24, t+H-3), fill='#ffe27a')
    g.text((c0, m), r['country'], font=nb if us or top else nf, fill=INK, anchor='lm')
    g.text((c0+560, m), f"{r['er']:.0f}", font=vf, fill=RUST, anchor='rm')
    a, w = c0+586, colw-586; x1 = a + w*r['er']/100; x2 = x1 + w*r['out']/100
    g.rectangle((a, t+18, a+w, t+H-18), fill=LIGHT)
    if r['out'] > .05: g.rectangle((x1, t+18, x2, t+H-18), fill=GRAY)
    if r['er'] > .05: g.rectangle((a, t+18, max(x1, a+4), t+H-18), fill=RUST)
    g.text((a+w-16, m), f"{r['net']:.0f}", font=sf, fill=SEC, anchor='rm')
yl = y + 7*H; g.line((L, yl, L+colw, yl), fill=RUST, width=6)
y += half*H + 24; f = font(47, 500)
for l in ('In the seven above the red line, red is longer than gray. Outside Europe, only in Costa Rica. All 38 OECD members.',
          "Not counted: health insurance that a boss buys. With it, America's 7 becomes 16 for a single plan, 27 for a family plan.",
          "Nor what the OECD doesn't book as a tax: in Colombia the boss pays 12% of the wage into the pension system.",
          'Sources: OECD, Taxing Wages 2026; KFF, 2026 Employer Health Benefits Survey; PwC, Colombia.'):
    assert f.getlength(l) <= R-L, l
    y += 62; g.text((L, y), l, font=f, fill=SEC, anchor='ls')
im = im.crop((0, 0, W, round(y+70))); im.save(f'{ROOT}/CARD.png'); print(im.size)
for w in (390, 1000): im.resize((w, round(im.height*w/W)), Image.Resampling.LANCZOS).save(f'{ROOT}/CARD_{w}.png')
