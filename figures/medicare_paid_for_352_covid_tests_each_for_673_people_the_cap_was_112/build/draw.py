#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, A, CAP, LEAST, REGIONS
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
    c = Card(3750); y = c.head('Medicare, April 2022 to May 2023', ['Medicare paid over triple its', 'COVID test cap for 673 people'], ['Free home tests for one person. Each square is one test.'])
    n, step = 16, 80; size = step - 12; rows = -(-LEAST // n); base = y + 480 + rows * step
    def block(x, count, big, l1, l2, main):
        for i in range(count):
            r, k = divmod(i, n); x0, y1 = x + k * step, base - r * step; c.d.rectangle([x0, y1 - size, x0 + size, y1], fill=main if i >= CAP else GREY)
        top = base - -(-count // n) * step; col = ACCT if count > CAP else INK
        c.t(x - 8, top - 185, big, 250, col, 700, 'ls'); c.t(x, top - 65, l2, 92, INK2, 600, 'ls')
    block(L, CAP, str(CAP), '', 'the most the cap allowed', ACC); block(R - n * step + 12, LEAST, f'{LEAST}+', '', 'paid for each of 673 people', ACC)
    c.foot(base + 70, ['Counted from paid claims by the health department\'s inspector general, who did', f'not review providers\' records. {A["people_over_112"]:,} people were over {CAP}, most by 40 or fewer.', 'Source: HHS Office of Inspector General, A-06-23-06000, February 2025, pp. 3, 9.']); c.save('CARD.png')
def card2():
    c = Card(3750); y = c.head('Medicare, April 2022 to May 2023', ['97% of overruns had billers', 'in different Medicare regions'], ['Times a person\'s month went over eight paid tests,', 'by the number of regions that paid (12 regions in all)']) + 50
    top = max(r['person_months'] for r in REGIONS); x0, x1, step = 620, 2280, 150
    for i, r in enumerate(REGIONS):
        k, v = r['regions_that_paid'], r['person_months']; e = k > 1; m = y + i * step + step / 2
        c.t(x0 - 40, m, f'{k} region' + 's' * (k > 1), 84, INK2, 600, 'rm'); w = v / top * (x1 - x0)
        if v: c.d.rectangle([x0, m - 52, x0 + max(w, 4), m + 52], fill=ACC if e else GREY)
        c.t(x0 + w + 35, m, f'{v:,}', 104 if k in (1, 2, 11) else 84, ACCT if k in (2, 11) else INK, 700, 'lm')
    c.foot(y + 12 * step + 50, ['One person can count in several months. Most months, 88%, stayed within the cap.', 'A biller may not have known that another one had been paid.', 'Source: HHS Office of Inspector General, A-06-23-06000, February 2025, table 1.']); c.save('CARD_2.png')
card1(); card2()
