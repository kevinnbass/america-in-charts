#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, BY, PRES, named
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
YEARS = range(1977, 2027)
def card():
    c = Card(3750); c.head('U.S. federal judges, named for life', ['Ten women judges in 188 years,', 'then 31 of 38 in 2021'], ['Who got the seats on the federal bench, each year from 1977 to 2026'])
    x0, x1, y0, y1 = 330, 2865, 3010, 1120; step = (x1 - x0) / len(YEARS); Y = lambda p: y0 - p * (y0 - y1) / 100; X = lambda y: x0 + (y - 1977) * step
    for y in YEARS:
        w, m = BY[y]; p = 100 * w / (w + m); hit = y == 2021
        c.d.rectangle([X(y) + 4, Y(100), X(y) + step - 5, Y(p)], fill=GREY if hit else '#dfdacd'); c.d.rectangle([X(y) + 4, Y(p), X(y) + step - 5, y0], fill=ACCT if hit else SOFT)
    c.d.rectangle([x0, Y(50) - 3, x1, Y(50) + 2], fill=INK)
    for p in (0, 50, 100): c.t(x0 - 30, Y(p), f'{p}%', 78, INK if p == 50 else MUTE, 600 if p == 50 else 400, 'rm')
    c.t(x0 + 60, Y(78), 'Men', 150, INK2, 700, 'lm'); c.t(X(1992) + 10, Y(9), 'Women', 150, ACCT, 700, 'lm')
    mid = X(2021) + step / 2; c.d.rectangle([mid - 3, 1065, mid + 2, Y(100)], fill=ACCT); c.t(X(2026) + step, 1045, '2021: 31 women, 7 men', 128, ACCT, 700, 'rs')
    for y in (1977, 1990, 2000, 2010, 2021): c.t(X(y) + step / 2, y0 + 35, str(y), 84, INK if y in (1977, 2021) else MUTE, 700 if y in (1977, 2021) else 400, 'ma')
    c.foot(3185, ['Before 1977: ten women and more than 1,800 men. A judge who moves to another', 'court counts again. One judge of 2026, whose sex isn\'t given, is left out.', 'Source: our count, Federal Judicial Center, file of January 2, 2027.']); c.save('CARD.png')
def card_2():
    c = Card(3750); c.head('U.S. federal judges, named for life', ['Kennedy: 126 men, one woman.', 'Nixon: 226 men, one woman.'], ['Every president from 1923 to January 1977, people named to the bench'])
    y, x0 = 1010, 800; k = 1450 / 226
    c.t(2470, y, 'men', 84, INK2, 700, 'ms'); c.t(2730, y, 'women', 84, ACCT, 700, 'ms'); y += 60
    for p in PRES:
        w, m, party = named(p); e = p in ('John F. Kennedy', 'Richard M. Nixon'); last = p.split()[-1]
        c.t(x0 - 40, y + 82, f'{last} ({party[0]})', 92, INK if e else INK2, 700 if e else 400, 'rm')
        c.d.rectangle([x0, y + 12, x0 + m * k, y + 152], fill=INK2 if e else GREY)
        if w: c.d.rectangle([x0 + m * k + 8, y + 12, x0 + (m + w) * k + 8, y + 152], fill=ACCT)
        c.t(2470, y + 82, str(m), 110, INK if e else INK2, 700, 'mm'); c.t(2730, y + 82, str(w), 130, ACCT, 700, 'mm'); y += 212
    c.foot(y + 50, ['D: Democrat, R: Republican. Each person counts once a president.', 'The ten women include two on the Customs Court, which ruled on import duties.', 'Source: our count, Federal Judicial Center, file of January 2, 2027.']); c.save('CARD_2.png')
card(); card_2()
