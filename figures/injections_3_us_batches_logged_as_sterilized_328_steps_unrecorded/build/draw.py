#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, STEPS, TOTAL, BATCHES, words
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
    c = Card(); y = c.head('FDA inspection form, injection factory in India, February 2, 2024', ['The records said sterilized.', "The workers said they", "hadn't done it."])
    q = 'Production personnel confirmed they had not performed the bowl disassembly, washing, or sterilization between these batches.'; assert words(q) == q
    c.t(L, y, 'On the bowls that hold the stoppers and caps for the vials:', 92, INK2, 600); y += 165
    y = c.quote(y, '"' + q + '"', 'had not performed the bowl disassembly, washing, or sterilization', 172) + 95
    assert 'for three batches of sterile injectable' in words('operators documented') and '(all U.S. batches)' in words('Check List')
    b = c.t(L, y, '3 batches', 330, ACCT, 700); x = b[2] + 90
    for k, l in enumerate(('of injections, made for', 'the U.S. market, were', 'filled with those bowls.')): c.t(x, y + 25 + k * 108, l, 90, INK, 600)
    c.foot(y + 440, ["The drugs' names are blacked out. The papers don't say that a vial was contaminated,", 'or where these batches went. The company promised supervision and video checks.', 'Sources: FDA, Form 483, pp. 11-12; Warning Letter 320-24-55 to Eugia, section 2.'], 'CARD.png')
def card2():
    c = Card(); y = c.head('Injection factory in India, FDA inspection, early 2024', [f'Workers stepped in {TOTAL} times.', 'The records left it out.'])
    for l in ('Fixes on the filling line, such as clearing jammed vials,', 'that were missing from the records of batches for the U.S.'): c.t(L, y, l, 88, INK2); y += 112
    y += 90; x0 = 620; top = max(int(r['not_recorded']) for r in STEPS)
    for k, r in enumerate(sorted(STEPS, key=lambda r: -int(r['not_recorded']))):
        v = int(r['not_recorded']); x = x0 + v / top * (R - x0); n = int(r['batches_at_least'])
        c.t(L, y + 105, '2 or more' if r['entry'] == 'd' else f'{n} batch' + ('es' if n > 1 else ''), 92, INK, 600, 'lm'); c.d.rectangle([x0, y, x, y + 210], fill=ACCT if k < 2 else ACC)
        inside = v > 60; c.t(x - 45 if inside else x + 40, y + 105, str(v), 170, PAPER if inside else INK, 700, 'rm' if inside else 'lm'); y += 265
    c.foot(y + 45, [f'All {len(STEPS)} entries of the FDA\'s list, at least {BATCHES} batches, added up. Drug names are blacked out.', "A fix that nobody recorded isn't proof of a dirty vial.", 'Source: FDA inspection form for Eugia Pharma Specialities, Feb. 2, 2024, pp. 12-13.'], 'CARD_2.png')
card1(); card2()
