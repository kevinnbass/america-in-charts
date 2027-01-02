#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/passages.tsv (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, words
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, MARK = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#ffe27a'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s): s.i = Image.new('RGB', (W, 4200), PAPER); s.d = ImageDraw.Draw(s.i)
    def t(s, x, y, txt, size, col=INK, wt=400, k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col); b = s.d.textbbox((x, y), txt, font=f); assert b[0] >= 40 and b[2] <= W - 40, ('runs out', txt, b)
    def title(s, y, lines, z):
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in lines) > R - L: z -= 2
        for l in lines: s.t(L, y, l, z, INK, 650, 'n'); y += int(z * 1.02)
        return y + 62
    def marked(s, y, text, mark, size, x0, strike=None):
        f, g = font('n', size, 500), font('n', size, 700); sp = s.d.textlength(' ', font=f); lines = [[]]; x = x0; p = 0
        span = lambda m: (text.index(m), text.index(m) + len(m)) if m else (-1, -1)
        a, b = span(mark); c, d = span(strike)
        for w in text.split(' '):
            hot, out = a <= p + (w[0] == '"') < b, c <= p < d; p += len(w) + 1; n = s.d.textlength(w, font=g if hot else f)
            if x + n > R: lines.append([]); x = x0
            lines[-1].append((x, w, n, hot, out)); x += n + sp
        for l in lines:
            for j, (x, w, n, hot, out) in enumerate(l):
                if hot: s.d.rectangle([x - 8, y - size * .02, x + n + (sp + 1 if j + 1 < len(l) and l[j + 1][3] else 8), y + size * 1.08], fill=MARK)
            for j, (x, w, n, hot, out) in enumerate(l):
                s.d.text((x, y), w, font=g if hot else f, fill=MUTE if out else INK)
                if out: s.d.rectangle([x, y + size * .54, x + n + (sp + 1 if j + 1 < len(l) and l[j + 1][4] else 0), y + size * .60], fill=ACC)
            y += int(size * 1.24)
        return y
    def rule(s, y, head, text, mark, size):
        s.t(L, y, head, 88, INK, 650); y += 122; top = y
        y = s.marked(y, text, mark, size, L + 75); s.d.rectangle([L, top + 8, L + 16, y - 12], fill=ACC); return y + 52
    def foot(s, y, lines, name):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 30
        for l in lines: s.t(L, y, l, 68, MUTE); y += 86
        i = s.i.crop((0, 0, W, y + 30)); assert i.height <= 1.25 * W, i.height; i.save(f'{ROOT}/{name}', optimize=True); print(name, i.size)
q = lambda k, end='.': '"' + words(k).rstrip('.,') + end + '"'
def one():
    c = Card(); y = c.title(70, ['Federal law still puts men second,', 'in black and white'], 236)
    y = c.rule(y, "Head of the Women's Bureau in Washington: a woman, since 1920", q('bureau_law'), 'a woman,', 109)
    y = c.rule(y, 'Free sterilization under most health plans: for her, not for him', q('plans_footnote').split(', which')[0] + '"', 'sterilization surgery for men"', 109)
    y = c.rule(y, 'No pat-downs in prison by the other sex: for women only', q('prison_rule'), 'of female inmates,', 109)
    y = c.rule(y, 'Child born abroad, parents unmarried: only he must promise', q('child_father_money', ''), 'the father', 109)
    c.foot(y, ["In force on January 1, 2027. The second is the guideline that the law makes plans follow.",
               "Sources: 29 U.S.C. 12; 42 U.S.C. 300gg-13; Federal Register, January 12, 2022, page",
               "1764; 28 CFR 115.15(b); 8 U.S.C. 1409(a)(3)."], 'CARD.png')
def two():
    c = Card(); y = c.title(70, ['In 2012 Congress edited this sentence', 'and kept "a woman"'], 224)
    c.t(L, y, "Who runs the Labor Department's Women's Bureau, 29 U.S.C. 12", 88, INK, 650); y += 150; top = y
    old = words('bureau_2012').split('"')[1]
    y = c.marked(y, '"' + words('bureau_law').rstrip('.') + old.replace(', by', ', by') + '."', 'a woman,', 168, L + 75, old.lstrip(', ')); c.d.rectangle([L, top + 8, L + 16, y - 15], fill=ACC); y += 60
    c.t(L, y, 'Struck through: what Public Law 112-166 of August 10, 2012, took out.', 80, INK2); y += 112
    c.t(L, y, 'Marked: what has stood there since June 5, 1920.', 80, INK2); y += 150
    c.foot(y, ["That law took the Senate's approval out of the sentence. It didn't touch the other words.",
               'Source: U.S. Code, title 29, section 12, with its note on the change of 2012.'], 'CARD_2.png')
one(); two()
