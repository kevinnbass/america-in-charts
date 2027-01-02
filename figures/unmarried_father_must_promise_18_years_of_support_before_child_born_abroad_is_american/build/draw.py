#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, RULES, words, both, only_father
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, GREY, MARK = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#bdb7aa', '#fbe08a'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s): s.i = Image.new('RGB', (W, 3750), PAPER); s.d = ImageDraw.Draw(s.i)
    def t(s, x, y, txt, size, col=INK, wt=400, a='la', k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col, anchor=a); b = s.d.textbbox((x, y), txt, font=f, anchor=a); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= 3750, ('runs out', txt, b); return b
    def title(s, y, lines, z=236):
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in lines) > R - L: z -= 2
        for l in lines: s.t(L, y, l, z, INK, 650, k='n'); y += int(z * 1.04)
        return y + 35
    def marked(s, y, text, mark, size, x0, x1=R):
        a = text.index(mark); b = a + len(mark); f = font('n', size, 500); g = font('n', size, 700); sp = s.d.textlength(' ', font=f); lines = [[]]; x = x0; p = 0
        for w in text.split(' '):
            hot = a <= p + (w[0] == '"') < b; p += len(w) + 1; n = s.d.textlength(w, font=g if hot else f)
            if x + n > x1: lines.append([]); x = x0
            lines[-1].append((x, w, n, hot)); x += n + sp
        for l in lines:
            for j, (x, w, n, hot) in enumerate(l):
                if hot: s.d.rectangle([x - 8, y - size * .02, x + n + (sp + 1 if j + 1 < len(l) and l[j + 1][3] else 8), y + size * 1.1], fill=MARK)
            for x, w, n, hot in l: s.d.text((x, y), w, font=g if hot else f, fill=INK)
            y += int(size * 1.28)
        return y
    def foot(s, y, src, n):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 40
        for l in src: s.t(L, y, l, 70, MUTE); y += 90
        i = s.i.crop((0, 0, W, y + 35)); assert i.height <= 1.25 * W, i.height; i.save(f'{ROOT}/{n}', optimize=True); print(n, i.size)
def card1():
    c = Card(); y = c.title(75, ['Unmarried dads must promise to pay', "for children born abroad. Moms needn't."])
    for l in ('What U.S. law asks before the child of an unmarried American', 'and a foreigner counts as an American:'): c.t(L, y, l, 88, INK2); y += 112
    y += 60
    for who, big, col, small, q, m in (('If the American is the father', 'A promise', ACCT, 'in writing, to pay until 18', f'"{words("f_promise")}"', 'agreed in writing to provide financial support'),
                                  ('If the American is the mother', 'No promise', INK, 'asked for', f'"a person born [...] {words("m_birth")}"', 'acquired at birth')):
        top = y; c.t(L + 75, y, who, 104, INK, 650); y += 125
        b = c.t(L + 75, y + 200, big, 250, col, 700, 'ls'); c.t(b[2] + 45, y + 200, small, 96, INK2, 500, 'ls'); y += 300
        y = c.marked(y, q, m, 112, L + 75); c.d.rectangle([L, top + 8, L + 16, y - 20], fill=ACC); y += 75
    c.foot(y, ['Father or mother, the American also needs five years in the U.S. Honorable military', 'service abroad counts. A father has to prove the blood tie, too, and needs one more', 'step before the child is 18. If he died before that, no promise is needed. Once all', 'is done, citizenship counts from birth.', 'Source: 8 U.S.C. 1409(a)(3) and (c), United States Code, 2024 Edition.'], 'CARD.png')
def card2():
    assert (both(), only_father()) == (2, 3)
    c = Card(); y = c.title(75, ['An unmarried father has three', 'extra steps. A mother has none.'])
    for l in ('What the law asks when a child is born outside the U.S. to an', "American and a foreigner who aren't married:"): c.t(L, y, l, 88, INK2); y += 112
    y += 50; xf, xm = 2240, 2660
    c.t(xf, y, 'Father', 100, ACCT, 700, 'ma'); c.t(xm, y, 'Mother', 100, INK, 700, 'ma'); y += 155
    say = [('U.S. citizen when the child is born',), ('Five years in the U.S. before the birth,', 'two of them after age 14'), ('Proof of the blood tie by', '"clear and convincing evidence"'), ('Written promise to support', 'the child until 18'), ('Before the 18th birthday, one of three:', 'an oath in writing that the child is his,', 'a court ruling, or legitimation')]
    for (q, f, m), ls in zip(RULES, say):
        h = 108 * len(ls) + 90
        if not m: c.d.rectangle([L, y, R, y + h], fill='#f8ebe4')
        c.d.rectangle([L, y, R, y + 3], fill=GREY); mid = y + h / 2
        for j, l in enumerate(ls): c.t(L + 30, y + 42 + 108 * j, l, 88, INK, 600 if not m else 400)
        c.t(xf, mid, 'yes' if f else 'no', 130, ACCT, 700, 'mm'); c.t(xm, mid, 'yes' if m else 'no', 130, INK if m else MUTE, 700, 'mm'); y += h
    y += 70
    c.t(L, y, 'The father can do the last two on one form: DS-5507.', 88, INK, 650); y += 118
    c.t(L, y, "Sign it before a consul or a notary, before the child's 18th birthday.", 84, INK, 400); y += 150
    c.foot(y, ['For births since June 12, 2017. Honorable military service abroad counts toward the', 'five years. If the father died before the child was 18, no promise is needed. Other', 'papers can count as the promise. Sources: 8 U.S.C. 1401(g) and 1409;', 'Citizenship and Immigration Services, Policy Manual; State Department, Form DS-5507.'], 'CARD_2.png')
card1(); card2()
