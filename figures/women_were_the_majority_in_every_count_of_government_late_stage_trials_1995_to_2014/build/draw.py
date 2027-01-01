#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, OFF, ONE, added, pct
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, SOFT, PALE, GREY = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#f1dcd2', '#e9b9a5', '#bdb7aa'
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
    c = Card(3750); c.head("The government's late-stage medical trials", ['Women were the majority in every', "count of the government's big trials"], ['Share of the people in late-stage trials paid for by the', 'National Institutes of Health who were women, by year'])
    x0, x1, y0, y1 = 300, 2760, 2960, 1130; X = lambda y: x0 + (y - 1995) * (x1 - x0) / 29; Y = lambda p: y0 - p * (y0 - y1) / 100
    for p in (0, 25, 75, 100): c.d.rectangle([x0, Y(p) - 2, x1, Y(p) + 1], fill=LINE); c.t(x0 - 30, Y(p), f'{p}%', 78, MUTE, 400, 'rm')
    pts = [(X(y), Y(OFF[y][0])) for y in sorted(OFF)]; c.d.polygon([(x0, y0)] + pts + [(X(2014), y0)], fill=SOFT)
    c.d.rectangle([x0, Y(50) - 6, x1, Y(50) + 6], fill=INK); c.t(x0 - 30, Y(50), '50%', 88, INK, 700, 'rm'); c.t(x0 + 40, Y(50) + 30, 'half', 84, INK, 600)
    c.d.line(pts, fill=ACC, width=24, joint='curve')
    for x, y in pts: c.d.ellipse([x - 20, y - 20, x + 20, y + 20], fill=ACC)
    new = [(X(y), Y(pct(added(y))[0])) for y in (2022, 2023, 2024)]; c.d.line(new, fill=ACC, width=12)
    for x, y in new: c.d.ellipse([x - 26, y - 26, x + 26, y + 26], fill=PAPER, outline=ACCT, width=12)
    x, y = new[-1]; c.d.ellipse([x - 36, y - 36, x + 36, y + 36], fill=ACCT)
    c.t(X(1998), Y(OFF[1998][0]) - 45, f'{OFF[1998][0]:.0f}%', 130, INK, 700, 'ms'); c.t(X(2009.5), Y(50) + 30, 'lowest: 53%', 92, INK, 700, 'ma')
    c.t(x1 + 60, Y(pct(added(2024))[0]) - 60, f'{pct(added(2024))[0]:.0f}%', 210, ACCT, 700, 'rs')
    c.t(X(2004.5), Y(22), '20 of 20', 250, INK, 700, 'ms'); c.t(X(2004.5), Y(22) + 115, 'yearly counts above half, 1995 to 2014', 84, INK2, 600, 'ms')
    for y in (1995, 2005, 2014, 2024): b = y != 2005; c.t(X(y), y0 + 35, str(y), 84, INK if b else MUTE, 700 if b else 400, 'ma')
    c.foot(3135, ['1995 to 2014 as printed. 2022 to 2024: reports of 20 institutes, added up here;', '2022 includes 86 million users in one Facebook study. Trials of one sex are included.', 'Sources: National Institutes of Health; Government Accountability Office, 2015.']); c.save('CARD.png')
def card2():
    c = Card(3750); c.head("The government's late-stage medical trials", ['Women-only trials had more people', 'than men-only trials, every year'], ['People in late-stage trials with only women and with only', 'men, National Institutes of Health, by year, in thousands'])
    base, tall = 2760, 1480; ys = sorted(ONE); g = (R - L) / len(ys); b = 112; top = 220000
    for i, y in enumerate(ys):
        mid = L + g * (i + .5)
        for v, x, col, ink in ((ONE[y][0], mid - b - 5, ACCT, ACCT), (ONE[y][1], mid + 5, GREY, INK2)):
            h = v / top * tall; c.d.rectangle([x, base - h, x + b, base], fill=col); c.t(x + b / 2, base - h - 18, f'{v / 1000:.0f}', 76, ink, 700, 'ms')
        c.t(mid, base + 28, str(y), 78, INK if y in (ys[0], ys[-1]) else MUTE, 700 if y in (ys[0], ys[-1]) else 400, 'ma')
    c.d.rectangle([L, base, R, base + 4], fill=GREY)
    c.d.rectangle([L, 2925, L + 70, 2995], fill=ACCT); c.t(L + 100, 2960, 'trials with only women', 88, ACCT, 700, 'lm')
    c.d.rectangle([1400, 2925, 1470, 2995], fill=GREY); c.t(1500, 2960, 'trials with only men', 88, INK2, 700, 'lm')
    c.foot(3080, ['In the trials with both, women were 51% of the women and men over the ten years.', 'The agency printed this split by year for 2003 to 2012. Source: National Institutes', 'of Health, report on fiscal years 2011 and 2012, table 2E.']); c.save('CARD_2.png')
card1(); card2()
