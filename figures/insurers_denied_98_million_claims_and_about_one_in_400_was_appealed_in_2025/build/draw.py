#!/usr/bin/env python3
"""Draws CARD.png (400 denied claims, one appeal) and CARD_2.png (appeals before care that won, all 29 states) from sources/. Python 3 and Pillow."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, NAMES, TOTAL, KIND, WON
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, GREY = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#8d897f'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s): s.i = Image.new('RGB', (W, 3750), PAPER); s.d = ImageDraw.Draw(s.i); s.boxes = []
    def t(s, x, y, txt, size, col=INK, wt=400, a='la', k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col, anchor=a); b = s.d.textbbox((x, y), txt, font=f, anchor=a)
        assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= 3750, ('runs out', txt, b)
        for q, n in s.boxes: assert b[2] <= q[0] or b[0] >= q[2] or b[3] <= q[1] or b[1] >= q[3], ('covers', txt, n)
        s.boxes.append((b, txt)); return b
    def head(s, kick, title, top=232):
        s.t(L, 85, kick.upper(), 72, MUTE, 600); s.d.rectangle([L, 185, R, 188], fill=LINE); y = 225; z = top
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in title) > R - L: z -= 2
        for l in title: s.t(L, y, l, z, INK, 650, k='n'); y += int(z * 1.02)
        return y + 40
    def foot(s, y, src):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 30
        for l in src: s.t(L, y, l, 70, MUTE); y += 84
        s.i = s.i.crop((0, 0, W, y + 30))
    def save(s, n): assert s.i.height <= 1.25 * W, s.i.height; s.i.save(f'{ROOT}/{n}', optimize=True); print(n, s.i.size)
def card1():
    _, denied, filed = TOTAL[KIND[0][0]]
    assert round(denied / 1e6) == 98 and 395 < denied / filed < 410
    c = Card(); y = c.head('Federal insurance marketplace, 2025', ['Insurers denied 98 million', 'claims. About 1 in 400', 'was appealed.'], 232)
    c.t(L, y, 'For every 400 claims that insurers denied,', 84, INK2); c.t(L, y + 104, 'about one appeal was filed', 84, INK2); y += 270
    cols, rows = 25, 16; step = (R - L) / (cols - .22); s = step * .78; hot = 7 * cols + 12
    for n in range(cols * rows):
        x = L + (n % cols) * step; z = y + (n // cols) * step
        if n == hot: hx, hz = x, z
        else: c.d.rectangle([x, z, x + s, z + s], fill='#b9b5aa')
    g = 16; c.d.rectangle([hx - g, hz - g, hx + s + g, hz + s + g], fill=ACC)
    y += rows * step
    c.d.rectangle([L, y + 48, L + s, y + 48 + s], fill='#b9b5aa'); c.t(L + s + 36, y + 48 + s / 2, 'denied claim', 92, INK2, 600, 'lm')
    x = 1080; c.d.rectangle([x, y + 48, x + s, y + 48 + s], fill=ACC); c.t(x + s + 36, y + 48 + s / 2, 'about one appeal filed', 92, ACCT, 700, 'lm')
    c.foot(y + 200, ['Claims denied for any reason, and appeals to the insurer, added up by us. The file', "doesn't follow single claims. Individual medical plans in 29 states, as insurers reported", 'them. Source: Centers for Medicare & Medicaid Services, file of October 22, 2026.']); c.save('CARD.png')
def card2():
    _, filed, won = TOTAL[KIND[3][0]]
    S = sorted(((100 * w / f, NAMES[s], f) for s, (_, f, w) in WON.items()), reverse=True); assert len(S) == 29
    c = Card(); y = c.head('Federal insurance marketplace, 2025', ['Four in ten appeals for', 'refused care won. In', 'South Dakota, seven.'], 226)
    c.t(L, y, "Care refused in advance: share of appeals where the insurer reversed", 78, INK2); c.t(L, y + 98, 'its no in full or in part, all 29 states in the file', 78, INK2); y += 250
    h = 130; half = 15; cw = 1310; gap = (R - L) - 2 * cw; nw = 545; full = cw - nw - 190
    for i, (p, n, f) in enumerate([(100 * won / filed, 'All 29 states', filed)] + S):
        col, row = divmod(i, half); x = L + col * (cw + gap); z = y + row * h; top = i == 0
        c.t(x, z + 46, n, 74, INK, 700 if top else 400, 'lm'); b = full * p / 70
        c.d.rectangle([x + nw, z, x + nw + b, z + 92], fill=INK if top else ACC)
        c.t(x + nw + b + 22, z + 46, f'{p:.0f}%', 80, INK if top else ACCT, 700, 'lm')
    low = min(S, key=lambda r: r[2])
    c.foot(y + half * h + 30, [f'{won:,} of {filed:,} appeals, added up by us. Few appeals swing a lot: {low[1]} had {low[2]}.', 'Patients and doctors choose what to appeal, so a case nobody appealed can be weaker.', 'Source: Centers for Medicare & Medicaid Services, file of October 22, 2026.']); c.save('CARD_2.png')
card1(); card2()
