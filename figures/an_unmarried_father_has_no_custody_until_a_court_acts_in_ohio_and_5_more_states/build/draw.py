#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, words, BIR
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, MARK = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#ffe27a'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s): s.i = Image.new('RGB', (W, 4200), PAPER); s.d = ImageDraw.Draw(s.i)
    def t(s, x, y, txt, size, col=INK, wt=400, k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col); b = s.d.textbbox((x, y), txt, font=f); assert b[0] >= 40 and b[2] <= W - 40, ('runs out', txt, b); return b[2]
    def title(s, y, lines, z):
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in lines) > R - L: z -= 2
        for l in lines: s.t(L, y, l, z, INK, 650, 'n'); y += int(z * 1.02)
        return y + 62
    def marked(s, y, text, mark, size, x0):
        f, g = font('n', size, 500), font('n', size, 700); sp = s.d.textlength(' ', font=f); lines = [[]]; x = x0; p = 0; a = text.index(mark); b = a + len(mark)
        for w in text.split(' '):
            hot = a <= p + (w[0] == '"') < b; p += len(w) + 1; n = s.d.textlength(w, font=g if hot else f)
            if x + n > R: lines.append([]); x = x0
            lines[-1].append((x, w, n, hot)); x += n + sp
        for l in lines:
            for j, (x, w, n, hot) in enumerate(l):
                if hot: s.d.rectangle([x - 8, y - size * .02, x + n + (sp + 1 if j + 1 < len(l) and l[j + 1][3] else 8), y + size * 1.08], fill=MARK)
            for x, w, n, hot in l: s.d.text((x, y), w, font=g if hot else f, fill=INK)
            y += int(size * 1.24)
        return y
    def rule(s, y, head, text, mark, size):
        s.t(L, y, head, 88, INK, 650); y += 122; top = y
        y = s.marked(y, text, mark, size, L + 75); s.d.rectangle([L, top + 8, L + 16, y - 12], fill=ACC); return y + 52
    def foot(s, y, lines, name):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 30
        for l in lines: s.t(L, y, l, 68, MUTE); y += 86
        i = s.i.crop((0, 0, W, y + 30)); assert i.height <= 1.25 * W, i.height; i.save(f'{ROOT}/{name}', optimize=True); print(name, i.size)
def part(k, a, z): t = words(k); t = t[t.index(a):t.index(z) + len(z)]; return '"' + t + '"'
def one():
    c = Card(); y = c.title(70, ['In Ohio, an unmarried father has', 'no custody until a court acts'], 236)
    y = c.rule(y, "Ohio's law, in its own words", part('ohio_law', 'An unmarried female', 'issues an order'), 'sole residential parent and legal custodian', 158)
    n = round(int(BIR['ohio_women']['value']), -3); x = c.t(L, y + 10, f'{n:,}', 330, ACC, 650, 'n') + 70
    for k, l in enumerate(['unmarried women in Ohio', 'with a new baby']): c.t(x, y + 92 + k * 128, l, 108, INK, 650)
    y += 440
    c.foot(y, ['Law in force on January 1, 2027. The act of December 2026 that replaces it keeps the rule.',
               'The number is a survey estimate for 2023, give or take 5,111.',
               'Sources: Ohio Revised Code, section 3109.042(A); Census Bureau, ACS-62, table 1.'], 'CARD.png')
def two():
    c = Card(); y = c.title(70, ['He signed as the father.', 'In five more States, she has custody.'], 200)
    for st, k, a, z, m in [
        ('Massachusetts', 'massachusetts', 'the person who gave birth', 'nonmarital child', 'shall continue to have custody'),
        ('Michigan', 'michigan', 'the mother has', 'minor child', 'the mother has initial custody'),
        ('Minnesota', 'minnesota', 'Until a', 'sole custody', 'the mother has sole custody'),
        ('South Carolina', 'south_carolina', 'Unless', 'natural mother', 'solely in the natural mother'),
        ('Wisconsin', 'wisconsin', 'the mother shall', 'orders otherwise', 'the mother shall have sole legal custody')]:
        y = c.rule(y, st, part(k, a, z), m, 109)
    c.foot(y, ['Laws as published on January 1, 2027. In each State a court can decide otherwise.',
               'Sources: Mass. G.L. c. 209C, s. 10(b); MCL 722.1006; Minn. Stat. 257.75, subd. 3;',
               'S.C. Code 63-17-20(B); Wis. Stat. 767.82(2m).'], 'CARD_2.png')
one(); two()
