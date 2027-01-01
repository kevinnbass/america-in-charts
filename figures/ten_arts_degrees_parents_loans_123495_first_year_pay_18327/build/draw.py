#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, TOP, loan, pay, steps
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
    def save(s, n): assert s.h <= 1.25 * W, s.h; s.i.save(f'{ROOT}/{n}', optimize=True); print(n, s.i.size)
FIELD = {'Graphic Communications': 'graphic communications', 'Fine and Studio Arts': 'fine arts', 'Design and Applied Arts': 'design', 'Dance': 'dance', 'Drama/Theatre Arts and Stagecraft': 'drama', 'Music': 'music'}
def card1():
    c = Card(3900); y = c.head("Bachelor's graduates of 2020-21 and 2021-22", ['Ten arts degrees: parents borrowed', 'over 4 times the first-year pay'], []) + 10
    x = L
    for col, l in ((ACCT, "Parents' median federal loan"), (GREY, "Graduates' median first-year pay")):
        c.d.rectangle([x, y + 8, x + 70, y + 78], fill=col); b = c.t(x + 95, y, l, 84, INK, 600); x = b[2] + 110
    y += 165; full = (R - L - 350) / 142690
    for r in TOP:
        b = c.t(L, y, r['INSTNM'], 74, INK, 700); c.t(b[2] + 24, y, FIELD[r['CIPDESC']], 74, INK2)
        for j, (v, col, ink) in enumerate(((loan(r), ACCT, ACCT), (pay(r), GREY, INK))):
            t = y + 98 + j * 62; e = L + v * full; c.d.rectangle([L, t, e, t + 58], fill=col); c.t(e + 22, t + 29, f'${v:,}', 72, ink, 700, 'lm')
        y += 246
    c.foot(y + 8, ["Highest ratios of 5,536 bachelor's programs with both numbers published.", 'Two groups, not matched families: parents who borrowed, aided graduates who worked.', 'Loans as paid out, pay in 2024 dollars. Source: U.S. Education Department, Nov. 2026.']); c.save('CARD.png')
def card2():
    S = steps(); c = Card(3750); n = sum(v for _, v in S); hi = sum(v for _, v in S[2:])
    c.head("Bachelor's graduates of 2020-21 and 2021-22", ["Parents' loans topped first-year pay", f'in {hi:,} of {n:,} programs'], ["Programs by the parents' median federal loan, measured in", "years' worth of the graduates' median first-year pay"])
    base, tall = 2850, 1480; g = (R - L) / 6; b = 370; X = lambda i: L + g * (i + .5)
    for i, ((_, v), l) in enumerate(zip(S, (('less than', 'half'), ('half', 'to 1'), ('1 to 2', 'times'), ('2 to 3', 'times'), ('3 to 4', 'times'), ('over 4', 'times')))):
        h = v / 2467 * tall; on = i > 1; c.d.rectangle([X(i) - b / 2, base - h, X(i) + b / 2, base], fill=ACCT if on else GREY); c.t(X(i), base - h - 28, f'{v:,}', 130, ACCT if on else INK, 700, 'ms')
        for j, t in enumerate(l): c.t(X(i), base + 30 + 92 * j, t, 84, INK if on else INK2, 600 if on else 400, 'ma')
    x = L + 2 * g + 20; c.t(x + 480, 1700, f'{hi:,} programs', 150, ACCT, 700); c.t(x + 480, 1880, "the parents' loan was larger", 92, INK2, 600); c.t(x + 480, 1990, 'than the first-year pay', 92, INK2, 600)
    c.d.rectangle([L, base, R, base + 4], fill=GREY)
    c.foot(3110, ['Only programs with both medians published. Two groups, not matched families.', 'Loans as paid out, pay in 2024 dollars, graduates with federal aid who worked.', 'Source: U.S. Education Department, College Scorecard, November 2, 2026.']); c.save('CARD_2.png')
card1(); card2()
