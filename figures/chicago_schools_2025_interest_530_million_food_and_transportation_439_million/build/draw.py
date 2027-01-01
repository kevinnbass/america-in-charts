#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, BIG, parts, ratio
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACCT, GREY, GREY2 = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#9a3e20', '#bdb7aa', '#d3cdc0'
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
    i, f, t = (v / 1000 for v in parts(2025)); c = Card(3750); X = lambda v: v / i * (R - L)
    y = c.head('Chicago Public Schools, fiscal year 2025', ["Chicago's schools spent", 'more on interest than on', 'food and busing combined'], ['Spending in the school year that ended in June 2025']) + 90
    def bar(x0, x1, y, col, txt, tc): c.d.rectangle([x0, y, x1, y + 380], fill=col); c.t(x0 + 50, y + 190, txt, 190, tc, 700, 'lm')
    c.t(L, y, 'Interest on its debt', 104, ACCT, 700); y += 155; bar(L, R, y, ACCT, f'${i:.0f} million', PAPER); y += 380 + 130
    m = L + X(f); c.t(L, y, 'Food', 104, INK, 700); c.t(m + 10, y, 'Transportation', 104, INK, 700); y += 155
    c.d.rectangle([L, y, m - 6, y + 380], fill=GREY); c.d.rectangle([m + 6, y, L + X(f + t), y + 380], fill=GREY2)
    c.t(L + 50, y + 190, f'${f:.0f} million', 150, INK, 700, 'lm'); c.t(m + 50, y + 190, f'${t:.0f} million', 130, INK, 700, 'lm'); y += 380
    c.t(L, y + 45, f'Together: ${f + t:.0f} million', 104, INK2, 600); y += 250
    c.foot(y, ['All funds. Paying back the bonds themselves is not in the interest.', "Grants paid for nearly all of the food. Staff pay isn't in the transportation line.", "Source: the district's annual financial report for 2025, pages 111, 129 and 183."]); c.save('CARD.png')
NAMES = {'3620580': 'New York City', '0622710': 'Los Angeles', '1200390': 'Miami-Dade', '1709930': 'Chicago', '3200060': 'Clark County (Las Vegas)', '1200180': 'Broward (Florida)', '1200870': 'Hillsborough (Tampa)', '1201440': 'Orange (Orlando)', '1201500': 'Palm Beach', '4823640': 'Houston'}
def card2():
    g = sorted(BIG[:10], key=ratio, reverse=True); c = Card(3750); x0, x1 = 1330, 2560; X = lambda v: x0 + v / 1.3 * (x1 - x0)
    y = c.head('The ten biggest U.S. school districts, fiscal 2024', ['Of the ten biggest districts,', "only Chicago's interest", 'topped food and busing'], ['Interest paid for each dollar spent', 'on food and student transportation']) + 150
    top = y
    for q in g:
        e = q['LEAID'] == '1709930'; v = ratio(q); c.t(x0 - 40, y + 65, NAMES[q['LEAID']], 88, ACCT if e else INK, 700 if e else 400, 'rm')
        c.d.rectangle([x0, y, X(v), y + 130], fill=ACCT if e else GREY); c.t(max(X(v), X(1) if v > .74 else 0) + 30, y + 65, f'${v:.2f}', 110 if e else 88, ACCT if e else INK, 700, 'lm'); y += 172
    c.d.rectangle([X(1) - 3, top - 30, X(1) + 3, y - 10], fill=INK2); c.t(X(1), top - 45, 'as much as food and busing', 70, INK2, 600, 'ms')
    c.foot(y + 50, ["New York's interest and transportation are the survey's estimates.", 'Provisional figures, as reported to the federal survey.', 'Source: National Center for Education Statistics, school district finance survey.']); c.save('CARD_2.png')
card1(); card2()
