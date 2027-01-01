#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, COURTS, NOW, shares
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
    c = Card(3750); c.head('U.S. district courts, fiscal year 2024', ['91% of federal defendants pleaded', 'guilty in 2024, 0.3% were acquitted'], ['How the criminal cases of 74,253 defendants ended,', 'share of all defendants'])
    base, tall = 2810, 1480; g = (R - L) / 4; b = 470
    for i, (k, l, col, ink) in enumerate((('pleaded_guilty_percent', ('Pleaded', 'guilty'), PALE, INK2), ('dismissed_percent', ('Case', 'dismissed'), PALE, INK2), ('convicted_at_trial_percent', ('Convicted', 'at trial'), PALE, INK2), ('acquitted_at_trial_percent', ('Acquitted', 'at trial'), ACCT, ACCT))):
        mid = L + g * (i + .5); p = float(NOW[k]); h = p / 91 * tall; last = i == 3
        c.d.rectangle([mid - b / 2, base - h, mid + b / 2, base], fill=col); c.t(mid, base - h - 30, f'{NOW[k].removesuffix(".0")}%', 250 if last else 170, ink, 700, 'ms')
        for j, t in enumerate(l): c.t(mid, base + 45 + 98 * j, t, 88, ACCT if last else INK, 700 if last else 600, 'ma')
    c.d.rectangle([L, base + 1, R, base + 4], fill=GREY)
    c.foot(3110, ['Counted once per case. Few had a trial, so 0.3% is not the chance of winning one.', 'Shares are rounded. The year ended September 30, 2024.', 'Source: Bureau of Justice Statistics, Federal Justice Statistics, 2024, Table 6.']); c.save('CARD.png')
def card2():
    Y4 = {int(p[:4]): float(shares(p)[2]) for p in COURTS if p < '2025'}; c = Card(3750)
    c.head('U.S. district courts, 1990 to 2024', ['Federal trials dried up: 14% of', 'defendants in 1990, 2% in 2024'], ['Share of federal defendants whose case ended in a verdict', 'at trial, guilty or not guilty, by a judge or a jury'])
    x0, x1, y0, y1 = 280, 2865, 2760, 1240; w = (x1 - x0) / 35; X = lambda y: x0 + (y - 1990 + .5) * w; Y = lambda p: y0 - p * (y0 - y1) / 15
    for p in (0, 5, 10, 15): c.d.rectangle([x0, Y(p) - 2, x1, Y(p) + 1], fill=LINE); c.t(x0 - 30, Y(p), f'{p}%', 78, MUTE, 400, 'rm')
    for y, p in Y4.items(): c.d.rectangle([X(y) - w * .4, Y(p), X(y) + w * .4, y0], fill=ACCT if y in (1990, 2024) else PALE)
    for y in (1990, 1995, 2000, 2005, 2010, 2015, 2020, 2024): b = y in (1990, 2024); c.t(R if y == 2024 else X(y), y0 + 35, str(y), 84, INK if b else MUTE, 700 if b else 400, 'ra' if y == 2024 else 'ma')
    c.t(X(1990) + 70, Y(13.9) + 185, f'{Y4[1990]:.0f}%', 250, ACCT, 700, 'ls'); c.t(X(1990) + 80, Y(13.9) + 295, 'in 1990', 92, INK2, 600, 'ls')
    c.t(R, Y(6.7), f'{Y4[2024]:.0f}%', 250, ACCT, 700, 'rs'); c.t(R, Y(6.7) + 110, 'in 2024', 92, INK2, 600, 'rs')
    c.foot(2945, ["The courts' summary tables skip 1991-94 and 1996-99. Fiscal years, 1990 to June.", 'Years before 2015 may not match older tables. Fiscal 2025: 1.9%.', 'At trial in 2024, 220 of 1,723 defendants were acquitted, about 1 in 8.', "Source: Administrative Office of the U.S. Courts, the courts' own count, Table 5.4."]); c.save('CARD_2.png')
card1(); card2()
