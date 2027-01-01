#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, WORDS, advice
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, PALE, MARK = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#e9b9a5', '#fbe38a'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s): s.i = Image.new('RGB', (W, 3750), PAPER); s.d = ImageDraw.Draw(s.i)
    def t(s, x, y, txt, size, col=INK, wt=400, a='la', k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col, anchor=a); b = s.d.textbbox((x, y), txt, font=f, anchor=a); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= 3750, ('runs out', txt, b); return b
    def title(s, y, lines, z=236):
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in lines) > R - L: z -= 2
        for l in lines: s.t(L, y, l, z, INK, 650, k='n'); y += int(z * 1.05)
        return y + 35
    def marked(s, y, text, marks, size, x0):
        f = font('n', size, 500); g = font('n', size, 700); sp = s.d.textlength(' ', font=f); hot = [False] * (len(text) + 1)
        for m in marks: a = text.index(m); hot[a:a + len(m)] = [True] * len(m)
        lines = [[]]; x = x0; p = 0
        for w in text.split(' '):
            h = hot[p] or hot[p + len(w) - 1]; p += len(w) + 1; n = s.d.textlength(w, font=g if h else f)
            if x + n > R: lines.append([]); x = x0
            lines[-1].append((x, w, n, h)); x += n + sp
        for l in lines:
            for j, (x, w, n, h) in enumerate(l):
                if h: s.d.rectangle([x - 8, y, x + n + (sp + 1 if j + 1 < len(l) and l[j + 1][3] else 8), y + size * 1.12], fill=MARK)
            for x, w, n, h in l: s.d.text((x, y), w, font=g if h else f, fill=INK)
            y += int(size * 1.28)
        return y
    def foot(s, y, src, name):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 38
        f = font('i', 68); l = ''
        for w in ' '.join(src).split(' ') + ['']:
            if not w or s.d.textlength(l + ' ' + w, font=f) > R - L: s.t(L, y, l, 68, MUTE); y += 88; l = w
            else: l = (l + ' ' + w).strip()
        i = s.i.crop((0, 0, W, y + 40)); assert i.height <= 1.25 * W, i.height; i.save(f'{ROOT}/{name}', optimize=True); print(name, i.size)
def card1():
    c = Card(); y = c.title(75, ['Medicine was sure first', 'and checked later'], 270)
    for l in ('Years from the advice until it was taken back',): c.t(L, y, l, 96, INK2); y += 190
    unit = 1850 / 49
    for r in advice():
        top = r is advice()[0] or r['years'] == 49
        c.t(L, y, r['advice'], 104, INK, 650); y += 142
        x = L + r['years'] * unit; c.d.rectangle([L, y, x, y + 190], fill=ACCT if top else PALE)
        b = c.t(x + 40, y + 95, f"{r['years']} years" if top else str(r['years']), 190, ACCT if top else INK, 700, 'lm')
        if top: c.t(L + 45, y + 95, f"{r['given']} to {r['taken_back']}", 104, PAPER, 600, 'lm')
        else: c.t(b[2] + 60, y + 100, f"{r['given']} to {r['taken_back']}", 96, INK2, 500, 'lm')
        y += 275
    c.foot(y + 5, ['Five examples, not every reversal. Babies: from the first baby book with that advice, counted in a study of 2005, to the pediatricians in 1992. Peanuts: for babies with many allergies in the family. Aspirin: where it would help more than the bleeding would harm. Pain pills: from 2001 the label said "reported to be rare", and that data were missing. Sources: the medical groups\' statements, FDA label, a federal court, GAO, Federal Register.'], 'CARD.png')
def card2():
    c = Card(); y = c.title(75, ['The same panel:', 'an A in 2009, a D in 2022'], 250)
    c.t(L, y, 'U.S. Preventive Services Task Force on daily aspirin', 92, INK2); y += 118; c.t(L, y, 'for people who never had a heart attack or stroke', 92, INK2); y += 185
    for head, g, text, marks, col in (('2009', 'Grade A', '"' + WORDS[19] + '"', ['recommends the use of aspirin for men age 45 to 79 years'], PALE), ('2022', 'Grade D', '"' + WORDS[22] + '"', ['recommends against initiating low-dose aspirin use', 'adults 60 years or older.'], ACC)):
        c.t(L, y, head, 150, INK, 700); c.t(R, y, g, 150, ACCT, 700, 'ra'); y += 200; top = y
        y = c.marked(y, text, marks, 118, L + 75); c.d.rectangle([L, top + 8, L + 16, y - 15], fill=ACC); y += 70
        if head == '2009':
            m = '13 years later'; f = font('i', 104, 700); n = c.d.textlength(m, font=f); x = (W - n) / 2; c.d.rectangle([L, y + 62, x - 50, y + 66], fill=MUTE); c.d.rectangle([x + n + 50, y + 62, R, y + 66], fill=MUTE); c.t(x, y, m, 104, ACCT, 700); y += 200
    c.foot(y, ['Women from 55 to 79 had an A, too, to prevent strokes. In 2016 the panel had already dropped the A', 'for people in their sixties. CVD is heart disease and stroke. The advice of 2022 is about starting,', 'not about people already taking it. This is no medical advice. Source: the panel\'s two statements.'], 'CARD_2.png')
card1(); card2()
