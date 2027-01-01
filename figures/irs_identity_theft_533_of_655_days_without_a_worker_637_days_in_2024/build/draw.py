#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, Y, ALL24, GOAL, TOTAL, WAIT, AFTER, CASES, ALL26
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
    c = Card(3750); c.head(f'{CASES} closed IRS cases, audited', ['The IRS let identity theft', f'cases sit for {WAIT} days'], ['Average days from the start of a case to its end,', 'cases closed in fiscal 2023'])
    base, top = 3060, 1130; H = lambda d: d * (base - top) / TOTAL
    a0, a1, b0, b1 = L, 900, 1060, R
    c.d.rectangle([a0, base - H(GOAL), a1, base], fill=GREY); m = (a0 + a1) / 2
    c.t(m, base - H(GOAL) - 185, str(GOAL), 210, INK, 700, 'ms'); c.t(m, base - H(GOAL) - 55, 'days: the IRS goal', 78, INK2, 600, 'ms')
    c.d.rectangle([b0, base - H(WAIT), b1, base], fill=ACCT); c.d.rectangle([b0, base - H(TOTAL), b1, base - H(WAIT) - 8], fill=PALE); n = (b0 + b1) / 2
    y = base - H(WAIT) / 2
    c.t(n, y + 30, str(WAIT), 620, PAPER, 700, 'ms'); c.t(n, y + 210, 'days with no worker assigned', 112, PAPER, 600, 'ms')
    c.t(n, base - H(WAIT) - H(AFTER) / 2, f'{AFTER} days after a worker was assigned', 88, INK, 600, 'mm')
    c.d.rectangle([L, base, R, base + 4], fill=INK2)
    c.foot(3130, ['Cases, not all of them proven theft: taxpayers reported 82, the IRS flagged 32.', f'In fiscal 2026 the average was {ALL26} days through June, the IRS says. Source: Treasury', 'Inspector General for Tax Administration, September 21, 2026, pp. 5 and 19.']); c.save('CARD.png')
def card2():
    c = Card(3750); c.head('The IRS, fiscal years 2020 to 2026', ['Identity theft cases: 129 days', 'in 2020, 676 in 2024'], ['Average days from the claim to the closed case'])
    base, tall, g = 2930, 1700, (R - L) / len(Y); b = 300; H = lambda d: d / max(Y.values()) * tall
    for i, (y, d) in enumerate(Y.items()):
        x = L + g * i + (g - b) / 2; hot = y == 2024; c.d.rectangle([x, base - H(d), x + b, base], fill=ACCT if hot else GREY if y == 2020 else ACC)
        c.t(x + b / 2, base - H(d) - 28, str(d), 170 if hot else 140, ACCT if hot else INK, 700, 'ms'); c.t(x + b / 2, base + 28, str(y), 84, INK if y in (2020, 2024) else MUTE, 700 if y in (2020, 2024) else 400, 'ma')
    c.t(L + g * 6.5, base + 130, 'to April', 70, MUTE, 400, 'ma'); c.d.rectangle([L, base, R, base + 4], fill=INK2)
    c.foot(3200, [f'Without cases that have a compliance issue. With them, 2024 is {ALL24} days.', 'Source: National Taxpayer Advocate, reports of January 2025, January 2026', 'and June 2026, from IRS case data.']); c.save('CARD_2.png')
card1(); card2()
