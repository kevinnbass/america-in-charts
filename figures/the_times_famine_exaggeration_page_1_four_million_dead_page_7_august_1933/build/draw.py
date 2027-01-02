#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/quotations.tsv (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, words
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, MARK = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#ffe27a'
W, L, R, GAP = 3000, 135, 2865, 150
CW = (R - L - GAP) // 2
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s): s.i = Image.new('RGB', (W, 3750), PAPER); s.d = ImageDraw.Draw(s.i)
    def t(s, x, y, txt, size, col=INK, wt=400, k='i', right=R + 60):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col); b = s.d.textbbox((x, y), txt, font=f); assert b[0] >= 40 and b[2] <= right and b[3] <= 3750, ('runs out', txt, b)
    def title(s, y, lines, z=250):
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in lines) > R - L: z -= 2
        for l in lines: s.t(L, y, l, z, INK, 650, 'n'); y += int(z * 1.04)
        return y + 90
    def marked(s, x0, y, text, marks, size):
        hot = set()
        for m in marks: a = text.index(m); hot |= set(range(a, a + len(m)))
        x1 = x0 + CW; lines = [[]]; x = x0; p = 0; sp = s.d.textlength(' ', font=font('n', size, 500))
        for w in text.split(' '):
            h = any(i in hot for i in range(p, p + len(w))); p += len(w) + 1; n = s.d.textlength(w, font=font('n', size, 700 if h else 500))
            if x + n > x1: lines.append([]); x = x0
            lines[-1].append((x, w, n, h)); x += n + sp
        for l in lines:
            for j, (x, w, n, h) in enumerate(l):
                if h: s.d.rectangle([x - 10, y + size * .0, x + n + (sp + 1 if j + 1 < len(l) and l[j + 1][3] else 10), y + size * 1.1], fill=MARK)
            for x, w, n, h in l: s.d.text((x, y), w, font=font('n', size, 700 if h else 500), fill=INK)
            y += int(size * 1.27)
        return y
    def column(s, x, y, big, lines, text, marks, size, col):
        s.d.rectangle([x, y, x + CW, y + 12], fill=col); y += 50
        s.t(x, y, big, 210, col, 750, right=x + CW + 20); y += 275
        for t, wt in lines: s.t(x, y, t, 84, INK if wt > 500 else INK2, wt, right=x + CW + 20); y += 112
        return s.marked(x, y + 45, text, marks, size)
    def foot(s, y, src):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 36
        for l in src: s.t(L, y, l, 68, MUTE); y += 88
        s.i = s.i.crop((0, 0, W, y + 36))
    def save(s, n): assert s.i.height <= 1.25 * W, s.i.height; s.i.save(f'{ROOT}/{n}', optimize=True); print(n, s.i.size)
def cut(a, b, n): t = words(n); i = t.index(a); return t[i:t.index(b) + len(b)]
def card1():
    c = Card(); y = c.title(80, ['The Times put the soft', 'famine story on page 1'])
    left = '"' + cut('Any report', 'propaganda.', 5) + ' The food shortage ... has, however, ' + cut('caused', 'loss of life.', 5) + '"'
    right = '"... ' + cut('the recent', 'exaggeration.', 7) + '"'
    a = c.column(L, y, 'Page 1', [('August 24, 1933', 650), ('From its man in Moscow', 400)], left, ['an exaggeration or malignant propaganda'], 134, ACCT)
    b = c.column(L + CW + GAP, y, 'Page 7', [('August 25, 1933', 650), ('From its man in Berlin', 400)], right, ['four million deaths', 'an understatement'], 134, INK)
    c.foot(max(a, b) + 60, ['Both passages as printed in Eugene Lyons, "Assignment in Utopia" (1937), pages 573, 574.', 'Dates and pages of the Times: U.S. Commission on the Ukraine Famine, 1988. By Lyons, the', 'page 1 story also said that deaths had "at least trebled" in some provinces. Its headline:', '"Famine Toll Heavy in Southern Russia". The four million was an estimate, not a count.']); c.save('CARD.png')
def card2():
    c = Card(); y = c.title(80, ["In private, the Times's man", 'in Moscow guessed 10 million dead'])
    a = c.column(L, y, 'In print', [('March 31, 1933', 650), ('The New York Times, page 13', 400)], '"' + words(2) + '"', ['no actual starvation'], 128, ACCT)
    b = c.column(L + CW + GAP, y, 'In private', [('September 1933', 650), ('A British diplomat to London', 400)], '"' + words(8) + '"', ['10 million people'], 128, INK)
    c.foot(max(a, b) + 70, ['Walter Duranty. In August 1933 he did print "deaths and actual starvation" in some districts.', 'The 10 million is his guess for the whole Soviet Union. Scholars: three million to over eight', 'million Ukrainians. Sources: reprint of the article at garethjones.org; U.S. Commission on', 'the Ukraine Famine, report to Congress, 1988, pages ix and 170 to 172.']); c.save('CARD_2.png')
card1(); card2()
