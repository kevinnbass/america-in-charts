#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, STATE, FED, SIX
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
    c = Card(3750)
    y = c.head('U.S. state prisons, end of 2022', ['3.6% of state prisoners', 'were in for drug possession,', '62.3% for violence'], ['Share of prisoners by the most serious offense they were', 'convicted of, all offenses, sentences of more than one year'])
    lab = {SIX[0]: ('Violence', 'murder, rape, robbery, assault'), SIX[1]: ('Property', 'burglary, theft, fraud'), SIX[2]: ('Public order', 'weapons, drunk driving'), SIX[3]: ('Other drug crimes', 'dealing included'), SIX[4]: ('Drug possession', ''), SIX[5]: ('Other', 'or not specified')}
    x0, scale, step, bar = 1180, 1000 / 62.3, 345, 240; y += 90; top = y
    for k in SIX:
        p = float(STATE[k][1]); m = y + bar / 2; col, ink, size = {SIX[0]: (INK, INK, 215), SIX[4]: (ACCT, ACCT, 215)}.get(k, (GREY, INK2, 130)); a, b = lab[k]
        if b: c.t(L, m - 8, a, 100, INK, 700, 'ls'); c.t(L, m + 84, b, 72, INK2, 400, 'ls')
        else: c.t(L, m, a, 112, ACCT, 700, 'lm')
        c.d.rectangle([x0, y, x0 + p * scale, y + bar], fill=col); c.t(x0 + p * scale + 45, m, f'{p}%', size, ink, 700, 'lm'); y += step
    c.d.rectangle([x0 - 6, top - 40, x0 - 2, y - step + bar + 40], fill=GREY)
    c.foot(y + 10, ['Counted by the Bureau of Justice Statistics: 1,039,540 state prisoners, each once.', 'A plea deal can hide a possession charge or make one. Federal prisons are not in it.', 'Source: Prisoners in 2023, tables 16 and 17, September 30, 2025.']); c.save('CARD.png')
def card2():
    c = Card(3750); y = c.head('U.S. state and federal prisons, 2022', ['Federal prisons were different:', '45.9% drugs, 7.3% violence'], ['Share of prisoners by the most serious offense they were', 'convicted of. Drugs of all kinds, possession and dealing together'])
    base, tall = 2790, 1640; g = (R - L) / 4; b = 285
    for i, (k, l) in enumerate((('Violent', 'Violence'), ('Drug', 'Drugs'), ('Public order', 'Public order'), ('Property', 'Property'))):
        mid = L + g * (i + .5)
        for who, t, x, col, ink in (('State', STATE, mid - b - 10, PALE, INK2), ('Federal', FED, mid + 10, ACCT, ACCT)):
            p = float(t[k, k][1]); h = p / 65 * tall; c.d.rectangle([x, base - h, x + b, base], fill=col); c.t(x + b / 2, base - h - 26, f'{p}%', 102, ink, 700, 'ms'); c.t(x + b / 2, base + 28, who, 76, INK if who == 'Federal' else MUTE, 700 if who == 'Federal' else 400, 'ma')
        c.t(mid, base + 155, l, 96, INK, 700, 'ma')
    c.d.rectangle([L, base, R, base + 4], fill=GREY)
    c.foot(3110, ['State: 1,039,540 prisoners, December 31, sentences of more than one year. Federal:', '143,644, September 30, one year or more. Other offenses: 0.7% and 0.3%.', 'Source: Bureau of Justice Statistics, Prisoners in 2023 and Prisoners in 2022.']); c.save('CARD_2.png')
card1(); card2()
