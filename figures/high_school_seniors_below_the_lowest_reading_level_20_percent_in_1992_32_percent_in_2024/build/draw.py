#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, ALL, LINE, CHANGE
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE_COL, ACC, ACCT, SOFT, GREY = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#e9b9a5', '#bdb7aa'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s, h): s.i = Image.new('RGB', (W, h), PAPER); s.d = ImageDraw.Draw(s.i); s.h = h
    def t(s, x, y, txt, size, col=INK, wt=400, a='la', k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col, anchor=a); b = s.d.textbbox((x, y), txt, font=f, anchor=a); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= s.h, ('runs out', txt, b); return b
    def head(s, kick, title, sub=()):
        s.t(L, 95, kick.upper(), 72, MUTE, 600); s.d.rectangle([L, 205, R, 208], fill=LINE_COL); y = 255; z = 236
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in title) > R - L: z -= 2
        for l in title: s.t(L, y, l, z, INK, 650, k='n'); y += int(z * 1.05)
        y += 30
        for l in sub: s.t(L, y, l, 84, INK2); y += 108
        return y
    def foot(s, y, src):
        s.d.rectangle([L, y, R, y + 3], fill=LINE_COL); y += 40
        for l in src: s.t(L, y, l, 70, MUTE); y += 90
        s.i = s.i.crop((0, 0, W, y + 40)); s.h = y + 40
    def save(s, n): assert s.h <= 1.25 * W, s.h; s.i.save(f'{ROOT}/{n}', optimize=True)
def dot(c, x, y, r, col): c.d.ellipse([x - r, y - r, x + r, y + r], fill=col)
def label(c, x, y, big, words, size, col, a='ls'): c.t(x, y, big, size, col, 700, a); c.t(x + (6 if a[0] == 'l' else -6), y + 122, words, 96, INK2, 600, a)
def card():
    c = Card(3750); c.head('U.S. 12th graders, national reading test, 1992 to 2024', ['32% of high school seniors', 'missed the lowest reading bar'], ['Share scoring below Basic, the lowest of the three levels'])
    x0, x1, y0, y1, top = 365, 2770, 2900, 1090, 40; X = lambda y: x0 + (y - 1992) * (x1 - x0) / 32; Y = lambda v: y0 - v * (y0 - y1) / top
    for v in range(0, 41, 10): c.d.rectangle([x0, Y(v) - 2, x1, Y(v) + 1], fill=LINE_COL); c.t(x0 - 55, Y(v), f'{v}%', 78, MUTE, 400, 'rm')
    pts = [(X(k[0]), Y(ALL[k][0])) for k in LINE]
    c.d.polygon([(pts[0][0], y0)] + pts + [(pts[-1][0], y0)], fill='#f1dcd2'); c.d.line(pts, fill=ACC, width=24, joint='curve')
    for i, p in enumerate(pts): e = i in (0, len(pts) - 1); dot(c, *p, 36 if e else 19, ACCT if e else ACC)
    for k in LINE:
        y = k[0]; e = y in (1992, 2024)
        if y in (1992, 1998, 2005, 2013, 2024): c.t(X(y), y0 + 35, str(y), 84, INK if e else MUTE, 700 if e else 400, 'ma')
    label(c, X(1992) + 60, Y(8.6), '20%', 'in 1992', 250, INK); label(c, X(2024) - 60, Y(15.5), '32%', 'in 2024', 320, ACCT, 'rs')
    c.foot(3075, ['Basic asks a senior to connect details to the overall meaning of a text.', 'Dropouts are not tested. Since 1998, extra help for disabled pupils is allowed.', 'Each dot is a test. Source: National Center for Education Statistics, 2025.']); c.save('CARD.png')
def card_2():
    c = Card(3750); c.head('U.S. 12th graders, national reading test, 1992 to 2024', ['The weakest readers lost', '24 points. The best lost none.'], ['Change in the reading score from 1992 to 2024, by where', 'a senior stands among all seniors (scale of 0 to 500)'])
    Y = lambda v: 1290 - v * 52; w = 400; step = (R - L) / 5; names = (('Weakest', '10th percentile'), ('Weak', '25th'), ('Middle', '50th'), ('Strong', '75th'), ('Best', '90th percentile'))
    for i, (p, n) in enumerate(zip(CHANGE, names)):
        v = CHANGE[p]; x = L + step * (i + .5); end = Y(v); col = ACCT if i == 0 else ACC if v < 0 else GREY
        c.d.rectangle([x - w / 2, min(end, Y(0)), x + w / 2, max(end, Y(0))], fill=col)
        if v < 0: c.t(x, end + 30, f'\u2212{-v:.0f}', 210 if i == 0 else 170, ACCT if i == 0 else INK, 700, 'ma')
        else: c.t(x, Y(0) + 35, 'no clear', 92, INK2, 600, 'ma'); c.t(x, Y(0) + 145, 'change', 92, INK2, 600, 'ma')
        c.t(x, 2860, n[0], 96, INK, 700, 'ma'); c.t(x, 2975, n[1], 66, MUTE, 400, 'ma')
    c.d.rectangle([L, Y(0) - 3, R, Y(0) + 3], fill=GREY)
    c.foot(3110, ['10th percentile: nine in ten seniors read better. 90th: nine in ten read worse.', 'The best: +2 points, within the margin of error. Different seniors in each test.', 'Source: National Center for Education Statistics, 2025, sheet Percentile G12.']); c.save('CARD_2.png')
card(); card_2()
