#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, standards, words
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, PALE, GREY, MARK = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#e9b9a5', '#bdb7aa', '#ffe382'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s, h=3750): s.i = Image.new('RGB', (W, h), PAPER); s.d = ImageDraw.Draw(s.i); s.h = h
    def t(s, x, y, txt, size, col=INK, wt=400, a='la', k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col, anchor=a); b = s.d.textbbox((x, y), txt, font=f, anchor=a); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= s.h, ('runs out', txt, b); return b
    def head(s, kick, title, sub):
        s.t(L, 95, kick.upper(), 72, MUTE, 600); s.d.rectangle([L, 205, R, 208], fill=LINE); y = 255; z = 236
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in title) > R - L: z -= 2
        for l in title: s.t(L, y, l, z, INK, 650, k='n'); y += int(z * 1.05)
        y += 30
        for l in sub: s.t(L, y, l, 84, INK2); y += 108
        return y
    def marked(s, y, text, mark, size, x0, x1=R):
        a = text.index(mark); b = a + len(mark); f = font('n', size, 500); g = font('n', size, 700); sp = s.d.textlength(' ', font=f); lines = [[]]; x = x0; p = 0
        for w in text.split(' '):
            hot = a <= p < b; p += len(w) + 1; n = s.d.textlength(w, font=g if hot else f)
            if x + n > x1: lines.append([]); x = x0
            lines[-1].append((x, w, n, hot)); x += n + sp
        for l in lines:
            for j, (x, w, n, hot) in enumerate(l):
                if hot: s.d.rectangle([x - 8, y - size * .02, x + n + (sp + 1 if j + 1 < len(l) and l[j + 1][3] else 8), y + size * 1.08], fill=MARK)
            for x, w, n, hot in l: s.d.text((x, y), w, font=g if hot else f, fill=INK)
            y += int(size * 1.28)
        return y
    def foot(s, y, src):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 40
        for l in src: s.t(L, y, l, 70, MUTE); y += 90
        s.i = s.i.crop((0, 0, W, y + 40)); s.h = y + 40
    def save(s, n): assert s.h <= 1.25 * W, s.h; s.i.save(f'{ROOT}/{n}', optimize=True); print(n, s.i.size)
def card1():
    c = Card(); y = c.head('U.S. Department of Agriculture, raw poultry', ["Ground chicken can pass", "USDA's Salmonella test with", '25% of samples positive'], ['The most samples with Salmonella that a plant may have', 'in 52 weeks and still meet the standard'])
    y += 60; x0 = 1130; full = 2330 - x0
    for i, (p, a, b, pct, _, _) in enumerate(standards()):
        top = i == 0; h = 270 if top else 190; n = full * float(pct) / 25
        name = p.split(' and other')[0] + (' ' + p.split()[-1] if ' and other' in p else '')
        c.d.rectangle([x0, y, x0 + n, y + h], fill=ACCT if top else PALE)
        c.t(x0 - 45, y + h / 2 - (32 if top else 0), name, 104 if top else 92, INK, 700 if top else 500, 'rm')
        if top: c.t(x0 - 45, y + h / 2 + 62, 'and other finely cut', 70, MUTE, 400, 'rm')
        c.t(x0 + n + 40, y + h / 2, (pct[:-2] if pct.endswith('.0') else pct) + '%', 200 if top else 120, ACCT if top else INK2, 700, 'lm')
        c.t(x0 + 45, y + h / 2, f'{a} of {b}', 110 if top else 80, PAPER if top else INK, 600, 'lm') 
        y += h + 55
    c.d.rectangle([x0 - 4, y - 55 * 5 - 190 * 4 - 270 - 20, x0, y - 35], fill=GREY)
    c.foot(y + 30, ['Limits for a plant, not what was found in stores. Any amount counts as positive.', 'Cooking to 165 degrees kills Salmonella. In force since 2016 for ground products.', 'Source: USDA, Federal Register, August 7, 2024, page 64683, Table 2.']); c.save('CARD.png')
def card2():
    c = Card(); y = c.head('U.S. Department of Agriculture, August 7, 2024', ['A failed Salmonella standard alone', "can't cost chicken the USDA seal"], ['In USDA\'s words (the "mark of inspection" is the seal):'])
    y += 60; top = y; y = c.marked(y, '"' + words('seal') + '"', 'cannot withhold the mark of inspection', 138, L + 75); c.d.rectangle([L, top + 8, L + 16, y - 15], fill=ACC); y += 75
    p, a, b, pct, _, _ = standards()[0]; n = c.t(L, y, f'{float(pct):.0f}%', 330, ACCT, 700)
    c.t(n[2] + 75, y + 75, 'of samples may be positive', 100, INK, 600); c.t(n[2] + 75, y + 200, f'before ground chicken fails ({a} of {b})', 100, INK, 600); y += 470
    c.foot(y, ["USDA can review a plant that fails. After 90 days it may act, even suspend inspection,", "if the plant is still out of control and took no corrective actions. An adulterant", 'makes food illegal to sell. Source: USDA, Federal Register, pages 64683 and 64692.']); c.save('CARD_2.png')
card1(); card2()
