#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, mil, words
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, MARK, GREY = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#ffe27a', '#bdb7aa'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s): s.i = Image.new('RGB', (W, 3750), PAPER); s.d = ImageDraw.Draw(s.i)
    def t(s, x, y, txt, size, col=INK, wt=400, k='i', a='la'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col, anchor=a); b = s.d.textbbox((x, y), txt, font=f, anchor=a); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= 3750, ('runs out', txt, b); return b
    def title(s, y, lines, z):
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in lines) > R - L: z -= 2
        for l in lines: s.t(L, y, l, z, INK, 650, 'n'); y += int(z * 1.02)
        return y + 70
    def marked(s, y, text, mark, size, x0, x1=R):
        a = text.index(mark); b = a + len(mark); f = font('n', size, 500); g = font('n', size, 700); sp = s.d.textlength(' ', font=f); lines = [[]]; x = x0; p = 0
        for w in text.split(' '):
            hot = a <= p < b; p += len(w) + 1; n = s.d.textlength(w, font=g if hot else f)
            if x + n > x1: lines.append([]); x = x0
            lines[-1].append((x, w, n, hot)); x += n + sp
        for l in lines:
            for j, (x, w, n, hot) in enumerate(l):
                if hot: s.d.rectangle([x - 8, y - size * .02, x + n + (sp + 1 if j + 1 < len(l) and l[j + 1][3] else 8), y + size * 1.08], fill=MARK)
            for x, w, n, hot in l: s.d.text((x, y), w, font=g if hot else f, fill=INK)
            y += int(size * 1.26)
        return y
    def foot(s, y, src, n):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 34
        for l in src: s.t(L, y, l, 70, MUTE); y += 88
        i = s.i.crop((0, 0, W, y + 30)); assert i.height <= 1.25 * W, i.height; i.save(f'{ROOT}/{n}', optimize=True); print(n, i.size)
def card1():
    c = Card(); y = c.title(75, ['Britain files battered husbands', 'under violence against women'], 236)
    b = c.t(L - 12, y - 30, f'{mil("m26")} million men', 330, ACCT, 700); y = b[3] + 50
    for l in ('were counted in a single year under', '"violence against women and girls"'): c.t(L, y, l, 96, INK2); y += 126
    y += 70; c.t(L, y, 'Calls for a separate strategy for men and boys?', 96, INK, 650); y += 125
    c.t(L, y, 'The answer, Home Office, December 2025:', 84, INK2); y += 140; top = y
    q = words('refusal'); q = '"' + q[q.index('this could lead'):].rstrip('.') + '"'
    y = c.marked(y, q, 'duplication and poor coordination', 138, L + 75); c.d.rectangle([L, top + 8, L + 16, y - 20], fill=ACC)
    c.foot(y + 45, ['Men aged 16 and over in England and Wales, year to March 2026: domestic abuse,', 'sexual victimization or stalking. Threats and control count, too, and not only', 'by a wife or partner. Survey estimate. Women: 3.2 million.', "Sources: Office for National Statistics; Home Office, Explanatory Note, p. 4."], 'CARD.png')
def card2():
    c = Card(); y = c.title(75, ['"Violence against women and girls":', '4 in 10 of the adults counted are men'], 236)
    for l in ('Victims in the count behind Britain\'s promise to halve violence against', 'women and girls, year to March 2026, people aged 16 and over'): c.t(L, y, l, 84, INK2); y += 108
    y += 90; full = R - L; top = 3.2
    for k, l, col in (('w26', 'Women', GREY), ('m26', 'Men', ACCT)):
        c.t(L, y, l, 120, INK, 700); y += 165; w = mil(k) / top * full; c.d.rectangle([L, y, L + w, y + 400], fill=col)
        c.t(L + w - 50, y + 200, f'{mil(k)} million', 190, INK if k == 'w26' else PAPER, 700, 'i', 'rm'); y += 490
    c.foot(y + 20, ['England and Wales. Domestic abuse, sexual victimization or stalking in the last year.', 'Survey estimates, rounded. Bars start at zero. Nobody under 16 is in this count.', 'Source: Office for National Statistics, October 22, 2026.'], 'CARD_2.png')
card1(); card2()
