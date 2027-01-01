#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, WORK, SCHOOL, rate, published, one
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
    v = [rate(w) for w, _ in WORK]; c = Card(3750)
    y = c.head('United States, ages 18 to 64, 2025', [f'Full time all year: {one(v[0])}% poor.', f'No work: {one(v[3])}%.'], ['Share of people below the official poverty line, by how they worked']) + 70
    names = [('Full time, all year', '35 hours a week or more, at least 50 weeks'), ('Full time, part of the year', 'fewer than 50 weeks'), ('Part time', 'fewer than 35 hours a week'), ("Didn't work", 'for any reason: ill, caring for family, in school, retired, no job found')]
    for i, ((l, s), p) in enumerate(zip(names, v)):
        b = c.t(L, y, l, 104, INK, 700); c.t(b[2] + 40, y + 24, s, 72 if i < 3 else 66, MUTE)
        y += 145; x = L + p / 30 * (R - L); e = i in (0, 3); c.d.rectangle([L, y, x, y + 230], fill=ACCT if e else GREY)
        if i < 3: c.t(x + 45, y + 115, one(p) + '%', 250 if e else 190, ACCT if e else INK, 700, 'lm')
        else: c.t(x - 45, y + 115, one(p) + '%', 250, PAPER, 700, 'rm')
        y += 375
    c.foot(y + 5, ["The official measure counts a family's cash income before taxes. On the bureau's", f"broader measure, the two in the title are {one(published(60, True))}% and {one(published(62, True))}%. Survey estimates.", "A count, not a cause. Middle bars: our arithmetic from the bureau's public records.", 'Source: Census Bureau, Poverty in the United States: 2025, September 15, 2026.']); c.save('CARD.png')
def card2():
    f = [(n, rate('full_time_all_year', age='25-64', school=s), rate('none', age='25-64', school=s)) for s, n in SCHOOL]; c = Card(3750)
    y = c.head('United States, ages 25 to 64, 2025', [f'No diploma, full-time job: {one(f[0][1])}% poor.', f'College degree, no work: {one(f[3][2])}%.'], ['Share of people below the official poverty line, by schooling']) + 20
    for x, col, l in ((L, ACCT, 'Worked full time all year'), (1420, GREY, "Didn't work, for any reason")): c.d.rectangle([x, y + 12, x + 70, y + 82], fill=col); c.t(x + 100, y, l, 84, INK, 600)
    y += 175
    for i, (n, a, b) in enumerate(f):
        c.t(L, y, n, 100, INK, 700); y += 135
        for p, col, hit in ((a, ACCT, i == 0), (b, GREY, i == 3)):
            x = L + p / 54 * (R - L); c.d.rectangle([L, y, x, y + 125], fill=col); c.t(x + 35, y + 62, one(p) + '%', 160 if hit else 110, ACCT if col == ACCT else INK, 700, 'lm'); y += 137
        y += 75
    s = rate('full_time_all_year', 'supplemental', age='25-64', school='no_diploma'), rate('none', 'supplemental', age='25-64', school='college_graduate')
    c.foot(y, [f"On the bureau's broader measure, the two in the title are {one(s[0])}% and {one(s[1])}%.", "Survey estimates, our arithmetic from the bureau's public records. Not a cause.", 'Source: Census Bureau, March 2026 Annual Social and Economic Supplement.']); c.save('CARD_2.png')
card1(); card2()
