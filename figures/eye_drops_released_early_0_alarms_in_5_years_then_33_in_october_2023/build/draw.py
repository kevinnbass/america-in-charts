#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, OLD, NEW, level, words
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, MARK = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#ffe066'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s): s.i = Image.new('RGB', (W, 3750), PAPER); s.d = ImageDraw.Draw(s.i)
    def t(s, x, y, txt, size, col=INK, wt=400, a='la', k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col, anchor=a); b = s.d.textbbox((x, y), txt, font=f, anchor=a); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= 3750, ('runs out', txt, b); return b
    def head(s, kick, title):
        s.t(L, 95, kick.upper(), 72, MUTE, 600); s.d.rectangle([L, 205, R, 208], fill=LINE); y = 255; z = 236
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in title) > R - L: z -= 2
        for l in title: s.t(L, y, l, z, INK, 650, k='n'); y += int(z * 1.05)
        return y + 70
    def quote(s, y, text, mark, size):
        top = y; x0 = L + 75; a = text.index(mark); b = a + len(mark); f = font('n', size, 500); g = font('n', size, 700); sp = s.d.textlength(' ', font=f); lines = [[]]; x = x0; p = 0
        for w in text.split(' '):
            hot = a <= p < b; p += len(w) + 1; n = s.d.textlength(w, font=g if hot else f)
            if x + n > R: lines.append([]); x = x0
            lines[-1].append((x, w, n, hot)); x += n + sp
        for l in lines:
            for j, (x, w, n, hot) in enumerate(l):
                if hot: s.d.rectangle([x - 10, y - size * .02, x + n + (sp + 1 if j + 1 < len(l) and l[j + 1][3] else 10), y + size * 1.1], fill=MARK)
            for x, w, n, hot in l: s.d.text((x, y), w, font=g if hot else f, fill=INK)
            y += int(size * 1.27)
        s.d.rectangle([L, top + 8, L + 16, y - 15], fill=ACC); return y
    def foot(s, y, src, name):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 40
        for l in src: s.t(L, y, l, 70, MUTE); y += 90
        h = y + 40; assert h <= 1.25 * W, h; s.i.crop((0, 0, W, h)).save(f'{ROOT}/{name}', optimize=True); print(name, W, h)
def card1():
    c = Card(); y = c.head('FDA warning letter to a factory in India, March 28, 2024', ['Eye drops were released', 'before the studies were done.', 'A customer asked.'])
    q = words('Your QU released'); i = q.index('Your QU stated'); assert 'batches of Equate Hydration' in q
    c.t(L, y, 'On Equate eye drops, sold at Walmart, the FDA wrote:', 96, INK2, 600); y += 165
    y = c.quote(y, '"' + q[i:] + '"', 'due to a customer request they released the product for distribution before the studies were completed', 172) + 25
    c.t(L + 75, y, '"QU" is the quality unit, the factory\'s own office that clears each batch.', 76, INK2); y += 190
    assert 'only three months of accelerated stability data' in words('was released with')
    b = c.t(L, y, '3 months', 330, ACCT, 700); x = b[2] + 90
    for k, l in enumerate(('of sped-up shelf tests stood', 'behind the expiration date', 'of the same drops.')): c.t(x, y + 25 + k * 108, l, 90, INK, 600)
    c.foot(y + 440, ["The letter doesn't name the customer or say how many bottles went out early.", 'The drops were recalled in November 2023 over conditions in the plant.', 'Source: FDA, Warning Letter 320-24-29 to Kilitch Healthcare India Limited, section 4.'], 'CARD.png')
def card2():
    o, n = level('action', OLD), level('action', NEW); c = Card()
    y = c.head('Germ checks in an eye drop factory in India', [f'Five years of its own papers: {o}.', f'With FDA inspectors there: {n}.'])
    for l in ('Samples of air, surfaces and workers with enough germs', 'to reach the "action level"'): c.t(L, y, l, 84, INK2); y += 108
    y += 110
    for lab, v, hot in (('Reported by its lab in the last five years', o, 0), ('Samples read in three days, October 16 to 18, 2023', n, 1)):
        c.t(L, y, lab, 104, INK, 700); y += 160; x = L + v / 35 * (R - L)
        c.d.rectangle([L, y, max(x, L + 6), y + 330], fill=ACCT if hot else INK2)
        c.t(x - 60 if hot else x + 60, y + 165, str(v), 290, PAPER if hot else INK, 700, 'rm' if hot else 'lm'); y += 480
    c.foot(y + 10, ['The 33: 15 in the cleanest filling zone, 5 in the zone around it, 13 on workers.', f'At the lower "alert level": {level("alert", OLD)} in the five years, {level("alert", NEW)} in the three days.', "These are checks of the rooms and the workers, not of the drops in the bottles.", 'Source: FDA inspection form for Kilitch Healthcare India, October 20, 2023, pp. 7-8.'], 'CARD_2.png')
card1(); card2()
