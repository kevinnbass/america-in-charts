#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, NAMES, TEN, groups, share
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
    g = groups(); c = Card(3750); k = 25
    y = c.head('U.S. public schools, 2000-01 to 2022-23', ['Schools spent $104,000 more', 'per 25 students.', 'Classroom pay got $6,900.'], ['Where the extra yearly spending went, per 25 students,', 'after inflation, in dollars of 2024-25']) + 50
    lab = [('Classroom pay', 'teachers and aides'), ('Their benefits', 'pensions, health plans'), ('Rest of instruction', 'outside services, supplies'), ('Student, staff support', 'counselors, nurses, training'), ('Offices', "principals', district, business"), ('Buildings', 'cleaning, repair, energy'), ('Buses, meals, other', 'rides, food')]
    x0, top = 1230, max(d for *_, d in g); full = 1180; step = 218
    for (a, b), (_, _, d) in zip(lab, g):
        hot = a == 'Classroom pay'; w = d / top * full
        c.t(L, y + 8, a, 92, ACCT if hot else INK, 700); c.t(L, y + 112, b, 66, INK2 if hot else MUTE)
        c.d.rectangle([x0, y + 10, x0 + w, y + 165], fill=ACCT if hot else GREY); c.t(x0 + w + 32, y + 88, f'${k * d:,}', 150 if hot else 100, ACCT if hot else INK2, 700, 'lm'); y += step
    c.d.rectangle([x0 - 4, y - step * 7 - 10, x0, y - 30], fill=INK)
    c.foot(y + 10, ['Running costs only, no construction or debt. Classroom pay is all salaries for instruction.', 'Bars are rounded and miss the total by $25. Source: National Center for Education', 'Statistics, Digest 2025, table 236.60.']); c.save('CARD.png')
def card2():
    c = Card(3750); y = c.head('The ten biggest U.S. school districts', ['Classroom pay lost ground in', "all ten of America's biggest", 'school districts'], ['Pay of teachers and classroom aides, cents of each dollar of', 'running costs, fiscal 2001 and fiscal 2024']) + 20
    c.d.rectangle([L, y + 14, L + 60, y + 66], fill=PALE); c.t(L + 85, y, '2001', 74, INK2, 600); c.d.rectangle([L + 330, y + 14, L + 390, y + 66], fill=ACCT); c.t(L + 415, y, '2024', 74, ACCT, 700); y += 130
    x0, full, step = 1230, 1400, 184; short = {'3200060': 'Las Vegas (Clark)', '1200180': 'Broward, Florida', '1200870': 'Tampa (Hillsborough)', '1201440': 'Orlando (Orange)'}
    for r in TEN:
        a, b = share(r, 2001), share(r, 2024); c.t(L, y + 72, short.get(r['leaid'], NAMES[r['leaid']]), 84, INK, 600, 'lm')
        for j, (p, col, ink) in enumerate(((a, PALE, INK2), (b, ACCT, ACCT))):
            q = y + 72 * j; c.d.rectangle([x0, q + 3, x0 + p / 50 * full, q + 69], fill=col); c.t(x0 + p / 50 * full + 22, q + 37, f'{p:.0f}', 74, ink, 700, 'lm')
        y += step
    c.d.rectangle([x0 - 4, y - step * 10 - 8, x0, y - 28], fill=INK)
    c.foot(y + 5, ["Some of these districts pay charter schools, whose teachers aren't in this pay.", 'With outside services and supplies for instruction left out, it fell in all ten, too.', 'Source: NCES, School District Finance Survey, 2001 and 2024 (first version).']); c.save('CARD_2.png')
card1(); card2()
