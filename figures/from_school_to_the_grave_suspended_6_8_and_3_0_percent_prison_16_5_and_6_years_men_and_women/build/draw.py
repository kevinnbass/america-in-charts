#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, WORDS, four
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, GREY, MARK = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#bdb7aa', '#ffe27a'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s): s.i = Image.new('RGB', (W, 4300), PAPER); s.d = ImageDraw.Draw(s.i)
    def t(s, x, y, txt, size, col=INK, wt=400, k='i', a='la'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col, anchor=a); b = s.d.textbbox((x, y), txt, font=f, anchor=a); assert b[0] >= 40 and b[2] <= W - 40, ('runs out', txt, b); return b
    def title(s, y, lines, z):
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in lines) > R - L: z -= 2
        for l in lines: s.t(L, y, l, z, INK, 650, 'n'); y += int(z * 1.04)
        return y + 40
    def marked(s, y, text, mark, size, x0):
        f, g = font('n', size, 500), font('n', size, 700); sp = s.d.textlength(' ', font=f); lines = [[]]; x = x0; p = 0
        a = text.index(mark); b = a + len(mark)
        for w in text.split(' '):
            hot = a <= p < b; p += len(w) + 1; n = s.d.textlength(w, font=g if hot else f)
            if x + n > R: lines.append([]); x = x0
            lines[-1].append((x, w, n, hot)); x += n + sp
        for l in lines:
            for j, (x, w, n, hot) in enumerate(l):
                if hot: s.d.rectangle([x - 8, y - size * .02, x + n + (sp + 1 if j + 1 < len(l) and l[j + 1][3] else 8), y + size * 1.08], fill=MARK)
            for x, w, n, hot in l: s.d.text((x, y), w, font=g if hot else f, fill=INK)
            y += int(size * 1.26)
        return y
    def foot(s, y, lines, name):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 32
        for l in lines: s.t(L, y, l, 68, MUTE); y += 86
        i = s.i.crop((0, 0, W, y + 34)); assert i.height <= 1.25 * W, i.height; i.save(f'{ROOT}/{name}', optimize=True); print(name, i.size)
def one():
    c = Card(); y = c.title(75, ['From the classroom to the grave,', "America's men came off worse"], 236)
    for x, col, name in ((L, ACC, 'Boys and men'), (L + 860, GREY, 'Girls and women')):
        c.d.rectangle([x, y + 10, x + 70, y + 80], fill=col); c.t(x + 95, y, name, 84, INK, 600)
    y += 170; full = 2040
    for k, label, a, b, pa, pb, year in four():
        e = c.t(L, y, label, 88, INK, 650); c.t(e[2] + 34, y, year, 88, MUTE, 400); y += 124
        for v, p, col, tc in ((a, pa, ACC, ACCT), (b, pb, GREY, INK)):
            w = full * v / max(a, b); c.d.rectangle([L, y, L + w, y + 152], fill=col); c.t(L + w + 38, y + 76, p, 136, tc, 700, a='lm'); y += 166
        y += 66
    c.foot(y, ['Each pair has its own scale from zero. Four counts picked for one story, not all there are.',
               'Spouse cases: 75 largest counties. Miss 65: at the death rates of 2024.',
               'Sources: Education Department; Bureau of Justice Statistics (2019, 1995); World Bank.'], 'CARD.png')
def two():
    c = Card(); y = c.title(75, ['He got a year in jail.', 'This line stayed blank.'], 250)
    c.t(L, y, 'The court form for a father behind on child support,', 92, INK2); y += 118
    c.t(L, y, 'South Carolina, 2008', 92, INK2); y += 190; top = y
    y = c.marked(y, '"' + WORDS['form'] + '"', '(had) (did not have) the ability to make these support payments', 186, L + 85); c.d.rectangle([L, top + 8, L + 18, y - 20], fill=ACC); y += 90
    for l in ('The form lets the judge choose. The judge chose neither.', 'In 2011 the Supreme Court ruled that jailing him this way', 'violated the Constitution. He had already done the year.'): c.t(L, y, l, 96, INK, 600); y += 128
    y += 50
    c.foot(y, ['He had missed payments and been held in contempt before. The yellow is ours.',
               'Source: Supreme Court of the United States, Turner v. Rogers, June 20, 2011.'], 'CARD_2.png')
one(); two()
