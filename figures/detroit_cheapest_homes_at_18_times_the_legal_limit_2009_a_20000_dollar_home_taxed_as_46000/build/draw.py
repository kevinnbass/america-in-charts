#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, YEARS, LIMIT, HOUSE, pct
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
def card1():
    c = Card(3750)
    y = c.head('Detroit, 2009 to 2015', ['Detroit taxed its cheapest homes', 'far over the legal limit'], ['What the city assessed the home at, as a share of its sale price.', 'Average of the cheapest fifth of homes sold.'])
    x0, x1, y0, y1 = L, R, 2960, 1230; Y = lambda p: y0 - p * (y0 - y1) / 1024; step = (x1 - x0) / 7
    for i, yr in enumerate(YEARS):
        p = pct(yr); a = x0 + i * step + 45; b = a + step - 90; c.d.rectangle([a, Y(p), b, y0], fill=ACC)
        c.t((a + b) / 2, Y(max(p, 75)) - 30, f'{p:,}%', 128 if p > 200 else 104, ACCT if p > 200 else INK, 700, 'ms'); c.t((a + b) / 2, y0 + 35, str(yr), 88, INK, 600, 'ma')
    c.d.rectangle([x0, y0 - 2, x1, y0 + 2], fill=INK2); c.d.rectangle([x0, Y(LIMIT) - 7, x1, Y(LIMIT) + 7], fill=INK)
    x = x0 + 2 * step + 45; c.t(x, 1990, 'Legal limit: 50%', 150, INK, 700, 'ls'); c.t(x, 2110, 'the black line, set by the', 88, INK2, 500, 'ls'); c.t(x, 2220, 'state constitution', 88, INK2, 500, 'ls')
    c.foot(3130, ['The typical (median) cheap home was over the line in every year, too.', 'For 2011 and 2012 the study had few sales to use: 218 and 249.', 'Source: Atuahene and Hodge, "Stategraft", draft of August 2016, table 6.']); c.save('CARD.png')
def card2():
    c = Card(3750); y = c.head('One house in Detroit, 2012 to 2015', ['They bought it for $20,000.', 'The city taxed it as $46,000.'], ['A couple with seven children. They couldn\'t pay the tax.']) + 90
    for l, v, col, sub in (('The price of the house', HOUSE['paid'], GREY, '2012'), ('What the city said it was worth', HOUSE['taxed_as_if_worth'], ACCT, '2012'), ('What the county sold it for', HOUSE['county_auction'], INK, 'at the tax auction, 2015')):
        c.t(L, y, l, 104, INK, 700); c.t(L + c.d.textlength(l, font=font('i', 104, 700)) + 40, y + 16, sub, 84, MUTE); y += 150; x = L + v / 46000 * (R - L); c.d.rectangle([L, y, x, y + 300], fill=col)
        big = v > 30000; c.t(x - 50 if big else x + 50, y + 150, f'${v:,}', 210, PAPER if big else INK, 700, 'rm' if big else 'lm'); y += 420
    c.foot(y + 20, ['The family was poor enough to qualify for paying no property tax at all.', 'The paper rests on an interview with the mother in December 2017.', 'Source: B. Atuahene, "Predatory Cities", California Law Review, 2020, p. 141.']); c.save('CARD_2.png')
card1(); card2()
