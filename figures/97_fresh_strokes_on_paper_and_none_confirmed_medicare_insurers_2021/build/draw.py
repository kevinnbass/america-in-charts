#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, PLAN, s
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
    old, gone = s('old_stroke_in_the_record'), s('record_not_located'); rest = s('sampled') - old - gone
    c = Card(4200); y = c.head('Medicare through a private insurer, payments of 2021', ['97 fresh strokes on paper.', 'Inspectors confirmed none.'], ['Each square is a patient whose insurer was paid for a fresh stroke', 'that a doctor had reported in 2020 and no hospital had']) + 50
    cols = [ACCT] * old + [PALE] * rest + [GREY] * gone; n, g = 17, 22; z = (R - L - g * (n - 1)) / n
    for i, col in enumerate(cols):
        x, v = L + (i % n) * (z + g), y + (i // n) * (z + g); c.d.rectangle([x, v, x + z, v + z], fill=col)
    y += int((z + g) * ((len(cols) + n - 1) // n)) + 40
    for col, k, l in ((ACCT, old, 'an old stroke in the record, not a fresh one'), (PALE, rest, 'no valid record of a fresh stroke'), (GREY, gone, "the insurer couldn't find the record")):
        c.d.rectangle([L, y + 12, L + 92, y + 104], fill=col); c.t(L + 290, y + 58, str(k), 112, INK, 700, 'rm'); c.t(L + 330, y + 58, l, 92, INK2, 400, 'lm'); y += 138
    c.foot(y + 30, ['Drawn by lot from 240,401 patients picked because the code looked doubtful. Not a rate', 'for all strokes. Source: Inspector General, HHS, A-02-23-01020, May 2026.']); c.save('CARD.png')
def card2():
    c = Card(4200); y = c.head('HumanaChoice, payments of 2020 and 2021', ['Of 20 strokes and 20 heart', 'attacks, the records backed one'], ["Cases that the patient's record didn't support, out of 20 checked", 'for each kind of diagnosis that often goes wrong']) + 50
    x0 = 1130; u = (R - 190 - x0) / 20; h, step = 118, 172
    for k, v in sorted(PLAN, key=lambda x: -x[1]):
        c.t(x0 - 45, y + h / 2, k, 88, INK, 600 if v >= 19 else 400, 'rm'); c.d.rectangle([x0, y, x0 + 20 * u, y + h], fill=SOFT); c.d.rectangle([x0, y, x0 + v * u, y + h], fill=ACCT if v >= 19 else ACC); c.t(x0 + 20 * u + 40, y + h / 2, str(v), 112, INK, 700, 'lm'); y += step
    c.foot(y + 20, ['Cases picked because the code looked doubtful, not a rate for the plan. Humana', 'disputes the method and the bill. Source: HHS Inspector General, September 2026.']); c.save('CARD_2.png')
card1(); card2()
