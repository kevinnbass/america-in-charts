#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, times, claims, expected, ordinary
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, SOFT, GREY = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#f0c3ad', '#8d887c'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s): s.h = 3750; s.i = Image.new('RGB', (W, s.h), PAPER); s.d = ImageDraw.Draw(s.i)
    def t(s, x, y, txt, size, col=INK, wt=400, a='la', k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col, anchor=a); b = s.d.textbbox((x, y), txt, font=f, anchor=a); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= s.h, ('runs out', txt, b); return b
    def over(s, x, y, txt, size, col, wt):
        b = s.d.textbbox((x, y), txt, font=font('i', size, wt), anchor='ms'); s.d.rectangle([b[0] - 20, b[1] - 12, b[2] + 20, b[3] + 8], fill=PAPER); s.t(x, y, txt, size, col, wt, 'ms')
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
    def save(s, n): assert s.h <= 1.25 * W, s.h; s.i.save(f'{ROOT}/{n}', optimize=True); print(n, s.i.size)
def card1():
    a, b = times(); c = Card()
    c.head('New York State\'s finding, 2013', ['The insurance banks picked', 'could cost up to ten times yours'], ['Price of a home policy bought by the bank when the owner\'s', 'own lapsed or fell short, against one that people buy themselves'])
    base, top = 2900, 1150; Y = lambda v: base - v * (base - top) / b
    x1, x2, w1, w2 = 330, 1330, 760, 1300
    for v in (0, 2, 4, 6, 8, 10): c.d.rectangle([x1 - 60, Y(v) - 2, R, Y(v) + 1], fill=LINE); c.t(x1 - 90, Y(v), str(v), 78, MUTE, 400, 'rm')
    c.d.rectangle([x1, Y(1), x1 + w1, base], fill=GREY); c.over(x1 + w1 / 2, Y(1) - 40, '1', 250, INK, 700)
    c.d.rectangle([x2, Y(b), x2 + w2, Y(a)], fill=SOFT); c.d.rectangle([x2, Y(a), x2 + w2, base], fill=ACC)
    c.t(x2 + w2 / 2, Y(6.2), f'{a} to {b}', 380, ACCT, 700, 'mm'); c.t(x2 + w2 / 2, Y(4.3), 'times the price', 120, ACCT, 600, 'mm')
    c.d.rectangle([x1 - 60, base, R, base + 4], fill=GREY)
    c.t(x1 + w1 / 2, base + 35, 'Your own policy', 96, INK, 700, 'ma'); c.t(x2 + w2 / 2, base + 35, 'The bank\'s pick', 96, INK, 700, 'ma')
    c.foot(3110, ['A range, not an average: the State\'s words are "two to ten times higher".', 'Two insurance groups settled and neither admitted nor denied the findings.', 'Source: New York State Department of Financial Services, March 21, 2013.']); c.save('CARD.png')
def card2():
    m = claims(); c = Card()
    c.head('Bank-picked home insurance, 2006 to 2012', ['From 2006 to 2011, claims took', 'under 25 cents per premium dollar'], ['Cents of each premium dollar that went to claims at American', 'Security, part of Assurant, New York\'s largest such insurer'])
    base, top = 2870, 1270; Y = lambda v: base - v * (base - top) / 60; x0, g, b = 330, 362, 270
    for v in (0, 20, 40, 60): c.d.rectangle([x0 - 50, Y(v) - 2, R, Y(v) + 1], fill=LINE); c.t(x0 - 75, Y(v), str(v), 78, MUTE, 400, 'rm')
    for i, (y, v) in enumerate(m.items()):
        x = x0 + i * g; late = y == 2012; c.d.rectangle([x, Y(v), x + b, base], fill=GREY if late else ACC); c.over(x + b / 2, Y(v) - 24, f'{v:g}', 120, INK2 if late else ACCT, 700); c.t(x + b / 2, base + 28, str(y), 84, INK, 600, 'ma')
    c.t(x0 + 6 * g + b / 2, base + 128, 'storm year', 66, MUTE, 400, 'ma')
    e = expected(); c.d.rectangle([x0 - 50, Y(e) - 6, R, Y(e) + 6], fill=INK); c.t(x0, Y(e) + 30, f'{e:g} cents: the share it filed with the State in 1994', 84, INK, 600)
    c.d.rectangle([x0 - 50, base, R, base + 4], fill=GREY)
    c.foot(3120, [f'The rest also covers costs and commissions, not profit alone. Ordinary home insurance:', f'around {ordinary()} cents nationally, historically. Settled, findings neither admitted nor denied.', 'Source: New York State Department of Financial Services, March 21, 2013.']); c.save('CARD_2.png')
card1(); card2()
