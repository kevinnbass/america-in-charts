#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, YEARS, val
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
def child(d, x, base, h, col):
    """a small standing figure, x is its middle"""
    r = h * .17; d.ellipse([x - r, base - h, x + r, base - h + 2 * r], fill=col)
    top = base - h + 2 * r + h * .035; w = h * .165; d.rounded_rectangle([x - w, top, x + w, base - h * .30], radius=w * .62, fill=col)
    g = h * .025; d.rounded_rectangle([x - w * .86, base - h * .45, x - g, base], radius=w * .3, fill=col); d.rounded_rectangle([x + g, base - h * .45, x + w * .86, base], radius=w * .3, fill=col)
def rows(c, y, counts, labels, h, most):
    left = 830; gap = (R - left) / most
    for i, (n, (a, b)) in enumerate(zip(counts, labels)):
        last = i == 2; base = y + h; col = ACCT if last else ACC if i == 1 else INK2
        c.t(L, base - h * .30, str(n), 300, ACCT if last else INK, 700, 'ls'); c.t(L, base - h * .30 + 105, a, 88, INK, 600, 'ls')
        if b: c.t(L, base - h * .30 + 205, b, 84, ACCT, 600, 'ls')
        for j in range(n): child(c.d, left + gap * (j + .5), base, min(h * .86, gap * 2.45), col)
        y = base + 75
        if not last: c.d.rectangle([L, y, R, y + 3], fill=LINE); y += 75
    return y
LAB = (('Around 1950', ''), ('Early 2020s', ''), ('Around 2095', 'expected'))
def card1():
    c = Card(3750); y = c.head('China, cousins of a newborn baby', ["China's babies had eleven cousins.", "They're heading for one."], ['Living cousins of an average Chinese baby on the day it is born'])
    y = rows(c, y + 90, [round(val('CHN', '0-4', t)) for t in YEARS], LAB, 520, 11)
    c.foot(y + 70, ['Estimates from a model of births and deaths, rounded: 10.7, 2.3 and 1.1. Likely range for', '2095: 0.7 to 1.5. Source: Alburez-Gutierrez, Williams and Caswell, PNAS, 2023.']); c.save('CARD.png')
def card2():
    c = Card(3750); y = c.head('United States, cousins of a grown woman', ['America is losing its cousins, too:', 'fifteen, then ten, then six'], ['Living cousins of an average American woman aged 35 to 39'])
    y = rows(c, y + 90, [round(val('USA', '35-39', t)) for t in YEARS], LAB, 480, 15)
    c.foot(y + 70, ['Estimates from a model of births and deaths, rounded: 15.3, 9.7 and 5.8. A newborn', 'American: 4.5, 2.1, 1.5. Source: Alburez-Gutierrez, Williams and Caswell, PNAS, 2023.']); c.save('CARD_2.png')
card1(); card2()
