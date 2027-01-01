#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, LEADS, VIABLE, INVEST, ARREST, TOP, TOP_INV, TOP_ARR, EARLIER, HSI_OTHER, ERO_OTHER
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, FIELD = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#f1dcd2'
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
    """one field for all leads; every other shape has its true share of that area"""
    c = Card(3750); y = c.head('ICE, fiscal years 2021 to 2024', ['ICE got 3.1 million overstay', 'leads. It investigated 496.'], ['Areas drawn to scale: the whole field is every lead']) + 30
    h = 1980; c.d.rectangle([L, y, R, y + h], fill=FIELD); px = (R - L) * h / LEADS[4]
    c.t(L + 90, y + 320, f'{LEADS[4]:,}', 330, ACCT, 700, 'ls'); c.t(L + 98, y + 500, 'leads on suspected overstays', 104, INK2, 600, 'ls')
    cx = L + 290; tx = L + 560
    for n, words, cy, col, size in ((VIABLE[4], 'judged fit to pursue', 800, '#dd9377', 190), (INVEST[4], 'investigated', 1240, ACCT, 250), (ARREST[4], 'arrests from those investigations', 1680, INK, 250)):
        s = (n * px) ** .5; yy = y + cy; c.d.rectangle([cx - s / 2, yy - s / 2, cx + s / 2, yy + s / 2], fill=col)
        if s < 60: c.d.ellipse([cx - 75, yy - 75, cx + 75, yy + 75], outline=INK2, width=5)
        b = c.t(tx, yy + size * .30, f'{n:,}', size, INK if n == VIABLE[4] else ACCT, 700, 'ls'); c.t(tx + 6, yy + size * .30 + 125, words, 96, INK2, 600, 'ls')
    c.foot(y + h + 70, ['A lead is a record, not proof of danger. Lead cases of earlier years brought',
                        f'{EARLIER[4]} more arrests, other ICE operations {HSI_OTHER[4] + ERO_OTHER[4]:,}. Source: Homeland Security',
                        'Office of Inspector General, September 29, 2026, tables 2 to 8.']); c.save('CARD.png')
def card_2():
    c = Card(3750); y = c.head('ICE, fiscal years 2021 to 2024', ['ICE investigated 84 of its 1,769', 'highest-threat overstay leads'], ["Every square is one lead with ICE's highest threat rating"]) + 30
    n, cols = TOP[4], 61; rows = -(-n // cols); p = (R - L) / cols
    for i in range(n):
        x, yy = L + (i // rows) * p, y + (i % rows) * p; col = INK if i < TOP_ARR[4] else ACC if i < TOP_INV[4] else '#e6cfc4'
        c.d.rectangle([x + 3, yy + 3, x + p - 4, yy + p - 4], fill=col)
    y += int(rows * p) + 70; x = L
    for num, words, col, size in ((TOP_ARR[4], 'arrests', INK, 250), (TOP_INV[4], 'investigated', ACCT, 250), (n - TOP_INV[4], 'not investigated', MUTE, 250)):
        c.t(x, y + 200, f'{num:,}', size, col, 700, 'ls'); c.d.rectangle([x + 6, y + 268, x + 66, y + 328], fill={INK: INK, ACCT: ACC, MUTE: '#e6cfc4'}[col]); b = c.t(x + 92, y + 330, words, 96, INK2, 600, 'ls'); x = {2: 800, 84: 1720}.get(num)
    c.foot(y + 450, ['The two arrests came from the 84. The rating means the highest potential threat,', "not a proven one. At the end of fiscal 2024, ICE couldn't refer 194 of 205 top leads,", 'partly for lack of a good address. Source: DHS inspector general, September 29, 2026.']); c.save('CARD_2.png')
card(); card_2()
