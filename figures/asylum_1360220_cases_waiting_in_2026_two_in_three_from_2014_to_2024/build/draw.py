#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, YEARS, FILED, DONE, WAIT
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, SOFT, GREY = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#e9b9a5', '#bdb7aa'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s, h): s.i = Image.new('RGB', (W, h), PAPER); s.d = ImageDraw.Draw(s.i); s.h = h
    def t(s, x, y, txt, size, col=INK, wt=400, a='la', k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col, anchor=a); b = s.d.textbbox((x, y), txt, font=f, anchor=a); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= s.h, ('runs out', txt, b); return b
    def head(s, kick, title, sub=()):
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
def frame(c, y0, y1, top, step, x0, x1):
    Y = lambda v: y0 - v * (y0 - y1) / top
    for k in range(round(top / step) + 1): v = k * step; c.d.rectangle([x0, Y(v) - 2, x1, Y(v) + 1], fill=LINE); c.t(x0 - 30, Y(v), f'{v // 1000}K' if v else '0', 78, MUTE, 400, 'rm')
    return Y
def patch(c, x, y, num, words, size, col, a='ls'):
    """a number with its words under it, on a patch of paper so that no grid line runs through it"""
    f = c.d.textbbox((x, y), num, font=font('i', size, 700), anchor=a); g = [c.d.textbbox((x, y + 126 + 100 * i), w, font=font('i', 88, 600), anchor=a) for i, w in enumerate(words)]
    c.d.rectangle([min([f[0]] + [q[0] for q in g]) - 14, f[1] - 14, max([f[2]] + [q[2] for q in g]) + 14, g[-1][3] + 12], fill=PAPER); c.t(x, y, num, size, col, 700, a)
    for i, w in enumerate(words): c.t(x, y + 126 + 100 * i, w, 88, INK2, 600, a)
def card():
    c = Card(3750); c.head('Federal immigration service, fiscal years 2014 to 2024', ['Two in three asylum cases from', '2014 to 2024 were still waiting'], ['Cases by the year they were filed, and how many of them were still', 'pending on January 31, 2025'])
    x0, x1, y0 = 330, 2865, 2960; Y = frame(c, y0, 1230, 500000, 100000, x0, x1); g = (x1 - x0) / len(YEARS); b = 178
    for i, y in enumerate(YEARS):
        m = x0 + g * (i + .5); c.d.rectangle([m - b / 2, Y(FILED[y]), m + b / 2, y0], fill=SOFT); c.d.rectangle([m - b / 2, Y(WAIT[y]), m + b / 2, y0], fill=ACCT); e = y in (2014, 2024); c.t(m, y0 + 35, str(y), 78, INK if e else MUTE, 700 if e else 400, 'ma')
    patch(c, x0 + 40, Y(330000), f'{sum(WAIT.values()):,}', ['still waiting', f'out of {sum(FILED.values()):,} filed'], 250, ACCT)
    c.d.rectangle([x0 + 40, 1270, x0 + 110, 1340], fill=ACCT); c.t(x0 + 135, 1305, 'still waiting', 84, INK2, 600, 'lm'); c.d.rectangle([x0 + 760, 1270, x0 + 830, 1340], fill=SOFT); c.t(x0 + 855, 1305, 'no longer waiting', 84, INK2, 600, 'lm')
    c.foot(3135, ['Cases filed with the service, not claims in immigration court. A case can hold', 'a family. Source: Homeland Security, asylum workload, updated August 2026.']); c.save('CARD.png')
def card_2():
    c = Card(3750); c.head('Federal immigration service, fiscal years 2014 to 2024', ['Asylum cases came in faster than', 'they were finished, 11 years straight'], ['Cases filed and cases finished in each fiscal year'])
    x0, x1, y0 = 330, 2130, 2960; Y = frame(c, y0, 1130, 500000, 100000, x0, x1); X = lambda y: x0 + (y - 2014) * (x1 - x0) / 10
    for d, col, mark in ((DONE, INK2, INK), (FILED, ACC, ACCT)):
        pts = [(X(y), Y(d[y])) for y in YEARS]; c.d.line(pts, fill=col, width=24, joint='curve')
        for i, (x, y) in enumerate(pts): r = 36 if i in (0, len(pts) - 1) else 17; c.d.ellipse([x - r, y - r, x + r, y + r], fill=mark if r == 36 else col)
    for y in (2014, 2019, 2024): e = y != 2019; c.t(X(y), y0 + 35, str(y), 84, INK if e else MUTE, 700 if e else 400, 'ma')
    patch(c, x1 + 65, Y(FILED[2024]) + 50, f'{FILED[2024]:,}', ['filed in 2024'], 158, ACCT); patch(c, x1 + 65, Y(DONE[2024]) + 50, f'{DONE[2024]:,}', ['finished in 2024'], 158, INK)
    patch(c, x0 + 40, Y(330000), f'{FILED[2014]:,}', ['filed in 2014'], 140, ACCT); patch(c, x0 + 40, Y(232000), f'{DONE[2014]:,}', ['finished in 2014'], 140, INK)
    c.foot(3135, ['Finished: granted, denied, sent to a judge or closed. In fiscal 2026 more were finished', 'than filed. Sources: Homeland Security, August 2026; USCIS, fiscal 2026.']); c.save('CARD_2.png')
card(); card_2()
