#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/passages.tsv and sources/counts.tsv (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, words, count, cap
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, MARK, YEL, SHEET = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#f6cdb8', '#ffe27a', '#ffffff'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s): s.i = Image.new('RGB', (W, 3750), PAPER); s.d = ImageDraw.Draw(s.i)
    def w(s, txt, size, wt=400, k='i'): return s.d.textlength(txt, font=font(k, size, wt))
    def t(s, x, y, txt, size, col=INK, wt=400, k='i', right=False):
        f = font(k, size, wt); x = x - s.d.textlength(txt, font=f) if right else x
        s.d.text((x, y), txt, font=f, fill=col); b = s.d.textbbox((x, y), txt, font=f); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= 3750, ('runs out', txt, b)
    def title(s, y, lines, z):
        while max(s.w(l, z, 650, 'n') for l in lines) > R - L: z -= 2
        for l in lines: s.t(L, y, l, z, INK, 650, 'n'); y += int(z * 1.02)
        return y + 60
    def marked(s, y, text, mark, size, x0, x1):
        a = text.index(mark); b = a + len(mark); f = font('n', size, 500); g = font('n', size, 700); sp = s.d.textlength(' ', font=f); lines = [[]]; x = x0; p = 0
        for w in text.split(' '):
            hot = a <= p < b; p += len(w) + 1; n = s.d.textlength(w, font=g if hot else f)
            if x + n > x1: lines.append([]); x = x0
            lines[-1].append((x, w, n, hot)); x += n + sp
        for l in lines:
            for j, (x, w, n, hot) in enumerate(l):
                if hot: s.d.rectangle([x - 8, y + size * .04, x + n + (sp + 1 if j + 1 < len(l) and l[j + 1][3] else 8), y + size * 1.1], fill=YEL)
            for x, w, n, hot in l: s.d.text((x, y), w, font=g if hot else f, fill=INK)
            y += int(size * 1.27)
        return y
    def foot(s, y, lines, name):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 32
        for l in lines: s.t(L, y, l, 70, MUTE); y += 88
        i = s.i.crop((0, 0, W, y + 34)); assert i.height <= 1.25 * W, i.height; i.save(f'{ROOT}/{name}', optimize=True); print(name, i.size)
def card1():
    c = Card(); y = c.title(80, ['Students sign away a jury', 'to take the SAT'], 262)
    top = y; c.d.rectangle([L, top, R, top + 1400], fill=SHEET, outline=LINE, width=4); c.d.rectangle([L, top, L + 20, top + 1400], fill=ACC)
    x = L + 100; c.t(x, top + 40, 'SAT', 250, INK, 800); xx = x + c.w('SAT', 250, 800) + 60
    c.t(xx, top + 92, 'Testing Rules', 92, INK2, 600); c.t(xx, top + 206, 'Revised ' + words('sat', 'revised'), 76, MUTE)
    c.t(x, top + 385, 'Section 11. Venue and Waiver of Jury Trial', 84, INK, 650)
    e = c.marked(top + 530, '"' + words('sat', 'jury') + '"', 'waives any right to a jury trial', 158, x, R - 90)
    assert e < top + 1390, e - top; y = top + 1455
    z = 330; n = f'${cap("sat")}'; c.t(L, y - 20, n, z, ACCT, 750); xx = L + c.w(n, z, 750) + 75
    for j, l in enumerate(['The most College Board can owe a student,', 'or the test fee if that is more, as far', 'as the law allows (section 12)']): c.t(xx, y + 18 + j * 112, l, 88, INK if j == 0 else INK2, 600 if j == 0 else 400)
    c.foot(y + 405, ['Both sides give up the jury. Disputes go to arbitration or to small claims court.', 'Source: College Board, SAT Testing Rules, sections 10 to 12.'], 'CARD.png')
def card2():
    c = Card(); y = c.title(80, ['Even eighth graders give up', 'a jury to take a school test'], 250)
    c.t(L, y - 10, 'Students who took each College Board test. The rules of all four say:', 84, INK2); y += 115
    y = c.marked(y, '"' + words('psat89', 'jury') + '"', 'waives any right to a jury trial', 88, L, R) + 70
    big = count('psatnm'); full = R - L - 520
    for k, n, sub, col in [('psat89', 'PSAT 8/9', '8th and 9th grade, 2025-26', ACC), ('psat10', 'PSAT 10', '10th grade, 2025-26', '#cfc9bb'), ('psatnm', 'PSAT/NMSQT', '2025-26', '#cfc9bb'), ('sat', 'SAT', 'high school class of 2026', '#cfc9bb')]:
        c.t(L, y, n, 96, INK, 700); c.t(L + c.w(n, 96, 700) + 40, y + 18, sub, 72, MUTE); y += 130
        w = full * count(k) / big; c.d.rectangle([L, y, L + w, y + 150], fill=col)
        if k == 'psat89':
            e = full * count('psat89_8') / big; c.d.rectangle([L, y, L + e, y + 150], fill=ACCT)
        c.t(L + w + 35, y + 22, f'{count(k):,}', 96, INK, 700); y += 165
        if k == 'psat89': c.t(L, y + 5, f"{count('psat89_8'):,} of them were eighth graders", 84, ACCT, 700); y += 120
        y += 62
    c.foot(y + 5, ['SAT: everybody in the class of 2026 who took it in high school. A student can be in', 'more than one row. Sources: College Board, annual report 2026 and testing rules.'], 'CARD_2.png')
card1(); card2()
