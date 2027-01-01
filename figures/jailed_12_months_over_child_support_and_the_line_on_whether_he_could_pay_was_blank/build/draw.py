#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/passages.tsv (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, words, numbers
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, MARK = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#ffe27a'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s): s.i = Image.new('RGB', (W, 3750), PAPER); s.d = ImageDraw.Draw(s.i)
    def t(s, x, y, txt, size, col=INK, wt=400, k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col); b = s.d.textbbox((x, y), txt, font=f); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= 3750, ('runs out', txt, b); return b
    def head(s, kick, lines):
        s.t(L, 95, kick.upper(), 72, MUTE, 600); s.d.rectangle([L, 205, R, 208], fill=LINE); y, z = 255, 236
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in lines) > R - L: z -= 2
        for l in lines: s.t(L, y, l, z, INK, 650, 'n'); y += int(z * 1.05)
        return y + 75
    def marked(s, y, text, mark, size, x0, x1=R):
        a = text.index(mark) if mark else 0; b = a + len(mark or ''); f = font('n', size, 500); g = font('n', size, 700); sp = s.d.textlength(' ', font=f); lines = [[]]; x = x0; p = 0
        for w in text.split(' '):
            hot = a <= p + (w[0] == '"') < b; p += len(w) + 1; n = s.d.textlength(w, font=g if hot else f)
            if x + n > x1: lines.append([]); x = x0
            lines[-1].append((x, w, n, hot)); x += n + sp
        for l in lines:
            for j, (x, w, n, hot) in enumerate(l):
                if hot: s.d.rectangle([x - 8, y - size * .02, x + n + (sp + 1 if j + 1 < len(l) and l[j + 1][3] else 8), y + size * 1.1], fill=MARK)
            for x, w, n, hot in l: s.d.text((x, y), w, font=g if hot else f, fill=INK)
            y += int(size * 1.27)
        return y
    def said(s, y, text, mark, size):
        top = y; y = s.marked(y, text, mark, size, L + 75); s.d.rectangle([L, top + 8, L + 16, y - 15], fill=ACC); return y + 28
    def foot(s, y, src, name):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 36
        for l in src: s.t(L, y, l, 70, MUTE); y += 88
        i = s.i.crop((0, 0, W, y + 40)); assert i.height <= 1.25 * W, i.height; i.save(f'{ROOT}/{name}', optimize=True); print(name, i.size)
def card1():
    c = Card(); N = numbers(); y = c.head('Child support, South Carolina family court, 2008', ['Jailed for a year. The judge', 'never asked if he could pay.'])
    b = c.t(L, y - 40, N[1][1], 560, ACCT, 700); x = b[2] + 90
    c.t(x, y + 75, 'months in jail', 150, INK, 700); c.t(x, y + 265, 'after a hearing without a lawyer,', 92, INK2); c.t(x, y + 380, f'over ${float(N[0][1]):,.2f} in unpaid child support', 92, INK2); y += 640
    c.t(L, y, "The line on the court's form", 96, INK, 650); y += 140
    y = c.said(y, '"' + words('form') + '"', '(had) (did not have) the ability to make these support payments', 142) + 30
    c.t(L, y, 'The U.S. Supreme Court in 2011', 96, INK, 650); y += 140
    y = c.said(y, '"' + words('form', 1) + '"', 'left this statement as is', 142) + 20
    for l in ('It ruled that jailing him violated the Constitution.', 'By then he had served the whole year.'): c.t(L, y, l, 96, INK2); y += 124
    c.foot(y + 35, ["One case. The Court also ruled that the Constitution doesn't automatically require", 'a lawyer at such hearings.', 'Source: Turner v. Rogers, 564 U.S. 431, pages 437 to 439, 448 and 449.'], 'CARD.png')
def card2():
    c = Card(); y = c.head('Child support, hearings that can end in jail', ['The Supreme Court named', '4 protections for parents', 'without a lawyer'])
    for i, m in enumerate(('notice', 'a form', 'an opportunity at the hearing', 'an express finding by the court'), 1):
        q = words(f'safeguard_{i}'); q = '"' + q.replace('"', "'") + '"'; top = y
        c.t(L, y - 18, str(i), 200, ACCT, 700); y = max(c.marked(y, q, m, 112, L + 230), top + 210) + 62
    c.foot(y, ['Turner v. Rogers, 2011. For cases where the other parent has no lawyer either.', 'A state may use other safeguards that work as well. Debts owed to the state,', 'after welfare, were left open. Source: 564 U.S. 431, pages 447 to 449.'], 'CARD_2.png')
card1(); card2()
