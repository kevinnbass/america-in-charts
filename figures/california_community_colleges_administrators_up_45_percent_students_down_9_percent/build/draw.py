#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, CHANGE, RATIO, whole
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, SOFT, GREY = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#f1dcd2', '#bdb7aa'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s, h): s.i = Image.new('RGB', (W, h), PAPER); s.d = ImageDraw.Draw(s.i); s.h = h
    def t(s, x, y, txt, size, col=INK, wt=400, a='la', k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col, anchor=a); b = s.d.textbbox((x, y), txt, font=f, anchor=a); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= s.h, ('runs out', txt, b); return b
    def head(s, kick, title, sub):
        s.t(L, 95, kick.upper(), 72, MUTE, 600); s.d.rectangle([L, 205, R, 208], fill=LINE); y = 255; z = 236
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in title) > R - L: z -= 2
        for l in title: s.t(L, y, l, z, INK, 650, k='n'); y += int(z * 1.05)
        y += 30
        for l in sub: s.t(L, y, l, 84, INK2); y += 108
        return y
    def foot(s, y, src):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 40
        for l in src: s.t(L, y, l, 70, MUTE); y += 90
        s.i = s.i.crop((0, 0, W, y + 40)); s.h = y + 40
    def save(s, n): assert s.h <= 1.25 * W, s.h; s.i.save(f'{ROOT}/{n}', optimize=True)
def card1():
    c = Card(3750)
    y = c.head('California, 2013-14 to 2023-24', ["California's community colleges:", 'administrators up 45%,', 'students down 9%'], ['Change in ten years, counted in full-time terms:', 'two half-time jobs, or two half-time students, count as one']) + 95
    unit = (R - L) / 56; zero = L + 10 * unit; top = y
    g = [('Administrators', 'presidents, deans, managers', 'administrator'), ('Support staff', 'clerks, aides, trades', 'support'), ('Faculty', 'with counselors and librarians', 'faculty'), ('Students', '', 'student')]
    for l, more, k in g:
        v = CHANGE[k]; b = c.t(zero + 22, y, l, 96, INK, 700)
        if more: c.t(b[2] + 30, y + 10, more, 84, MUTE)
        y += 135; x = zero + v * unit; hot = k in ('administrator', 'student'); c.d.rectangle([min(x, zero), y, max(x, zero), y + 210], fill=ACCT if k == 'administrator' else ACC if k == 'student' else GREY)
        s = f'{v:+d}%'.replace('-', '\u2212')
        if k == 'administrator': c.t(x - 45, y + 105, s, 230, PAPER, 700, 'rm')
        else: c.t((zero if v < 0 else x) + 45, y + 105, s, 230 if hot else 170, ACCT if hot else INK, 700, 'lm')
        y += 275
    c.d.rectangle([zero - 3, top + 125, zero + 3, y - 45], fill=INK2)
    c.foot(y + 15, ["Staff counts come from the districts. The State Auditor questions their reliability.", 'By a separate count, students were up 26% from 2021-22 to 2025-26.', "Sources: California State Auditor, April 2025, Figure 9; Chancellor's Office, 2026."]); c.save('CARD.png')
def card2():
    ys = list(RATIO); m = {y: RATIO[y]['students_per_administrator'] for y in ys}; n = len(ys) - 1; c = Card(3750)
    c.head("California's community colleges, 2012-13 to 2023-24", ['Students per administrator:', '357 in 2013-14, 224 in 2023-24'], ['Students for each administrator, both counted in full-time terms:', 'two half-time jobs, or two half-time students, count as one'])
    x0, x1, y0, y1 = 300, 2750, 2990, 1230; X = lambda y: x0 + ys.index(y) * (x1 - x0) / n; Y = lambda p: y0 - p * (y0 - y1) / 400
    for p in (0, 100, 200, 300, 400): c.d.rectangle([x0, Y(p) - 2, x1, Y(p) + 1], fill=LINE); c.t(x0 - 30, Y(p), str(p), 78, MUTE, 400, 'rm')
    pts = [(X(y), Y(p)) for y, p in m.items()]; c.d.polygon([(x0, y0)] + pts + [(x1, y0)], fill=SOFT); c.d.line(pts, fill=ACC, width=24, joint='curve')
    for a, b in pts: c.d.ellipse([a - 15, b - 15, a + 15, b + 15], fill=ACC)
    for y in ('2013-14', '2023-24'): x, z = X(y), Y(m[y]); c.d.ellipse([x - 36, z - 36, x + 36, z + 36], fill=ACCT)
    for y in ('2013-14', '2018-19', '2023-24'): b = y != '2018-19'; c.t(X(y), y0 + 35, y, 84, INK if b else MUTE, 700 if b else 400, 'ma')
    a, b = '2013-14', '2023-24'; c.t(X(a), Y(205), f'{whole(m[a])}', 250, INK, 700, 'ls'); c.t(X(a) + 10, Y(205) + 110, 'in 2013-14', 92, INK2, 600, 'ls')
    c.d.rectangle([X(b) - 520, Y(300) - 4, x1 + 2, Y(300) + 4], fill=PAPER)
    c.t(X(b) + 20, Y(315), f'{whole(m[b])}', 250, ACCT, 700, 'rs'); c.t(X(b) + 10, Y(315) + 110, 'in 2023-24', 92, INK2, 600, 'rs')
    y = '2022-23'; c.t(x1 - 25, Y(m[y]) + 120, f'{whole(m[y])} in {y}', 84, INK2, 600, 'rs')
    c.foot(3165, ["Staff counts come from the districts. The State Auditor questions their reliability.", 'By a separate count, students were up 26% from 2021-22 to 2025-26.', "Sources: California State Auditor, April 2025, Table A; Chancellor's Office, 2026."]); c.save('CARD_2.png')
card1(); card2()
