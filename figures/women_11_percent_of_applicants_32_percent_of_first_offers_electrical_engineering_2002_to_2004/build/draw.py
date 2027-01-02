#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, S, offers, pct, words
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, GREY, MARK = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#bdb7aa', '#ffe066'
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
        return y
    def chip(s, y, txt, fill, col):
        f = font('i', 72, 700); n = s.d.textlength(txt, font=f); s.d.rounded_rectangle([R - n - 70, y, R, y + 118], 20, fill=fill); s.d.text((R - n - 35, y + 59), txt, font=f, fill=col, anchor='lm')
    def marked(s, y, text, mark, size, x0=L + 75, x1=R):
        a = text.index(mark); b = a + len(mark); f = font('n', size, 500); g = font('n', size, 700); sp = s.d.textlength(' ', font=f); lines = [[]]; x = x0; p = 0
        for w in text.split(' '):
            hot = a <= p + (w[0] == '"') < b; p += len(w) + 1; n = s.d.textlength(w, font=g if hot else f)
            if x + n > x1: lines.append([]); x = x0
            lines[-1].append((x, w, n, hot)); x += n + sp
        top = y
        for l in lines:
            for j, (x, w, n, hot) in enumerate(l):
                if hot: s.d.rectangle([x - 8, y, x + n + (sp + 1 if j + 1 < len(l) and l[j + 1][3] else 8), y + size * 1.12], fill=MARK)
            for x, w, n, hot in l: s.d.text((x, y), w, font=g if hot else f, fill=INK)
            y += int(size * 1.28)
        s.d.rectangle([L, top + 8, L + 16, y - 15], fill=ACC); return y
    def foot(s, y, src, n):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 35
        for l in src: s.t(L, y, l, 70, MUTE); y += 88
        i = s.i.crop((0, 0, W, y + 35)); assert i.height <= 1.25 * W, i.height; i.save(f'{ROOT}/{n}', optimize=True); print(n, i.size)
def card1():
    c = Card(); y = c.title(75, ["Science's boys' club gave", 'women the better odds']) + 30
    c.t(L, y, 'Jobs for new professors at big research universities, 2002 to 2004', 84, INK2); y += 150
    c.d.rectangle([L, y + 12, L + 70, y + 82], fill=GREY); c.t(L + 100, y + 47, 'Women among the applicants', 84, INK, 600, 'lm')
    c.d.rectangle([1620, y + 12, 1690, y + 82], fill=ACC); c.t(1720, y + 47, 'Women among the first offers', 84, INK, 600, 'lm'); y += 150
    x0, top = 980, 36
    for i, r in enumerate(S):
        c.d.rectangle([L, y, R, y + 3], fill=LINE); y += 36; big = i == 0; h = 165 if big else 118
        name = r['field'].split(' ') if 'engineering' in r['field'] else [r['field']]; z = 100 if big else 88; m = y + h + 4
        for j, n in enumerate(name): c.t(L, m + (j - (len(name) - 1) / 2) * z * 1.15, n, z, INK, 700 if big else 600, 'lm')
        for v, k in ((int(r['applied']), GREY), (int(r['first_offer']), ACC)):
            x1 = x0 + v / top * (R - x0); c.d.rectangle([x0, y, x1, y + h], fill=k); c.t(x1 - 28, y + h / 2, f'{v}%', 138 if big else 94, PAPER if k == ACC else INK, 700, 'rm'); y += h + 8
        y += 28
    c.foot(y, ['Average per job opening. Departments estimated their applicants. The report says only', 'the strongest women may have applied. Counted offer by offer, physics is 17%.', 'Source: National Research Council, 2010, Table S-2. Ordered by Congress in 2002.'], 'CARD.png')
def card2():
    c = Card(); y = c.title(75, ['Congress ordered the count.', 'Women had the better odds.']) + 70
    c.t(L, y, 'Senate hearing, October 3, 2002, the chairman', 92, INK, 700); y += 140
    y = c.marked(y, '"' + words(2) + '"', 'quantified', 128) + 25
    c.t(L + 75, y, 'He spoke of "systematic discrimination" against women', 84, INK2); y += 215
    c.t(L, y, 'The study that Congress then ordered, dated 2010', 92, INK, 700); y += 140
    y = c.marked(y, '"' + words(4) + '"', 'better-than-expected chances of being interviewed and receiving offers', 128) + 25
    w, n = offers('new professor'); c.t(L + 75, y, f'Women: about 17% of applicants, {pct(w, n):.0f}% of {n} first offers', 84, INK2); y += 185
    c.foot(y, ['New professors, six science fields, 2002 to 2004. The report adds that this needn\'t be', 'favoritism. In 28% of the searches, no woman was interviewed. Fewer women applied.', 'Sources: Senate Hearing 107-1117; National Research Council, 2010, pp. 56 to 68.'], 'CARD_2.png')
card1(); card2()
