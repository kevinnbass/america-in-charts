#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/passages.tsv (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, w, facts
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, MARK = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#f6cdb8'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s): s.i = Image.new('RGB', (W, 3750), PAPER); s.d = ImageDraw.Draw(s.i)
    def t(s, x, y, txt, size, col=INK, wt=400, k='i', a='la'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col, anchor=a); b = s.d.textbbox((x, y), txt, font=f, anchor=a); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= 3750, ('runs out', txt, b)
    def title(s, y, lines, z=236):
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in lines) > R - L: z -= 2
        for l in lines: s.t(L, y, l, z, INK, 650, 'n'); y += int(z * 1.02)
        return y + 90
    def said(s, y, text, marks, size):
        top, x0 = y, L + 75; spans = []
        for m in marks: a = text.index(m); spans.append((a, a + len(m)))
        f, g = font('n', size, 500), font('n', size, 700); sp = s.d.textlength(' ', font=f); lines = [[]]; x = x0; p = 0
        for word in text.split(' '):
            hot = any(a <= p < b for a, b in spans); p += len(word) + 1; n = s.d.textlength(word, font=g if hot else f)
            if x + n > R: lines.append([]); x = x0
            lines[-1].append((x, word, n, hot)); x += n + sp
        for l in lines:
            for j, (x, word, n, hot) in enumerate(l):
                if hot: s.d.rectangle([x - 8, y - size * .02, x + n + (sp + 1 if j + 1 < len(l) and l[j + 1][3] else 8), y + size * 1.08], fill=MARK)
            for x, word, n, hot in l: s.d.text((x, y), word, font=g if hot else f, fill=ACCT if hot else INK)
            y += int(size * 1.26)
        s.d.rectangle([L, top + 8, L + 16, y - 15], fill=ACC); return y
    def foot(s, y, lines, name):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 40
        for l in lines: s.t(L, y, l, 70, MUTE); y += 90
        i = s.i.crop((0, 0, W, y + 30)); assert i.height <= 1.25 * W, i.height; i.save(f'{ROOT}/{name}', optimize=True); print(name, i.size)
def card1():
    c = Card(); y = c.title(75, ['The Supreme Court protected', 'her hours. His were his', 'own problem.'])
    for head, tag, key, marks in (('1905: a ten-hour limit for bakers', 'STRUCK DOWN', 'lochner', ['grown and intelligent men', 'mere meddlesome interferences']), ('1908: a ten-hour limit for women', 'UPHELD', 'muller', ['legislation designed for her protection may be sustained,', 'not necessary for men,'])):
        c.t(L, y, head, 104, INK, 650); c.t(R, y, tag, 104, ACCT, 700, a='ra'); y += 160
        y = c.said(y, '"... ' + w(key) + '."' if key == 'muller' else '"' + w(key) + ' ..."', marks, 128) + 75
    c.foot(y, ["Bakers in New York; women in Oregon's factories and laundries. In 1917 the Court upheld", "a ten-hour law for men in Oregon's mills and factories. Sources: Lochner v. New York,", "1905, paragraph 15; Muller v. Oregon, 1908, paragraph 17."], 'CARD.png')
def card2():
    c = Card(); f = facts(); y = c.title(75, ['1842: The law took women and', f'girls out. Boys went in at ten.'])
    c.t(L, y, "Who could work underground in Britain's mines under the law of 1842", 84, INK2); y += 150
    for who, out in (('Women of every age', 1), ('Girls of every age', 1), (f'Boys under {f["got"]}', 1), (f'Boys of {f["got"]} and older', 0), ('Men', 0)):
        if not out: c.d.rectangle([L, y, R, y + 212], fill=MARK)
        c.d.rectangle([L, y + 212, R, y + 215], fill=LINE); c.t(L + 45, y + 106, who, 124, INK, 600, a='lm'); c.t(R - 45, y + 106, 'OUT' if out else 'STILL DOWN', 124, MUTE if out else ACCT, 600 if out else 700, a='rm'); y += 215
    y += 75; c.t(L, y, "Lord Ashley, the bill's author, on the changes that he accepted:", 84, INK2); y += 130
    y = c.said(y, '"' + w('sacrifice').replace('he was ', '') + '"', ['sacrifice the children in order to save the women'], 150) + 60
    c.foot(y, [f'He had asked for boys to stay out until {f["asked"]}. Sources: House of Commons, June 7, 1842;', 'August 6, 1842, column 1098 (the Home Secretary on the bill, and Lord Ashley in the', "reporter's indirect speech)."], 'CARD_2.png')
card1(); card2()
