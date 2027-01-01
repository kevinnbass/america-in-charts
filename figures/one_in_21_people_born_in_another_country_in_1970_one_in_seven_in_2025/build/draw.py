#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, SHARE, POLLS
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, SOFT = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#f1dcd2'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s, h): s.i = Image.new('RGB', (W, h), PAPER); s.d = ImageDraw.Draw(s.i); s.h = h
    def t(s, x, y, txt, size, col=INK, wt=400, a='la', k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col, anchor=a); b = s.d.textbbox((x, y), txt, font=f, anchor=a); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= s.h, ('runs out', txt, b); return b
    def head(s, kick, title, sub):
        s.t(L, 95, kick.upper(), 72, MUTE, 600); s.d.rectangle([L, 205, R, 208], fill=LINE); y = 255; z = 250
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in title) > R - L: z -= 2
        for l in title: s.t(L, y, l, z, INK, 650, k='n'); y += int(z * 1.05)
        y += 30
        for l in sub: s.t(L, y, l, 92, INK2); y += 118
    def foot(s, y, src):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 40
        for l in src: s.t(L, y, l, 72, MUTE); y += 92
        s.i = s.i.crop((0, 0, W, y + 40)); s.h = y + 40
    def save(s, n): assert s.h <= 1.25 * W, s.h; s.i.save(f'{ROOT}/{n}', optimize=True)
def card1():
    c = Card(3750); c.head('United States, 1850 to 2025', ['Born abroad: 1 in 21', 'in 1970, 1 in 7 in 2025'], ['Share of all people who were born in another country'])
    x0, x1, y0, y1 = 300, 2700, 2940, 1250; X = lambda y: x0 + (y - 1850) * (x1 - x0) / 175; Y = lambda p: y0 - p * (y0 - y1) / 15
    for p in (0, 5, 10, 15): c.d.rectangle([x0, Y(p) - 2, x1, Y(p) + 1], fill=LINE); c.t(x0 - 30, Y(p), f'{p}%', 78, MUTE, 400, 'rm')
    pts = [(X(y), Y(p)) for y, p in SHARE.items()]; c.d.polygon([(x0, y0)] + pts + [(x1, y0)], fill=SOFT); c.d.line(pts, fill=ACC, width=24, joint='curve')
    for (x, y), yr in zip(pts, SHARE): z = 38 if yr in (1890, 1970, 2025) else 15; c.d.ellipse([x - z, y - z, x + z, y + z], fill=ACCT if z == 38 else ACC)
    for y in (1850, 1890, 1930, 1970, 2025): b = y in (1890, 1970, 2025); c.t(X(y), y0 + 55, str(y), 84, INK if b else MUTE, 700 if b else 400, 'ma')
    c.t(X(1890), Y(SHARE[1890]) - 80, f'{SHARE[1890]:.1f}%', 190, INK, 700, 'ms'); c.t(X(2025) + 110, Y(SHARE[2025]) - 80, f'{SHARE[2025]:.1f}%', 190, ACCT, 700, 'rs')
    c.t(X(1970), Y(SHARE[1970]) + 215, f'{SHARE[1970]:.1f}%', 190, INK, 700, 'ms'); c.t(X(1970), Y(SHARE[1970]) + 325, 'the lowest', 92, INK2, 600, 'ms')
    c.foot(3130, ['Dots to 2000: each census. From 2006: the yearly Census survey (not 2020).', "Not an American citizen at birth; today's citizens included.", 'Source: U.S. Census Bureau.']); c.save('CARD.png')
def card2():
    c = Card(3750); c.head('United States, 1965 to 2026', ['Gallup, 41 polls: "more', 'immigration" never got past 34%'], ['Should immigration be increased, decreased', 'or kept at its present level?'])
    x0, x1, y0, y1 = 300, 2420, 2940, 980; X = lambda y: x0 + (y - 1965) * (x1 - x0) / 61; Y = lambda p: y0 - p * (y0 - y1) / 70
    mon = dict(Jan=1, Feb=2, Mar=3, Apr=4, May=5, Jun=6, Jul=7, Sep=9, Oct=10, Dec=12); T = lambda y, d: y + (mon[d[:3]] - 6) / 12
    for p in (0, 20, 40, 60): c.d.rectangle([x0, Y(p) - 2, x1, Y(p) + 1], fill=LINE); c.t(x0 - 30, Y(p), f'{p}%', 78, MUTE, 400, 'rm')
    for k, col in ((4, INK2), (3, ACC)):
        pts = [(X(T(p[0], p[1])), Y(p[k])) for p in POLLS]; c.d.line(pts, fill=col, width=20, joint='curve')
        for x, y in pts: c.d.ellipse([x - 20, y - 20, x + 20, y + 20], fill=col)
    for y in (1965, 1995, 2026): c.t(X(y), y0 + 55, str(y), 84, INK, 700, 'ma')
    m, l = POLLS[-1][3], POLLS[-1][4]; c.t(x1 + 60, Y(m) - 20, f'{m}%', 140, ACCT, 700, 'ls'); c.t(x1 + 60, Y(l) + 30, f'{l}%', 140, INK2, 700, 'lt')
    c.t(X(1975), Y(50), 'Decrease it', 120, INK2, 700, 'ms'); c.t(X(1979), Y(14), 'Increase it', 120, ACCT, 700, 'ms')
    c.foot(3130, ['Every Gallup poll with this question. "Present level" is not drawn: 35% in 2026.', 'Source: Gallup.']); c.save('CARD_2.png')
card1(); card2()
