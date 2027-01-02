#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, STEPS, HOME, share
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, GREY = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#bdb7aa'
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
    def dot(s, x, y, r, col): s.d.ellipse([x - r, y - r, x + r, y + r], fill=col)
    def save(s, n): assert s.h <= 1.25 * W, s.h; s.i.save(f'{ROOT}/{n}', optimize=True)
def card():
    c = Card(3750); c.head('American men aged 15 to 34, 2003 to 2025', ['Young men fixing things: 10 to 6.', 'Playing games: 16 to 34.'], ['Of every 100, how many did it on an average day'])
    x0, x1, y0, y1 = 290, 2250, 2980, 1130; Y = lambda p: y0 - p * (y0 - y1) / 36; X = lambda y: x0 + (sum(y) / 2 - 2004) * (x1 - x0) / 20
    for p in (0, 10, 20, 30): c.d.rectangle([x0, Y(p) - 2, x1, Y(p) + 1], fill=LINE); c.t(x0 - 75, Y(p), str(p), 78, MUTE, 400, 'rm')
    for what, col, dark, lab in (('games', GREY, INK2, ('play', 'games')), ('repairs', ACC, ACCT, ('fix', 'things'))):
        v = [share(what, y)[0] for y in STEPS]; pts = [(X(y), Y(p)) for y, p in zip(STEPS, v)]; c.d.line(pts, fill=col, width=26, joint='curve')
        for i, ((x, y), p) in enumerate(zip(pts, v)):
            e = i in (0, len(v) - 1); c.dot(x, y, 36 if e else 20, dark if e else col)
            if i == 0: c.t(x - 36, y - 62, f'{p:.0f}', 180, dark, 700, 'ls')
            elif not e: c.t(x - 12, y - 52, f'{p:.0f}', 84, dark, 600, 'ms')
        x, y = pts[-1]; b = c.t(x + 70, y + 20, f'{v[-1]:.0f}', 270, dark, 700, 'lm'); 
        for j, l in enumerate(lab): c.t(*((x + 75, b[3] + 40 + j * 105) if what == 'games' else (b[2] + 45, b[1] - 5 + j * 105)), l, 92, dark, 600)
    for y in (STEPS[0], STEPS[2], STEPS[4], STEPS[7]): e = y in (STEPS[0], STEPS[7]); c.t(X(y), y0 + 45, f'{y[0]}-{str(y[1])[2:]}', 84, INK if e else MUTE, 700 if e else 400, 'ma')
    c.foot(3160, ['Fixing: repairs and upkeep of house, car, appliances, tools. Games: on a screen', 'or a table. Each dot is two or three years; 2020 is left out. Our count.', 'Source: Bureau of Labor Statistics, American Time Use Survey, 2003-2025.']); c.save('CARD.png')
def card_2():
    c = Card(3750); c.head('Merit badges of the Boy Scouts, 1945 to 2025', ["Home Repairs: the Scouts'", 'No. 1 badge, then No. 111'], ['Its place among all merit badges earned in the year'])
    x0, x1, y0, y1 = 430, 2640, 2960, 1180; X = lambda y: x0 + (y - 1945) * (x1 - x0) / 80; Y = lambda r: y1 + (r - 1) * (y0 - y1) / 140
    for r in (1, 50, 100, 141): c.d.rectangle([x0, Y(r) - 2, x1, Y(r) + 1], fill=LINE); c.t(x0 - 60, Y(r), f'No. {r}', 78, MUTE, 400, 'rm')
    ys = [y for y in sorted(HOME) if HOME[y][1]]; pts = {y: (X(y), Y(HOME[y][1])) for y in ys}
    for a, b in zip(ys, ys[1:]):
        if b - a == 1: c.d.line([pts[a], pts[b]], fill=ACC, width=24)
        else:
            (xa, ya), (xb, yb) = pts[a], pts[b]; n = max(1, round(((xb - xa) ** 2 + (yb - ya) ** 2) ** .5 / 46))
            for k in range(n): f, g = (k + .25) / n, (k + .75) / n; c.d.line([(xa + (xb - xa) * f, ya + (yb - ya) * f), (xa + (xb - xa) * g, ya + (yb - ya) * g)], fill=GREY, width=12)
    for y in ys: c.dot(*pts[y], 17, ACC)
    for y in (1950, 2025): c.dot(*pts[y], 38, ACCT)
    c.t(X(1945) - 10, Y(13), 'No. 1', 220, INK, 700, 'lt'); c.t(X(1945), Y(32), '1946 to 1957', 92, INK2, 600, 'lt')
    c.t(X(2002), Y(135), 'No. 111', 250, ACCT, 700, 'rs'); c.t(X(2003.5), Y(135), 'of 141 in 2025', 92, INK2, 600, 'ls')
    c.t(X(1945), Y(66), 'Dashed: the history', 84, MUTE, 400, 'lm'); c.t(X(1945), Y(66) + 105, 'page gives no rank', 84, MUTE, 400, 'lm')
    for y in (1945, 1965, 1985, 2005, 2025): e = y in (1945, 2025); c.t(X(y), y0 + 50, str(y), 84, INK if e else MUTE, 700 if e else 400, 'ma')
    c.foot(3160, ['111 badges in 1950, 141 in 2025. It was not required for Eagle in April 1950.', 'Sources: Scoutmaster Bucky, badge history; On Scouting magazine, March 2026.']); c.save('CARD_2.png')
card(); card_2()
