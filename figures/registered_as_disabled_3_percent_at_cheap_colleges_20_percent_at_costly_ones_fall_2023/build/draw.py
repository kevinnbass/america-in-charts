#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, STEPS, OREGON, staircase, f
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, SOFT, PALE, GREY = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#f1dcd2', '#e9b9a5', '#bdb7aa'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    o = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); o.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return o
class Card:
    def __init__(s, h): s.i = Image.new('RGB', (W, h), PAPER); s.d = ImageDraw.Draw(s.i); s.h = h
    def t(s, x, y, txt, size, col=INK, wt=400, a='la', k='i'):
        o = font(k, size, wt); s.d.text((x, y), txt, font=o, fill=col, anchor=a); b = s.d.textbbox((x, y), txt, font=o, anchor=a); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= s.h, ('runs out', txt, b); return b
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
    c = Card(3750); y = c.head('United States, 1,797 four-year colleges, fall 2023', ['The costlier the college, the more', 'of its students registered as disabled'], ['Percent of undergraduates registered with the disability office,', 'at the middle college of each price group (tuition and fees a year)'])
    y += 85; x0, x1, step, b = 1010, 2350, 213, 158; g = staircase()
    for i, (s, r) in enumerate(zip(STEPS, g)):
        v = float(f(r[1])); last = i in (0, 7); top = y + i * step; mid = top + b / 2
        c.t(x0 - 45, mid, s[2], 84, INK if last else INK2, 700 if last else 400, 'rm')
        c.d.rectangle([x0, top, x0 + v / 20.3 * (x1 - x0), top + b], fill=ACCT if i == 7 else ACC)
        c.t(x0 + v / 20.3 * (x1 - x0) + 35, mid, f(r[1]) + '%', 150 if last else 104, ACCT if i == 7 else INK, 700, 'lm')
    c.d.rectangle([x0 - 4, y - 20, x0, y + 7 * step + b + 20], fill=GREY)
    c.foot(y + 7 * step + b + 75, ['Colleges give no number at 3 percent or less: counted as 3. Public and private', 'nonprofit colleges, 500 undergraduates or more. In-state price, 2023-24.', 'Source: Education Department (IPEDS), own count from its files.']); c.save('CARD.png')
def card2():
    c = Card(3750); y = c.head('Oregon public schools, 2009 to 2019', ['Oregon: 24.8% of the poorest in', 'special education, 6.8% of the richest'], ['The 504 plan leans the other way. Percent of children', 'who have each, by family income'])
    base, tall, b = y + 1760, 1260, 400
    for j, (name, a, z, la, lz) in enumerate((('Special education', 'sped_poorest_percentile', 'sped_richest_percentile', ('Poorest', '1 percent'), ('Richest', '1 percent')), ('504 plan', 'plan504_percentile_5', 'plan504_percentile_95', ('Near the', 'bottom'), ('Near the', 'top')))):
        mid = L + (R - L) * (.25 + .5 * j); c.t(mid, y + 60, name, 110, INK, 700, 'ma'); c.t(mid, y + 195, ('special lessons, for most extra time, too', 'help like extra time, no special lessons')[j], 72, INK2, 400, 'ma')
        for k, x, col, ink, lab in ((a, mid - b - 15, ACCT, ACCT, la), (z, mid + 15, PALE, INK, lz)):
            h = float(OREGON[k]) / 26 * tall; c.d.rectangle([x, base - h, x + b, base], fill=col); c.t(x + b / 2, base - h - 30, OREGON[k] + '%', 170, ink, 700, 'ms')
            for n, t in enumerate(lab): c.t(x + b / 2, base + 30 + 98 * n, t, 84, INK2, 600, 'ma')
    c.d.rectangle([L, base, R, base + 4], fill=GREY)
    c.foot(base + 275, ['One State. 504 plan: 5th and 95th of 100 income steps. Rates adjusted for race,', "sex, grade and year. The study can't say how much is need and how much is bias.", 'Source: Ainsworth and others, working paper CES 25-74, December 2025.']); c.save('CARD_2.png')
card1(); card2()
