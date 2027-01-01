#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, words, product, spending
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, GREY, MARK = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#bdb7aa', '#ffe566'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s): s.i = Image.new('RGB', (W, 3750), PAPER); s.d = ImageDraw.Draw(s.i)
    def t(s, x, y, txt, size, col=INK, wt=400, a='la', k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col, anchor=a); b = s.d.textbbox((x, y), txt, font=f, anchor=a); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= 3750, ('runs out', txt, b)
    def head(s, kick, title, sub):
        s.t(L, 95, kick.upper(), 72, MUTE, 600); s.d.rectangle([L, 205, R, 208], fill=LINE); y = 255; z = 236
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in title) > R - L: z -= 2
        for l in title: s.t(L, y, l, z, INK, 650, k='n'); y += int(z * 1.05)
        y += 30
        for l in sub: s.t(L, y, l, 84, INK2); y += 108
        return y
    def passage(s, y, text, marks, size, x0, x1):
        f, g = font('n', size, 500), font('n', size, 700); sp = s.d.textlength(' ', font=f); hot = [any(text.index(m) <= i < text.index(m) + len(m) for m in marks) for i in range(len(text))]; lines = [[]]; x = x0; p = 0
        for w in text.split(' '):
            h = hot[min(p, len(text) - 1)]; p += len(w) + 1; n = s.d.textlength(w, font=g if h else f)
            if x + n > x1: lines.append([]); x = x0
            lines[-1].append((x, w, n, h)); x += n + sp
        for l in lines:
            for j, (x, w, n, h) in enumerate(l):
                if h: s.d.rectangle([x - 10, y - size * .02, x + n + (sp + 1 if j + 1 < len(l) and l[j + 1][3] else 10), y + size * 1.12], fill=MARK)
            for x, w, n, h in l: s.d.text((x, y), w, font=g if h else f, fill=INK)
            y += int(size * 1.28)
        return y
    def foot(s, y, src, n):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 40
        for l in src: s.t(L, y, l, 70, MUTE); y += 90
        i = s.i.crop((0, 0, W, y + 40)); assert i.height <= 1.25 * W, i.height; i.save(f'{ROOT}/{n}', optimize=True); print(n, i.size)
def card1():
    c = Card(); p = product(); y = c.head('One wound product, April 2023 to June 2024', ['Medicare was billed for far more', 'than the maker reported selling'], []) + 60
    b = p['billed']; c.t(L, y, b[0].upper() + b[1:], 400, ACCT, 700); y += 450; c.t(L, y, 'units billed to Medicare', 110, INK, 600); y += 220
    b = p['sold']; c.t(L, y, b[0].upper() + b[1:], 230, INK, 700); y += 280; c.t(L, y, 'units sold, by the maker\'s own report', 110, INK, 600); y += 240
    c.t(L, y, "In the words of the health department's inspector general:", 84, INK2); y += 140; top = y
    q = words('product_d_sales'); q = '"... ' + q[q.index('the manufacturer'):] + ' ' + words('product_d_billed') + '"'
    y = c.passage(y, q, ['just a few thousand units', 'over 200,000 units'], 124, L + 75, R); c.d.rectangle([L, top + 8, L + 16, y - 15], fill=ACC); y += 60
    c.foot(y, ['Possible explanations in the report: an early stockpile, wrong sales reports, or bills for', 'product never bought. It picks none, and it did not verify the claims data on its own.', 'Source: HHS Office of Inspector General, OEI-BL-24-00420, September 2025, p. 8.'], 'CARD.png')
def card2():
    c = Card(); m = spending(); y = c.head('Skin substitutes, 2021 to 2025', ["Medicare's skin substitute bill: $1 billion", 'in 2021, $18.4 billion in 2025'], ['Billion dollars a year, paid by Medicare and its patients', 'for coverings that help wounds heal'])
    y0, y1 = 3080, y + 330; w = 400; g = (R - L - 5 * w) / 4
    for i, (yr, v, s) in enumerate(m):
        x = L + i * (w + g); t = y0 - v * (y0 - y1) / m[-1][1]; e = i == 4; c.d.rectangle([x, t, x + w, y0], fill=ACCT if e else GREY); c.t(R if e else x + w / 2, t - 35, f'${v:.1f}', 230 if e else 150, ACCT if e else INK, 700, 'rs' if e else 'ms')
        c.t(x + w / 2, y0 + 40, str(yr), 96, INK, 700, 'ma')
    c.d.rectangle([L, y0, R, y0 + 4], fill=INK2)
    c.foot(y0 + 200, ['Original Medicare, not adjusted for inflation. 2025 is preliminary. 2022 is a', 'subtraction of two rounded totals. In 2026 most went to one flat rate.', 'Source: Medicare Payment Advisory Commission, Data Book, July 2026.'], 'CARD_2.png')
card1(); card2()
