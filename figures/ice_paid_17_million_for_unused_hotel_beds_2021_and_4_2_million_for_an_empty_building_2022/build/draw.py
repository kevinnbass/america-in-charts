#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, LOW, HIGH, UNUSED, CENTERS, TEXAS
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, SOFT, GREY = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#f1dcd2', '#bdb7aa'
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
def card():
    c = Card(3750); y = c.head('Six ICE hotels for migrant families, 2021', [f'ICE paid ${UNUSED:.0f} million for', 'empty hotel beds in 2021'], ['Share of the paid beds that were used, on average,', 'at the fullest and the emptiest of the six hotels']) + 90
    for who, v in (('Fullest hotel, in Phoenix', HIGH), ('Emptiest hotel, in El Paso', LOW)):
        c.t(L, y, who, 110, INK, 700); y += 165; x = L + v / 100 * (R - L); h = 480
        c.d.rectangle([L, y, R, y + h], fill=SOFT); c.d.rectangle([L, y, x, y + h], fill=INK)
        c.t((L + x) / 2, y + h / 2 - 50, f'{v:.0f}%', 230, PAPER, 700, 'mm'); c.t((L + x) / 2, y + h / 2 + 125, 'used', 100, PAPER, 600, 'mm')
        c.t((x + R) / 2, y + h / 2 - 50, f'{100 - v:.0f}%', 230, ACCT, 700, 'mm'); c.t((x + R) / 2, y + h / 2 + 125, 'paid for, empty', 100, ACCT, 600, 'mm'); y += h + 130
    c.foot(y, ['From each hotel\'s opening to June 30, 2021. The other four lie in between.', f'${UNUSED:g} million is the inspectors\' count: empty beds times the daily rate.', 'Source: Homeland Security inspector general, OIG-22-37, April 2022, p. 6.']); c.save('CARD.png')
def card_2():
    c = Card(3750); y = c.head('ICE family centers, January to June 2021', ["ICE's family centers", 'were mostly empty, too'], ['People held on average, and the places under contract']) + 90
    for n, where in (('Dilley', 'Texas'), ('Karnes', 'Texas'), ('Berks', 'Pennsylvania, used only to February')):
        a, b = CENTERS[n]; c.t(L, y, f'{n}, {where}', 104, INK, 700); y += 150; X = lambda v: L + v / 2400 * (R - L); h = 300
        c.d.rectangle([L, y, X(b), y + h], fill=SOFT); c.d.rectangle([L, y, X(a), y + h], fill=INK)
        if n == 'Dilley': c.t(X(a) / 2 + L / 2, y + h / 2, f'{a}', 190, PAPER, 700, 'mm'); c.t(R - 60, y + h / 2, f'of {b:,} places', 150, ACCT, 700, 'rm')
        else: c.t(X(b) + 50, y + h / 2, f'{a}', 190, INK, 700, 'lm'); w = c.d.textlength(f'{a}', font=font('i', 190, 700)); c.t(X(b) + 90 + w, y + h / 2 + 14, f'of {b} places', 150, ACCT, 700, 'lm')
        y += h + 110
    c.foot(y, ["ICE's Covid guidance: use at most 75 percent of capacity.", f'The two Texas centers together were {TEXAS:.0f} percent full.', 'Source: Homeland Security inspector general, OIG-22-37, April 2022, p. 7.']); c.save('CARD_2.png')
card(); card_2()
