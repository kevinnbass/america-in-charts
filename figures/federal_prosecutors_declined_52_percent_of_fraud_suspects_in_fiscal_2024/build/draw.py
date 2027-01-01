#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, KIND, PARTS, DECL, FRAUD, YEARS
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, SOFT = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#dfc0b2'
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
        y += 40
        for l in sub: s.t(L, y, l, 84, INK2); y += 108
        return y
    def foot(s, y, src):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 40
        for l in src: s.t(L, y, l, 70, MUTE); y += 90
        s.i = s.i.crop((0, 0, W, y + 40)); s.h = y + 40
    def save(s, n): assert s.h <= 1.25 * W, s.h; s.i.save(f'{ROOT}/{n}', optimize=True)
NAMES = {'Regulatory public order': 'Regulatory', 'Other property': 'Other property', 'Other public order': 'Other public order'}
def card():
    c = Card(3750); y = c.head('U.S. attorneys, fiscal year 2024', ['In 2024, federal prosecutors declined', 'more than half their fraud suspects'], ['Share of suspects declined, by kind of crime, October 2023', 'to September 2024'])
    x0, x1, y0, step, bar = 1000, 2385, y + 90, 246, 168; X = lambda v: x0 + v * (x1 - x0) / 52.3
    for i, k in enumerate(PARTS):
        v = float(KIND[k][DECL]); top = y0 + i * step; mid = top + bar / 2; big = k == 'Fraud'; named = k in ('Fraud', 'Drug', 'Immigration')
        c.d.rectangle([x0, top, X(v), top + bar], fill=ACC if big else SOFT); c.t(x0 - 45, mid, NAMES.get(k, k), 112 if big else 92, INK if named else INK2, 700 if named else 400, 'rm')
        c.t(X(v) + 35, mid, f'{v}%', 150 if big else 112 if named else 92, ACCT if big else INK if named else INK2, 700 if named else 500, 'lm')
    end = y0 + 8 * step - (step - bar); c.d.rectangle([x0 - 3, y0 - 30, x0, end + 30], fill=MUTE)
    c.foot(end + 95, ['Suspects, not convicts. A suspect in two matters counts twice. Fraud includes', 'embezzlement, forgery and counterfeiting; tax fraud is in "other public order."', 'Source: Bureau of Justice Statistics, December 2026, table 4.']); c.save('CARD.png')
def card_2():
    c = Card(3750); c.head('U.S. attorneys, fiscal years 2007 to 2024', ['Prosecutors declined 38% of fraud', 'suspects in 2007 and 52% in 2024'], ['Share of fraud suspects declined by federal prosecutors'])
    x0, x1, yb, yt, top = 330, 2790, 2870, 1130, 60; X = lambda y: x0 + (y - 2007) * (x1 - x0) / 17; Y = lambda v: yb - v * (yb - yt) / top
    for v in (0, 20, 40, 60): c.d.rectangle([x0, Y(v) - 2, x1, Y(v) + 1], fill=LINE); c.t(x0 - 30, Y(v), f'{v}%', 78, MUTE, 400, 'rm')
    for run in ([y for y in YEARS if y < 2017], [y for y in YEARS if y > 2017]):
        pts = [(X(y), Y(FRAUD[y])) for y in run]; c.d.polygon([(X(run[0]), Y(0))] + pts + [(X(run[-1]), Y(0))], fill='#f1dcd2'); c.d.line(pts, fill=ACC, width=24, joint='curve')
        for y, p in zip(run, pts): e = y in (2007, 2024); r = 36 if e else 17; c.d.ellipse([p[0] - r, p[1] - r, p[0] + r, p[1] + r], fill=ACCT if e else ACC)
    for y in (2007, 2012, 2017, 2024): e = y in (2007, 2024); c.t(X(y), yb + 35, str(y), 84, INK if e else MUTE, 700 if e else 400, 'ma')
    c.t(X(2007) + 65, Y(20.5), '38.2%', 210, INK, 700, 'ls'); c.t(X(2007) + 70, Y(20.5) + 118, 'in 2007', 92, INK2, 600, 'ls')
    c.t(X(2024) - 60, Y(28), '52.3%', 250, ACCT, 700, 'rs'); c.t(X(2024) - 60, Y(28) + 118, 'in 2024', 92, INK2, 600, 'rs')
    c.foot(3045, ['Suspects, not convicts. These reports give no share for 2017 and changed', 'how they word the categories after it.', 'Source: Bureau of Justice Statistics, editions of August 2010 to December 2026.']); c.save('CARD_2.png')
card(); card_2()
