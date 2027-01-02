#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, NOW, THEN, LOW, HIGH, pair, counts
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, GREY = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#cdc8bb'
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
    c = Card(3750); c.head('U.S. colleges open to both sexes, fall 2024', [f'{len(LOW)} campuses are short of men.', f'{len(HIGH)} are short of women.'], ['Each dot is one campus, placed by its share of men.', 'Short means fewer than one degree-seeking undergraduate in three.'])
    x0, step, y0 = 180, 22, 2960; low, high = set(LOW), set(HIGH); bins = {}
    for u, v in NOW.items():                       # 120 columns, so a third falls on a border between two
        b = min(int(v['men'] * 120 + 1e-6), 119); b = min(b, 39) if u in low else max(b, 80) if u in high else min(max(b, 40), 79); bins.setdefault(b, []).append(u)
    tall = max(map(len, bins.values())); up = min(22, 1650 / tall); X = lambda b: x0 + step * b; pos = {}
    for b, us in bins.items():
        for i, u in enumerate(sorted(us, key=lambda u: (NOW[u]['men'], int(u)))):
            x, y = X(b) + step / 2, y0 - 14 - i * up; pos[u] = (x, y); c.d.ellipse([x - 9.5, y - 9.5, x + 9.5, y + 9.5], fill=ACC if u in low else INK if u in high else GREY)
    assert sum(map(len, bins.values())) == len(NOW)
    c.d.rectangle([x0, y0, X(120), y0 + 4], fill=INK2)
    for b in (40, 80): c.d.rectangle([X(b) - 2, 1120, X(b) + 1, y0], fill=MUTE)
    for p, a in ((0, 'la'), (50, 'ma'), (100, 'ra')): c.t(X(p * 1.2), y0 + 30, f'{p}% men', 78, MUTE, 400, a)
    for b in (40, 80): c.t(X(b), y0 + 30, 'a third' if b == 40 else 'two thirds', 78, INK, 600, 'ma')
    c.t(X(0), 1390, str(len(LOW)), 330, ACCT, 700, 'ls'); c.t(X(0) + 8, 1500, 'short of men', 92, INK2, 600, 'ls')
    c.t(X(120), 1390, str(len(HIGH)), 330, INK, 700, 'rs'); c.t(X(120) - 8, 1500, 'short of women', 92, INK2, 600, 'rs')
    by = {v['name']: u for u, v in NOW.items()}
    for name, lab, ly in (("Howard University", 'Howard', 2030), ('Loyola University Chicago', 'Loyola Chicago', 1880), ('College of Charleston', 'College of Charleston', 1730)):
        x, y = pos[by[name]]; c.d.line([x, ly + 18, x, y], fill=INK, width=5); c.d.ellipse([x - 16, y - 16, x + 16, y + 16], fill=INK, outline=PAPER, width=3); c.t(x + 12, ly, lab, 72, INK, 600, 'rs')
    for name, lab, ly in (('United States Naval Academy', 'Naval Academy', 2250), ('New Jersey Institute of Technology', 'New Jersey Tech', 2390), ('United States Military Academy', 'West Point', 2530)):
        x, y = pos[by[name]]; c.d.line([x, ly + 18, x, y], fill=MUTE, width=5); c.d.ellipse([x - 16, y - 16, x + 16, y + 16], fill=ACC, outline=PAPER, width=3); c.t(x - 12, ly, lab, 72, INK, 600, 'ls')
    c.foot(3120, [f'{len(NOW):,} campuses that mostly award bachelor\'s degrees, 200 undergraduates or more.', 'Branches count one by one. Without for-profit colleges it is 220 and 47.', 'Counted from the Education Department\'s College Scorecard, file of November 2, 2026.']); c.save('CARD.png')
def card2():
    c = Card(3750); y = c.head('U.S. colleges open to both sexes', ['Short of men: 132 to 300.', 'Short of women: 102 to 54.'], ['Campuses where fewer than one undergraduate in three', 'was a man, and where fewer than one in three was a woman']) + 90
    for yr, d in ((1980, THEN), (2024, NOW)):
        c.t(L, y, str(yr), 130, INK, 700); y += 185
        for v, lab, col in zip(pair(d), ('short of men', 'short of women'), (ACC, INK2)):
            x = L + v / 300 * (R - L - 830); c.d.rectangle([L, y, x, y + 210], fill=col); b = c.t(x + 40, y + 105, str(v), 200, ACCT if col == ACC else INK, 700, 'lm'); c.t(b[2] + 35, y + 112, lab, 76, INK2, 600, 'lm'); y += 250
        y += 90
    n = counts()
    c.foot(y, ['200 undergraduates or more. 1980: four-year colleges. 2024: mostly bachelor\'s degrees.', f'Without for-profit colleges: {n[1][2]} and {n[1][3]}, then {n[1][5]} and {n[1][6]}.', f'Same {n[4][1]:,} campuses in both years: {n[4][2]} and {n[4][3]}, then {n[4][5]} and {n[4][6]}.', 'Counted from Education Department files: IPEDS 1980 and College Scorecard.']); c.save('CARD_2.png')
card1(); card2()
