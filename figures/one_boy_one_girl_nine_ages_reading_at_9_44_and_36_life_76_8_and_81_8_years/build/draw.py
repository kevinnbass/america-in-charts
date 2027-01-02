#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, AGES, show, dead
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
        s.t(L, 85, kick.upper(), 68, MUTE, 600); s.d.rectangle([L, 185, R, 188], fill=LINE); y = 220; z = 236
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in title) > R - L: z -= 2
        for l in title: s.t(L, y, l, z, INK, 650, k='n'); y += int(z * 1.05)
        y += 25
        for l in sub: s.t(L, y, l, 84, INK2); y += 105
        return y
    def foot(s, y, src):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 32
        for l in src: s.t(L, y, l, 62, MUTE); y += 80
        s.i = s.i.crop((0, 0, W, y + 30)); s.h = y + 30
    def save(s, n): assert s.h <= 1.25 * W, s.h; s.i.save(f'{ROOT}/{n}', optimize=True)
LABEL = [('First year', 'die, of 1,000 born'), ('4th grade', 'below the lowest reading level, of 100'), ('After high school', 'in college by October, of 100 graduates'), ('20 to 29', 'die, of 1,000 alive at 20'), ('25 to 34', 'live with their parents, of 100'),
         ('As a parent', 'judges who say yes, same case, of 100'), ('At work', 'killed on the job in a year'), ('45 to 64', 'die, of 100 alive at 45'), ('The end', 'years of life to expect')]
def card1():
    c = Card(3900); y = c.head('One boy, one girl, born the same day in America', ['"It\'s a boy" should come', 'with a warning label'], []) - 5
    xb, xg, xl = 2330, R - 20, L + 30; c.t(xb, y, 'Boy', 96, ACCT, 700, 'ra'); c.t(xg, y, 'Girl', 96, INK2, 700, 'ra'); y += 130; step = 281; top = y
    for i in range(9):
        if i % 2 == 0: c.d.rectangle([L + 90, y, R, y + step], fill='#f3efe6')
        y += step
    c.d.rectangle([xl - 6, top + step / 2, xl + 6, top + 8.5 * step], fill=ACC)
    for i, ((a, w), (*_, v, d)) in enumerate(zip(LABEL, AGES)):
        m = top + (i + .5) * step; c.d.ellipse([xl - 30, m - 30, xl + 30, m + 30], fill=ACCT); c.t(L + 130, m - 20, a, 112, INK, 700, 'ls'); c.t(L + 130, m + 78, w, 77, INK2, 400, 'ls')
        b, g = show(v[0], d), show(v[1], d); c.t(xb, m + 55, b, 176 if len(b) < 5 else 160, ACCT, 700, 'rs'); c.t(xg, m + 55, g, 176, INK2, 500, 'rs')
    c.foot(top + 9 * step + 30, ['2024, but: parents 2026, life 2025, judges 2021 (a test with a made-up case).', 'Sources: CDC life tables, Education Department, Census Bureau, San Diego Law Review,', 'AFL-CIO from the federal count of deaths at work, FOX 5 on the CDC\'s count for 2025.']); c.save('CARD.png')
def card2():
    m, w = dead(20, 30, 1000); c = Card(3900)
    y = c.head('America, death rates of 2024', ['Dead before 30: 13 of 1,000', 'men, 5 of 1,000 women'], ['Each dot is one of 1,000 people who are alive at 20.']) + 50
    for x0, n, l, col in ((L, round(m), 'men', ACCT), (1560, round(w), 'women', INK)):
        c.t(x0, y + 210, str(n), 290, col, 700, 'ls'); b = c.d.textlength(str(n), font=font('i', 290, 700)); c.t(x0 + b + 45, y + 210, f'of 1,000 {l}', 100, INK2, 600, 'ls')
        for k in range(1000):
            r_, q = divmod(k, 25); x, z = x0 + 24 + q * 52, y + 300 + r_ * 52; f = k < n; s = 23 if f else 15; c.d.ellipse([x - s, z - s, x + s, z + s], fill=col if f else '#dcd6c9')
    c.foot(y + 300 + 40 * 52 + 20, ['How many would die before 30 if the death rates of 2024 stayed as they were.', f'All causes together. Exact: {m:.1f} men and {w:.1f} women.', 'Source: National Center for Health Statistics, life tables for 2024, tables 2 and 3.']); c.save('CARD_2.png')
card1(); card2()
