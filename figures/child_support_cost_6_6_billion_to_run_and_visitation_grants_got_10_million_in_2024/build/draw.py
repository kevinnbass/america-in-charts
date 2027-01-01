#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, numbers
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
N = numbers()
def card1():
    c = Card(3750); c.head('United States, fiscal 2024', ['$6.6 billion to collect child support.', '$10 million to see the child.'], ['What governments spent to run the child support system, and the', 'federal grants that help parents see children they live apart from'])
    base, tall = 2890, 1660; b = 900; x1, x2 = L + 200, L + 1630; top = base - tall; f = tall * N['run_federal'] / N['run_total']
    c.d.rectangle([x1, base - f, x1 + b, base], fill=ACCT); c.d.rectangle([x1, top, x1 + b, base - f], fill=ACC)
    c.t(x1 + b / 2, top - 30, '$6.6 billion', 150, ACCT, 700, 'ms'); c.t(x1 + b / 2, (top + base - f) / 2, 'States: $2.6 billion', 84, PAPER, 600, 'mm'); c.t(x1 + b / 2, base - f / 2, 'Federal: $4.0 billion', 84, PAPER, 600, 'mm')
    h = tall * N['visits'] / N['run_total']; c.d.rectangle([x2, base - h, x2 + b, base], fill=ACCT); c.t(x2 + b / 2, base - 60, '$10 million', 150, ACCT, 700, 'ms')
    c.d.rectangle([L, base + 1, R, base + 3], fill=GREY)
    c.t(x1 + b / 2, base + 35, 'Running child support', 84, INK, 600, 'ma'); c.t(x2 + b / 2, base + 35, 'Visitation grants', 84, INK, 600, 'ma')
    c.foot(3090, ['Both bars start at zero, on one scale. The $6.6 billion is an estimate and leaves out', 'bonus payments to the states. Source: Congressional Research Service, June 30, 2026.']); c.save('CARD.png')
def card2():
    c = Card(3750); c.head('United States, fiscal 2024', ['Governments kept about $808 million', 'of child support in 2024'], ['Child support collected for families that got cash welfare', 'and kept to pay that welfare back'])
    base, tall = 2760, 1480; b = 900
    for x, k, who, col in ((L + 200, 'kept_federal', 'Washington', ACCT), (L + 1630, 'kept_states', 'The states', ACC)):
        h = tall * N[k] / 500; c.d.rectangle([x, base - h, x + b, base], fill=col); c.t(x + b / 2, base - h - 30, f'${N[k]} million', 150, ACCT, 700, 'ms'); c.t(x + b / 2, base + 35, who, 92, INK, 600, 'ma')
    c.d.rectangle([L, base, R, base + 4], fill=GREY)
    c.foot(2970, ['Estimates; $808 million is the sum of the two. Families that never had cash welfare', 'get all their child support. Source: Congressional Research Service, June 30, 2026.']); c.save('CARD_2.png')
card1(); card2()
