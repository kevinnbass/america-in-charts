#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ME, PARENT, ROOT, STUDENT, pairs, pell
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
    """two bars for one group of graduates: no years side by side, so no prices to take out"""
    a, b, pv, pn, sv, sn = pairs()[-1]; c = Card(3750)
    c.head(f'New York University (NYU), graduates of July {a} to June {b}', ['NYU drama parents who', f'borrowed took a median ${pv:,}'], ['Median federal loans at NYU for a bachelor\'s degree in drama', 'or theater, among those who borrowed.'])
    base, tall = 2700, 1260; g = (R - L) / 2; w = 800
    for i, (v, n, l, m, col, ink) in enumerate(((pv, pn, 'Parents', ME[PARENT + '_MDN10YRPAY'], ACCT, ACCT), (sv, sn, 'Students', ME[STUDENT + '_MDN10YRPAY'], GREY, INK))):
        mid = L + g * (i + .5); h = v / pv * tall; c.d.rectangle([mid - w / 2, base - h, mid + w / 2, base], fill=col); c.t(mid, base - h - 62, f'${v:,}', 250 if i == 0 else 190, ink, 700, 'ms')
        c.t(mid, base + 40, l, 110, INK, 700, 'ma'); c.t(mid, base + 180, f'${int(m):,} a month for ten years', 84, INK2, 400, 'ma')
    c.d.rectangle([L, base, R, base + 4], fill=GREY)
    c.foot(3050, [f'{pn} graduates with parent loans, {sn} with student loans. How far the', 'groups overlap isn\'t published. No private loans. Payment: the department\'s estimate.', 'Source: U.S. Department of Education, College Scorecard, October 2026 file.']); c.save('CARD.png')
def card2():
    q = pell(); c = Card(3750)
    c.head('NYU drama graduates, July 2022 to June 2024', ['Pell Grant families who borrowed', f'for NYU drama: median ${q["PELL"][0]:,}'], ['Median federal parent loans for each graduate whose parents', 'borrowed. Pell Grants are aimed at low-income students.'])
    base, tall, top = 2760, 1480, 180000; g = (R - L) / 2; b = 700
    for i, (k, l, col, ink) in enumerate((('PELL', 'With a Pell Grant', ACCT, ACCT), ('NOPELL', 'Without a Pell Grant', GREY, INK))):
        v, n = q[k]; mid = L + g * (i + .5); h = v / top * tall; c.d.rectangle([mid - b / 2, base - h, mid + b / 2, base], fill=col); c.t(mid, base - h - 62, f'${v:,}', 210, ink, 700, 'ms')
        c.t(mid, base + 40, l, 92, INK, 600, 'ma'); c.t(mid, base + 155, f'{n} graduates', 84, INK2, 400, 'ma')
    y = base - 65000 / top * tall
    for x in range(L, R, 60): c.d.rectangle([x, y - 5, min(x + 34, R), y + 5], fill=INK)
    for x, a, s in ((L + g, 'ms', '$65,000'),): c.d.rectangle([x - 225, y - 130, x + 225, y - 14], fill=PAPER); c.t(x, y - 34, s, 92, INK, 700, a)
    c.d.rectangle([L, base, R, base + 4], fill=GREY)
    c.foot(3080, ['Dashed line: most that all parents together can generally borrow for one', 'student under the rule of July 1, 2026. It didn\'t apply to these graduates.', 'Source: U.S. Department of Education, College Scorecard, 2026 files, and the', '2026-2027 Federal Student Aid Handbook.']); c.save('CARD_2.png')
card1(); card2()
