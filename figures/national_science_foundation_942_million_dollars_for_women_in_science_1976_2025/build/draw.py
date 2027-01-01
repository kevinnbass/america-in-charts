#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, YEARS, BY_YEAR, TOTAL, J
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, MARK = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#ffe27a'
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
    c = Card(3750); c.head('National Science Foundation, 1976 to 2025', ['Washington put $942 million into', 'programs for women in science'], ['Awards by fiscal year through the programs for women and', 'on gender in science and engineering, in 2025 dollars'])
    assert round(TOTAL[1] / 1e6) == 942
    x0, x1, y0, y1 = 330, 2865, 2860, 1230; n = len(YEARS); step = (x1 - x0) / n; Y = lambda m: y0 - m * (y0 - y1) / 50
    for m in (0, 10, 20, 30, 40, 50): c.d.rectangle([x0, Y(m) - 2, x1, Y(m) + 1], fill=LINE); c.t(x0 - 30, Y(m), f'${m}M' if m else '0', 74, MUTE, 400, 'rm')
    for i, y in enumerate(YEARS): x = x0 + i * step; c.d.rectangle([x + 5, Y(BY_YEAR[y][1] / 1e6), x + step - 5, y0], fill=ACC)
    for y in (1976, 1985, 1995, 2005, 2015, 2025): b = y in (1976, 2025); c.t(x0 + (y - 1976 + .5) * step, y0 + 35, str(y), 84, INK if b else MUTE, 700 if b else 400, 'ma')
    c.t(x0 + 40, Y(42.5), '$942 million', 200, ACCT, 700, 'ls'); c.t(x0 + 48, Y(42.5) + 105, 'in 2025 dollars', 92, INK2, 600, 'ls')
    c.foot(3040, ['1,547 awards; those shared with other programs are left out. The office made', 'at least six awards, worth $6 million, that name recruiting or keeping male teachers.', 'Sources: National Science Foundation; consumer price index, Minneapolis Fed.']); c.save('CARD.png')
def card2():
    c = Card(3750); y = c.head('Women in Apprenticeship and Nontraditional Occupations Act, 1992', ["This law counts the jobs short of", "women. It doesn't count men."], []) + 30
    q = [[('"The term \'nontraditional occupation\'', 0)], [('means ', 0), ('jobs in which women make up', 1)], [('25 percent or less', 1), (' of the total number', 0)], [('of workers in that occupation."', 0)]]
    f = font('n', 150, 500); c.d.rectangle([L, y, L + 16, y + 4 * 195 - 20], fill=ACC)
    for l in q:
        x = L + 70
        for s, m in l:
            w = c.d.textlength(s, font=f)
            if m: c.d.rectangle([x - 8, y + 8, x + w + 8, y + 172], fill=MARK)
            c.d.text((x, y), s, font=f, fill=INK); x += w
        assert x < R; y += 195
    c.t(L + 70, y + 15, '29 U.S.C. 2508', 78, MUTE); y += 200
    c.t(L, y, 'Share of men', 96, INK, 700); y += 170; X = lambda p: L + p * (R - L) / 30; top = y
    for r, p, t in ((J[0], 10.7, 'of elementary teachers in public schools, 2020-21'), (J[1], 13.0, "of new bachelor's degrees in registered nursing, 2021-22")):
        assert abs(100 * float(r['men']) / float(r['all']) - p) < .06
        c.t(L, y, t, 84, INK2); y += 120; c.d.rectangle([L, y, X(p), y + 230], fill=ACCT); c.t(X(p) + 40, y + 115, f'{round(p)}%', 210, ACCT, 700, 'lm'); y += 320
    c.d.rectangle([X(25) - 5, top + 120, X(25) + 5, y - 60], fill=INK); c.t(X(25), y - 45, "the law's line, 25%", 84, INK, 700, 'ma'); y += 130
    c.foot(y, ['Another law, on vocational training (20 U.S.C. 2302), counts a shortage of either sex.', 'Sources: U.S. Code, 2024 edition; National Center for Education Statistics,', 'tables 209.22 (2022) and 318.30 (2023).']); c.save('CARD_2.png')
card1(); card2()
