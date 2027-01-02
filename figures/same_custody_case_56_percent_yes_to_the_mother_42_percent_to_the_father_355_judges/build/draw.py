#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from the numbers that count.py takes out of sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, ALL, FAM, JUDGES, FATHER_MORE, DIVORCE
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
        s.t(L, 95, kick.upper(), 72, MUTE, 600); s.d.rectangle([L, 205, R, 208], fill=LINE); y = 245; z = 236
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in title) > R - L: z -= 2
        for l in title: s.t(L, y, l, z, INK, 650, k='n'); y += int(z * 1.05)
        y += 25
        for l in sub: s.t(L, y, l, 84, INK2); y += 108
        return y
    def dots(s, x, y, step, r, cols, flags, on, off):
        rows = len(flags) // cols; big = Image.new('RGB', (step * cols * 2, step * rows * 2), PAPER); d = ImageDraw.Draw(big)
        for i, f in enumerate(flags):
            cx, cy = (i % cols) * step * 2 + step, (i // cols) * step * 2 + step; d.ellipse([cx - 2 * r, cy - 2 * r, cx + 2 * r, cy + 2 * r], fill=on if f else off)
        s.i.paste(big.resize((step * cols, step * rows), Image.LANCZOS), (x, y)); return y + step * rows
    def foot(s, y, src):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 36
        for l in src: s.t(L, y, l, 70, MUTE); y += 88
        s.i = s.i.crop((0, 0, W, y + 36)); s.h = y + 36
    def save(s, n): assert s.h <= 1.25 * W, s.h; s.i.save(f'{ROOT}/{n}', optimize=True)
def card1():
    c = Card(4200); y = c.head('A test with a made-up case, published 2021', ['Same case, same facts:', 'judges favored the mother'], ['A parent wants to move 200 miles away with the children for work.', f'The other parent objects. {JUDGES} judges decided, each on one version.']) + 50
    for x, who, v, on, off, ink in ((L, 'The mother asked', ALL[0], ACC, SOFT, ACCT), (1635, 'The father asked', ALL[1], INK2, LINE, INK)):
        c.t(x, y, who, 112, INK, 700); b = c.t(x, y + 400, f'{v}%', 300, ink, 700, 'ls'); c.t(b[2] + 40, y + 400, 'said yes', 112, INK2, 600, 'ls')
        e = c.dots(x - 8, y + 450, 123, 48, 10, [i < v for i in range(100)], on, off)
    c.foot(e + 45, ['Each dot is 1% of the judges who read that version. United States and Canada.', f'Family court judges came close: {FAM[0]}% for the mother, {FAM[1]}% for the father.', 'Source: Rachlinski and Wistrich, San Diego Law Review, 2021,', 'with the numbers given in the law journal Jotwell, 2022.']); c.save('CARD.png')
def card2():
    c = Card(4200); y = c.head('A test with a made-up divorce, published 2018', [f'{FATHER_MORE} in 100 judges gave', 'the father more time'], ['Two equally qualified parents work full time and have two children.', f'Both want primary custody. {DIVORCE} trial judges of one State decided.']) + 50
    e = c.dots(L - 8, y, 137, 54, 20, [i < FATHER_MORE for i in range(100)], ACC, GREY) + 45
    for col, ink, txt in ((ACC, ACCT, f'{FATHER_MORE}% gave the father more time'), (GREY, INK2, f'{100 - FATHER_MORE}% gave the mother more, or split it evenly')):
        c.d.ellipse([L, e + 18, L + 90, e + 108], fill=col); c.t(L + 130, e + 62, txt, 108, ink, 700, 'lm'); e += 155
    c.foot(e + 25, ['On average the mother got about half a day a week more.', "The press releases don't say how many judges split the time evenly.", 'Source: Andrea L. Miller, Social Psychological and Personality Science, 2018.', 'Numbers from releases of its society and the University of Illinois.']); c.save('CARD_2.png')
card1(); card2()
