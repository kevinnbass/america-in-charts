#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, GA, share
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
    m = {y: share('Georgia', y) for y in GA}; c = Card(3750)
    c.head('Georgia, 1850 to 2025', ['Georgia: 0.7% foreign-born', 'in 1850, 0.7% in 1970,', '11.7% in 2025'], ['Foreign-born people as a share of everyone in the state'])
    x0, x1, y0, y1 = 280, 2750, 3060, 1390; X = lambda y: x0 + (y - 1850) * (x1 - x0) / 175; Y = lambda p: y0 - p * (y0 - y1) / 12
    for p in (0, 3, 6, 9, 12): c.d.rectangle([x0, Y(p) - 2, x1, Y(p) + 1], fill=LINE); c.t(x0 - 30, Y(p), f'{p}%', 78, MUTE, 400, 'rm')
    for run in (range(1850, 2001, 10), range(2006, 2020), range(2021, 2026)):  # no comparable number for 2001 to 2004 and 2020; 2005 stands alone
        pts = [(X(y), Y(m[y])) for y in run]; c.d.polygon([(pts[0][0], y0)] + pts + [(pts[-1][0], y0)], fill=SOFT); c.d.line(pts, fill=ACC, width=24, joint='curve')
        for y, (x, z) in zip(run, pts): r = 20 if y <= 2000 else 12; c.d.ellipse([x - r, z - r, x + r, z + r], fill=ACC)
    x, z = X(2005), Y(m[2005]); c.d.ellipse([x - 17, z - 17, x + 17, z + 17], fill=PAPER, outline=ACC, width=8)
    x = (X(2000) + X(2005)) / 2
    for k in range(int(y1), y0, 40): c.d.rectangle([x - 2, k, x + 2, k + 20], fill=MUTE)
    c.t(x - 28, Y(.3), 'Census', 76, INK2, 600, 'rs'); c.t(x + 28, Y(.3), 'Survey', 76, INK2, 600, 'ls')
    for y in (1850, 1970, 2025): x, z = X(y), Y(m[y]); c.d.ellipse([x - 36, z - 36, x + 36, z + 36], fill=ACCT)
    for y in (1850, 1900, 1970, 2000, 2025): b = y in (1850, 1970, 2025); c.t(X(y), y0 + 35, str(y), 84, INK if b else MUTE, 700 if b else 400, 'ma')
    for y, x, a in ((1850, X(1850) - 10, 'ls'), (1970, X(1966), 'ms')):
        c.t(x, Y(3.25), f'{m[y]:.1f}%', 250, INK, 700, a); c.t(x + (10 if a == 'ls' else 0), Y(3.25) + 110, f'in {y}', 92, INK2, 600, a)
    c.t(X(1997), Y(10), f'{m[2025]:.1f}%', 250, ACCT, 700, 'rs'); c.t(X(1997) - 10, Y(10) + 110, 'in 2025', 92, INK2, 600, 'rs')
    c.foot(3235, ['Foreign-born: not a U.S. citizen at birth. Naturalized citizens are included.', '1850 and 1860 count people held in slavery, 42% of Georgia in 1850.', 'Census: a sample from 1950 on. Hollow dot, 2005: households only. No 2020.', 'Source: Census Bureau.']); c.save('CARD.png')
def card2():
    c = Card(3750); y = c.head('Georgia and the United States', ['Georgia is still under the', 'U.S. share: 11.7% against 14.7%'], ['Foreign-born people as a share of everyone, 1970 and 2025'])
    base, top, w = 3000, 1330, 520; H = lambda p: p / 15 * (base - top)
    for i, yr in enumerate((1970, 2025)):
        mid = L + (R - L) * (.25 + .5 * i); now = yr == 2025
        for j, (a, n) in enumerate((('Georgia', 'Georgia'), ('United States', 'U.S.'))):
            p = share(a, yr); x = mid - w - 20 + j * (w + 40); c.d.rectangle([x, base - H(p), x + w, base], fill=(ACCT if j == 0 else GREY))
            c.t(x + w / 2, base - H(p) - 35, f'{p:.1f}%', 190, ACCT if j == 0 else INK2, 700, 'ms'); c.t(x + w / 2, base + 35, n, 92, INK if j == 0 else INK2, 700 if j == 0 else 600, 'ma')
        c.t(mid, base + 160, str(yr), 130, INK, 700, 'ma')
    c.d.rectangle([L, base, R, base + 4], fill=GREY)
    c.foot(3360, ['Foreign-born: not a U.S. citizen at birth. Naturalized citizens are included.', 'Source: Census Bureau, census sample of 1970 and survey of 2025.']); c.save('CARD_2.png')
card1(); card2()
