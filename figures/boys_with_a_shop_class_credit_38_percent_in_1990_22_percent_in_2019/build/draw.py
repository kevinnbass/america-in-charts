#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, YEARS, TRADES, shop, credits
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, SOFT = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#dc9a80'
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
        for l in sub: s.t(L, y, l, 90, INK2); y += 115
        return y
    def foot(s, y, src):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 40
        for l in src: s.t(L, y, l, 70, MUTE); y += 90
        s.i = s.i.crop((0, 0, W, y + 40)); s.h = y + 40
    def save(s, n): assert s.h <= 1.25 * W, s.h; s.i.save(f'{ROOT}/{n}', optimize=True)
def card1():
    c = Card(3750); c.head('United States, class of 1990 to class of 2019', ['In 1990, 38% of boys took shop.', 'In 2019 it was 22%.'], ['Share of male graduates with at least one full credit in', 'construction, manufacturing or transportation classes'])
    x0, x1, y0, y1 = L, R, 3000, 1050; Y = lambda p: y0 - p * (y0 - y1) / 45; g = (x1 - x0) / len(YEARS)
    c.d.rectangle([x0, y0, x1, y0 + 4], fill=MUTE)
    for i, y in enumerate(YEARS):
        b = y in (YEARS[0], YEARS[-1]); p = shop(y); m = x0 + (i + .5) * g; c.d.rectangle([m - 205, Y(p), m + 205, y0], fill=ACCT if b else SOFT)
        c.t(m, Y(p) - 45, f'{p:.0f}%', 210 if b else 130, INK if b else INK2, 700 if b else 600, 'ms'); c.t(m, y0 + 35, str(y), 92, INK if b else MUTE, 700 if b else 400, 'ma')
    c.foot(3190, ['A full credit is a daily class for one school year. Girls: %.0f%% in 1990, %.0f%% in 2019.' % (shop(1990, 'Female'), shop(2019, 'Female')), 'Source: National Center for Education Statistics, High School Transcript Study; our sum.']); c.save('CARD.png')
def card2():
    a, b = YEARS[0], YEARS[-1]; c = Card(3750); c.head('Boys, class of 1990 and class of 2019', ['Boys take more classes.', 'Shop fell by nearly half.'], ['Average credits of male high school graduates'])
    rows = [('All classes', 'TCRED'), ('Math and science', ('MTHCRED', 'SCICRED')), ('All career and technical', 'CTECRED'), ('Construction, manufacturing, transportation', TRADES)]
    y = 1060; x0 = L; span = R - L - 620
    for n, k in rows:
        p = k == TRADES; v = [credits(t, k) for t in (a, b)]; c.t(L, y, n, 104, ACCT if p else INK, 700); y += 145; top = max(v)
        for t, q in zip((a, b), v):
            w = span * q / top; c.t(L, y + 58, str(t), 84, MUTE, 400, 'lm'); c.d.rectangle([L + 250, y, L + 250 + w, y + 116], fill=(ACCT if p else INK2) if t == b else (SOFT if p else '#c9c3b5')); c.t(L + 250 + w + 30, y + 58, f'{q:.1f}', 104, INK, 700, 'lm'); y += 140
        y += 75
    c.foot(y + 10, ['Each pair has its own scale. One credit is a class taken every day for one school year.', 'Source: National Center for Education Statistics, High School Transcript Study; our sums.']); c.save('CARD_2.png')
card1(); card2()
