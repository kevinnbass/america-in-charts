#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, words, child, sample
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, PALE, GREY, MARK = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#e9b9a5', '#cfcabd', '#ffe169'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s): s.i = Image.new('RGB', (W, 3900), PAPER); s.d = ImageDraw.Draw(s.i)
    def t(s, x, y, txt, size, col=INK, wt=400, a='la', k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col, anchor=a); b = s.d.textbbox((x, y), txt, font=f, anchor=a); assert b[0] >= 40 and b[2] <= W - 40, ('runs out', txt, b); return b
    def head(s, kick, title, sub, z=236):
        s.t(L, 95, kick.upper(), 72, MUTE, 600); s.d.rectangle([L, 205, R, 208], fill=LINE); y = 250
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in title) > R - L: z -= 2
        for l in title: s.t(L, y, l, z, INK, 650, k='n'); y += int(z * 1.03)
        y += 30
        for l in sub: s.t(L, y, l, 84, INK2); y += 108
        return y
    def passage(s, y, text, marks, size, x0, x1=R):
        hot = [False] * len(text)
        for m in marks:
            a = text.index(m); hot[a:a + len(m)] = [True] * len(m)
        f = font('n', size, 500); g = font('n', size, 700); sp = s.d.textlength(' ', font=f); lines = [[]]; x = x0; p = 0; top = y
        for w in text.split(' '):
            h = hot[p + (w[0] == '"')]; p += len(w) + 1; k = s.d.textlength(w, font=g if h else f)
            if x + k > x1: lines.append([]); x = x0
            lines[-1].append((x, w, k, h)); x += k + sp
        for l in lines:
            for j, (x, w, k, h) in enumerate(l):
                if h: s.d.rectangle([x - 8, y - size * .07, x + k + (sp + 1 if j + 1 < len(l) and l[j + 1][3] else 8), y + size * 1.05], fill=MARK)
            for x, w, k, h in l: s.d.text((x, y), w, font=g if h else f, fill=INK)
            y += int(size * 1.27)
        s.d.rectangle([L, top + 8, L + 16, y - 15], fill=ACC); return y
    def foot(s, y, src, n):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 38
        for l in src: s.t(L, y, l, 70, MUTE); y += 88
        i = s.i.crop((0, 0, W, y + 35)); assert i.height <= 1.25 * W, i.height; i.save(f'{ROOT}/{n}', optimize=True); print(n, i.size)
def card1():
    c = Card(); k = child(); y = c.head("Social Security, survivor's benefits", ['Social Security denied a child', 'over murder allegations', "its files didn't support"], [])
    b = c.t(L - 10, y + 470, str(k['six']), 600, ACCT, 700, 'ls'); x = b[2] + 90
    for j, l in enumerate(("years old: the child's age", 'when the mother died')): c.t(x, y + 175 + 140 * j, l, 122, INK, 650, 'ls')
    c.t(x, y + 462, f"The claim was filed at {k['age']}, in {k['filed']}.", 84, INK2, 400, 'ls')
    y += 575; c.t(L, y, "The inspector general's report, page 4", 84, INK, 650); y += 130
    w = words('case') + ' ' + words('case', 1).split(' As a result')[0]; w = w[w.index('The employee denied'):]
    y = c.passage(y, '"' + w + '"', ['allegations the child murdered the mother.', 'age 6', 'no evidence supporting the allegation'], 104, L + 75) + 35
    c.foot(y, ["\"SSA's system\" means Social Security's own records. The report doesn't say who", "made the allegations. Source: Social Security's inspector general, September 29, 2025."], 'CARD.png')
def card2():
    c = Card(); r, w, u = sample(); y = c.head("Social Security, children's claims", ['Only 50 of 100 Social Security', 'child denials passed the audit'], ['100 claims drawn at random from 75,424 that were denied', "and still hadn't been approved in July 2023"]) + 70
    s, g = 138, 24; cols = [GREY] * r + [PALE] * u + [ACCT] * w
    for i, col in enumerate(cols): X = L + (i % 10) * (s + g); Y = y + (i // 10) * (s + g); c.d.rectangle([X, Y, X + s, Y + s], fill=col)
    x = L + 10 * (s + g) + 90; h = s + g
    for row, num, col, ls in ((0, r, INK2, ('denied correctly',)), (5, u, ACC, ("couldn't be settled:", "staff hadn't finished", 'the required steps')), (8.75, w, ACCT, ('denied wrongly',))):
        Y = y + row * h; c.t(x, Y + 185, str(num), 250, col, 700, 'ls')
        for j, l in enumerate(ls): c.t(x, Y + 300 + 100 * j, l, 88, INK, 600 if j == 0 else 400, 'ls')
    c.foot(y + 10 * h + 175, ['Claims filed January 2019 to July 2023, not counting denials over disability.', 'Six of the 12 wrong denials caused no underpayment.', "Source: Social Security's inspector general, September 29, 2025."], 'CARD_2.png')
if __name__ == '__main__': card1(); card2()
