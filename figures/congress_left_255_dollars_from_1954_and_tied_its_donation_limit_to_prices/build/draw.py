#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, NUMBERS, TAX, left, tax
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, SOFT, GREY = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#f1dcd2', '#bdb7aa'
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
LABEL = {'donor': ('Donation limit for a candidate', '$2,000 in 2003, $3,500 for 2026'), 'home': ('Tax-free profit on your home', '$250,000 since 1997'), 'award': ('Job discrimination award', '$300,000 since 1991'),
         'line': ('Social Security tax line', '$25,000 since 1984'), 'loss': ('Net stock loss you can deduct', '$3,000 since 1978'), 'death': ("The widow's payment", '$255 since 1954')}
def card1():
    c = Card(3750); y = c.head('United States, dollar numbers in federal law', ['Congress tied its donation', 'limit to inflation, but not', "the widow's $255"], ['Value kept since the first year shown, in 2025 prices']) + 40
    full = 2110
    for n in [n for n in NUMBERS if n[6]]:
        k = n[0]; a, b = LABEL[k]; p = left(n); hot = k in ('donor', 'death'); col = INK if k == 'donor' else ACCT if k == 'death' else ACC
        q = c.t(L, y, a, 92, INK, 700 if hot else 600); c.t(R, y + 6, b, 84, INK2, 400, 'ra'); y += 128
        x = L + full * p / 100; c.d.rectangle([L, y, L + full, y + 130], fill='#efebe1'); c.d.rectangle([L, y, x, y + 130], fill=col)
        c.t(R, y + 65, f'{p:.0f}%', 190 if hot else 150, col if hot else ACCT, 700, 'rm'); y += 240
    c.foot(y - 40, ['Six numbers, picked; single people, biggest companies. Donation limit: one person,', 'each election (PACs have other rules), $1,000 from 1976 to 2002. Prices: consumer', 'price index, yearly, to 2025. Our arithmetic.', 'Sources: U.S. Code, Federal Election Commission, Minneapolis Fed.']); c.save('CARD.png')
def card2():
    K = 'returns_with_taxable_benefits'; Y0 = [int(r['year']) for r in TAX]; m = {y: tax(y, K) / 1e6 for y in Y0}; a, z = Y0[0], Y0[-1]; c = Card(3750)
    c.head('United States, income tax returns', ['Taxed Social Security:', '6.6 million returns in 1995,', '25.7 million in 2023'], ['Returns on which part of the Social Security is taxable income,', 'every year. The income line has been the same since 1984'])
    x0, x1, y0, y1 = 250, 2750, 2960, 1400; X = lambda y: x0 + (y - a) * (x1 - x0) / (z - a); Y = lambda p: y0 - p * (y0 - y1) / 30
    for p in (0, 10, 20, 30): c.d.rectangle([x0, Y(p) - 2, x1, Y(p) + 1], fill=LINE); c.t(x0 - 30, Y(p), str(p), 78, MUTE, 400, 'rm')
    c.t(x0, Y(30) - 30, 'million returns', 78, MUTE, 400, 'ls')
    pts = [(X(y), Y(p)) for y, p in m.items()]; c.d.polygon([(x0, y0)] + pts + [(x1, y0)], fill=SOFT); c.d.line(pts, fill=ACC, width=24, joint='curve')
    for y in Y0: c.d.ellipse([X(y) - 18, Y(m[y]) - 18, X(y) + 18, Y(m[y]) + 18], fill=ACC)
    for y in (a, z): c.d.ellipse([X(y) - 36, Y(m[y]) - 36, X(y) + 36, Y(m[y]) + 36], fill=ACCT)
    for y in (a, 2005, 2015, z): b = y in (a, z); c.t(X(y), y0 + 35, str(y), 84, INK if b else MUTE, 700 if b else 400, 'ma')
    c.t(X(a) + 40, Y(m[a]) - 420, f'{m[a]:.1f}', 230, INK, 700, 'ls'); c.t(X(a) + 50, Y(m[a]) - 315, 'million', 92, INK2, 600, 'ls')
    c.t(X(z) - 60, Y(8.2), f'{m[z]:.1f}', 250, ACCT, 700, 'rs'); c.t(X(z) - 70, Y(8.2) + 110, 'million', 92, INK2, 600, 'rs')
    c.foot(3135, ['Taxable does not always mean that tax was owed. More retirees are part of the rise.', 'Estimates from a sample of returns. Source: IRS, Individual Income Tax Returns.']); c.save('CARD_2.png')
card1(); card2()
