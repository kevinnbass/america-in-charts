#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, words, steps
from datetime import date
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, SOFT, YEL = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#f1dcd2', '#ffe066'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s, h=3750): s.i = Image.new('RGB', (W, h), PAPER); s.d = ImageDraw.Draw(s.i); s.h = h
    def t(s, x, y, txt, size, col=INK, wt=400, a='la', k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col, anchor=a); b = s.d.textbbox((x, y), txt, font=f, anchor=a); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= s.h, ('runs out', txt, b); return b
    def head(s, kick, title, z=236):
        s.t(L, 95, kick.upper(), 72, MUTE, 600); s.d.rectangle([L, 205, R, 208], fill=LINE); y = 255
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in title) > R - L: z -= 2
        for l in title: s.t(L, y, l, z, INK, 650, k='n'); y += int(z * 1.05)
        return y + 30
    def quote(s, y, text, mark, size):
        x0, x1, top = L + 75, R, y; a = text.index(mark); b = a + len(mark); f = font('n', size, 500); g = font('n', size, 700); sp = s.d.textlength(' ', font=f); rows = [[]]; x = x0; p = 0
        for w in text.split(' '):
            hot = a <= p < b; p += len(w) + 1; n = s.d.textlength(w, font=g if hot else f)
            if x + n > x1: rows.append([]); x = x0
            rows[-1].append((x, w, n, hot)); x += n + sp
        for r in rows:
            for j, (x, w, n, hot) in enumerate(r):
                if hot: s.d.rectangle([x - 10, y - size * .02, x + n + (sp + 1 if j + 1 < len(r) and r[j + 1][3] else 10), y + size * 1.1], fill=YEL)
            for x, w, n, hot in r: s.d.text((x, y), w, font=g if hot else f, fill=INK)
            y += int(size * 1.27)
        s.d.rectangle([L, top + 8, L + 16, y - 15], fill=ACC); return y
    def foot(s, y, src):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 40
        for l in src: s.t(L, y, l, 70, MUTE); y += 88
        s.i = s.i.crop((0, 0, W, y + 35)); s.h = y + 35
    def save(s, n): assert s.h <= 1.25 * W, s.h; s.i.save(f'{ROOT}/{n}', optimize=True); print(n, s.i.size)
def card1():
    c = Card(); S = steps()
    y = c.head('FEMA, COVID medical staffing, one state', ['FEMA took a $1.1 billion', 'estimate backed by one', 'sheet of paper']) + 25
    c.t(L, y, "Homeland Security's inspectors, January 30, 2025:", 92, INK, 650); y += 145
    y = c.quote(y, '"' + words('sheet') + '"', 'one sheet of paper with no itemized costs', 142) + 65
    c.t(L, y, "FEMA's policy wanted an estimate that", 92, INK, 650); y += 145
    y = c.quote(y, '"' + words('policy_unit_costs') + '"', 'not on a lump sum amount', 112) + 65
    b = c.t(L, y, f'${S[0][3] / 1e6:.0f} million', 250, ACCT, 700); x = b[2] + 70
    c.t(x, y + 62, 'is what FEMA first set aside,', 88, INK2, 600); c.t(x, y + 172, 'on September 29, 2020', 88, INK2, 600); y += 360
    c.foot(y, ['FEMA had few past prices to go by in 2020. In 2024, it said that 99% of the', '$6.9 billion it had tested on this project was proper. The inspectors name no state.', 'Source: Homeland Security, Office of Inspector General, OIG-25-13, pp. 3-6 and 19.']); c.save('CARD.png')
def card2():
    S = steps(); c = Card(); up = [s for s in S if s[2]]
    y = c.head('FEMA, COVID medical staffing, one state', ['FEMA set aside $853 million,', 'then $9.55 billion 15 months later'])
    for l in ('Money that FEMA had set aside for the project, after', 'each step, September 2020 to April 2023'): c.t(L, y, l, 84, INK2); y += 108
    x0, x1, y0, y1 = 270, 2820, 2860, 1030; d0, d1 = date(2020, 9, 1), date(2023, 7, 1)
    X = lambda d: x0 + (d - d0).days * (x1 - x0) / (d1 - d0).days; Y = lambda v: y0 - v / 1e9 * (y0 - y1) / 10
    pts = []
    for i, s in enumerate(up): pts += [(X(s[1]), Y(up[i - 1][3] if i else 0)), (X(s[1]), Y(s[3]))]
    pts.append((x1, Y(up[-1][3]))); c.d.polygon(pts + [(x1, y0)], fill=SOFT)
    for v in (0, 5, 10): c.d.rectangle([x0, Y(v * 1e9) - 2, x1, Y(v * 1e9) + 1], fill=LINE); c.t(x0 - 30, Y(v * 1e9), str(v), 78, MUTE, a='rm')
    c.t(x0, Y(10e9) - 30, 'billion dollars', 72, MUTE, a='ls')
    c.d.line(pts, fill=ACC, width=24, joint='curve')
    for s in (up[0], up[4]): c.d.ellipse([X(s[1]) - 36, Y(s[3]) - 36, X(s[1]) + 36, Y(s[3]) + 36], fill=ACCT)
    c.t(X(date(2021, 2, 20)), Y(1.55e9), f'${up[0][3] / 1e6:.0f} million', 170, INK, 700, 'ls'); c.t(X(date(2021, 2, 20)), Y(.75e9), 'September 29, 2020', 84, INK2, 600, 'ls')
    for s in up[1:4]: c.t(X(s[1]) - 28, Y(s[3]) - 12, f'{s[3] / 1e9:.1f}', 84, INK2, 600, 'rs')
    x = X(date(2022, 1, 25)); c.t(x, Y(7.3e9), f'${up[4][3] / 1e9:.2f} billion', 172, ACCT, 700, 'ls'); c.t(x, Y(6.6e9), 'December 27, 2021', 92, INK2, 600, 'ls')
    x = X(up[5][1]); c.t(x + 130, Y(4.45e9), 'April 21, 2023:', 78, INK, 650, 'rs'); c.t(x + 130, Y(3.85e9), 'cut by $500 million', 78, INK2, 500, 'rs'); c.d.rectangle([x - 3, Y(up[5][3]) + 20, x + 3, Y(5.0e9)], fill=INK2)
    for yr in (2021, 2022, 2023): c.d.rectangle([X(date(yr, 1, 1)) - 2, y0, X(date(yr, 1, 1)) + 2, y0 + 25], fill=MUTE); c.t(X(date(yr, 1, 1)), y0 + 40, f'Jan. {yr}', 84, MUTE, a='ma')
    c.foot(3060, ['Set aside isn\'t spent: in April 2023, at least $1.5 billion more was set aside than', 'spent. The one sheet backed the first estimate. Later steps had their own estimates.', 'FEMA said that each step came as the money before it was quickly used up.', 'Source: Homeland Security, Office of Inspector General, OIG-25-13, pp. 3-6 and 18.']); c.save('CARD_2.png')
card1(); card2()
