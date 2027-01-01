#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, KIND, ALL, AGAIN
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, SOFT, GREY = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#e9b9a5', '#bdb7aa'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s, h): s.i = Image.new('RGB', (W, h), PAPER); s.d = ImageDraw.Draw(s.i); s.h = h
    def t(s, x, y, txt, size, col=INK, wt=400, a='la', k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col, anchor=a); b = s.d.textbbox((x, y), txt, font=f, anchor=a); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= s.h, ('runs out', txt, b); return b
    def head(s, kick, title, sub=()):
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
def card():
    c = Card(3750); y = c.head('Oregon, February through August 2026', ['Oregon ran short of public defenders.', f'Courts threw out {ALL:,} cases.'], ['Criminal cases dismissed because the accused had waited', 'too long for a lawyer, by kind of case'])
    y += 90; x0, x1, top = L, 2560, 50
    c.t(R, y + 1190, f'{ALL:,}', 420, ACCT, 700, 'rs'); c.t(R, y + 1356, 'cases in seven months', 92, INK2, 600, 'rs')
    for name, p in KIND:
        fel = 'felon' in name; small = not p.isdigit(); v = 0 if small else int(p)
        c.t(x0, y, name, 92, INK, 600); y += 128; w = 8 if small else v * (x1 - x0) / top
        c.d.rectangle([x0, y, x0 + w, y + 190], fill=ACC if fel and not small else GREY)
        c.t(x0 + w + 40, y + 95, 'less than 1%' if small else f'{v}%', 100 if small else 170, ACCT if fel and not small else INK, 700, 'lm'); y += 190 + 88
    c.foot(y + 20, ['Cases, not people: one person can have several. Shares are rounded.', 'Prosecutors can file again: 529 cases had been by August 31.', 'Counted by the Oregon Public Defense Commission, September 9, 2026, slide 4.']); c.save('CARD.png')
def card_2():
    c = Card(3750); y = c.head('Oregon, February through August 2026', [f'By August 31, {AGAIN} of {ALL:,} dismissed', 'cases had been filed again'], ['One square is one case dismissed for lack of a lawyer'])
    y += 50
    for x, n, words, col, mark in ((L, AGAIN, 'filed again', ACC, ACCT), (1500, ALL - AGAIN, 'not filed again', GREY, INK)):
        c.t(x, y, f'{n:,}', 200, mark, 700); c.t(x, y + 225, words, 92, INK2, 600)
    y += 400; cols, rows = 56, 41; assert cols * rows == ALL; s = (R - L) / cols; h = 44.5
    for i in range(ALL): a, b = L + (i % cols) * s, y + (i // cols) * h; c.d.rectangle([a, b, a + s - 9, b + h - 9], fill=ACC if i < AGAIN else GREY)
    y += int(rows * h)
    c.foot(y + 60, ['16% of the cases filed again were without a lawyer on August 31.', 'Cases, not people: one person can have several.', 'Counted by the Oregon Public Defense Commission, September 9, 2026, slide 4.']); c.save('CARD_2.png')
card(); card_2()
