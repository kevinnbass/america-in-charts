#!/usr/bin/env python3
"""Draws CARD_2.png (the FDA's own example, and four more words) and CARD.png (what was in the juice). Python 3 and Pillow."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, WORDS, juice, rule, said
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, LINE, RUST, YELLOW, GREY = '#faf9f5', '#141413', '#4a4843', '#cfc9bb', '#9a3e20', '#ffe27a', '#8d897f'
W, L, R = 3000, 120, 2880
def font(kind, size, wt=400):
    f = ImageFont.truetype(f'{ROOT}/build/fonts/' + ('newsreader' if kind == 'n' else 'inter') + '.woff2', size); f.set_variation_by_axes([wt, 48] if kind == 'n' else [24, wt]); return f
class Card:
    def __init__(s): s.i = Image.new('RGB', (W, 3750), PAPER); s.d = ImageDraw.Draw(s.i); s.y = 70
    def t(s, x, y, txt, size, col=INK, wt=400, k='i', a='la'):
        f = font(k, size, wt); b = s.d.textbbox((x, y), txt, font=f, anchor=a); assert b[0] >= 40 and b[2] <= W - 60 and b[3] <= 3750, ('runs out', txt, b)
        s.d.text((x, y), txt, font=f, fill=col, anchor=a); return b
    def title(s, lines, z=236):
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in lines) > R - L: z -= 2
        for l in lines: s.t(L, s.y, l, z, INK, 650, 'n'); s.y += int(z * 1.04)
        s.y += 40
    def frame(s, text, marked, size):
        """a passage word by word in a white frame, the marked phrases on yellow"""
        ws = text.split(' '); hot = set()
        for m in marked:
            q = m.split(' '); i = next(i for i in range(len(ws)) if ws[i:i + len(q)] == q); hot |= set(range(i, i + len(q)))
        f = font('n', size, 480); sp = s.d.textlength(' ', font=f); rows = [[]]; x = x0 = L + 70
        for i, w in enumerate(ws):
            n = s.d.textlength(w, font=f)
            if x + n > R - 60: rows.append([]); x = x0
            rows[-1].append((i, w, x, n)); x += n + sp
        h = int(size * 1.3); s.d.rectangle([L, s.y, R, s.y + h * len(rows) + 90], fill='#ffffff', outline=LINE, width=4); y = s.y + 40
        for r in rows:
            for j, (i, w, x, n) in enumerate(r):
                if i in hot: s.d.rectangle([x - 10, y + size * .06, x + n + (sp if j + 1 < len(r) and i + 1 in hot else 10), y + size * 1.16], fill=YELLOW)
            for i, w, x, n in r: s.d.text((x, y), w, font=f, fill=INK)
            y += h
        s.y += h * len(rows) + 90
    def foot(s, lines):
        s.y += 20
        for l in lines: s.t(L, s.y, l, 62, INK2); s.y += 80
    def save(s, n): i = s.i.crop((0, 0, W, s.y + 50)); assert i.height <= 1.25 * W, i.height; i.save(f'{ROOT}/{n}', optimize=True); print(n, i.size)
def card1():
    c = Card(); c.title(['Federal rules let "nondairy"', 'food contain a milk ingredient'])
    c.t(L, c.y, "The FDA's own example, from its rule on ingredient lists", 84, INK, 650); c.y += 130
    w = next(w for w in WORDS if w[0] == 'Nondairy'); assert w[5] in rule(w[4])
    c.frame('... ' + w[5], ['“nondairy” on a creamer that contains sodium caseinate,', '“a milk derivative”'], 132)
    c.y += 85; c.t(L, c.y, 'Four more words on the label', 84, INK, 650); c.y += 125
    for word, means, but in (('Fresh', 'can have been treated with radiation', 'Low dose only. The package must say so.'), ('Ice cream', "the added color needn't be named", 'Unless a safety rule for that dye demands it.'),
                             ('Wheat flour', 'is white flour', 'The other one is called whole wheat flour.'), ('Proprietary blend', 'one total weight is enough', 'Herbs are named, heaviest first, without amounts.')):
        c.d.rectangle([L, c.y, R, c.y + 4], fill=LINE); c.y += 34
        e = c.t(L, c.y, word, 120, INK, 650, 'n'); assert e[2] < L + 1040, word; c.t(L + 1070, c.y + 12, means, 94, RUST, 650); c.t(L + 1070, c.y + 138, but, 66, INK2); c.y += 262
    c.d.rectangle([L, c.y, R, c.y + 4], fill=LINE); c.y += 10
    c.foot(['Not every nondairy, fresh or blended food is like this: the rules allow it. The yellow is ours.', 'Source: FDA rules, 21 CFR, April 1, 2026: 101.4(d), 101.95, 135.110(g), 137.105, 101.36(c).']); c.save('CARD_2.png')
def card2():
    c = Card(); c.title(['"Pomegranate Blueberry" juice', 'was 99.4% apple and grape'])
    c.t(L, c.y, "What was in Coca-Cola's Minute Maid juice blend, percent", 84, INK, 650); c.y += 150
    x0 = L + 1010; full = R - 430 - x0
    for n, p in juice():
        named = n in ('pomegranate', 'blueberry'); col = RUST if named else INK
        c.t(x0 - 45, c.y + 95, n.capitalize(), 98, col, 650, a='rm'); x1 = x0 + max(3, full * p / 100)
        c.d.rectangle([x0, c.y + 20, x1, c.y + 170], fill=RUST if named else GREY); c.t(x1 + 30, c.y + 95, f'{p:g}%', 126, col, 700, 'n', 'lm'); c.y += 205
    c.y += 60; c.t(L, c.y, 'What the front of the label said, in the words of the Supreme Court', 84, INK, 650); c.y += 130
    a, b = said('court')[1:3]; c.frame('... ' + a + ' ' + b, ['“pomegranate blueberry” in all capital letters,', 'in much smaller type.'], 126); c.y += 40
    c.foot(['A rival sued. In 2014 the Supreme Court let the lawsuit go on.', 'In 2016 a jury sided with Coca-Cola. Bars start at zero. The yellow is ours.', 'Source: POM Wonderful LLC v. Coca-Cola Co., U.S. Supreme Court, June 12, 2014, part I-B.']); c.save('CARD.png')
card1(); card2()
