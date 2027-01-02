#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/quotations.tsv (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, words, LAND, OPTION, YEARS
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, MARK = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#f6cdb8'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s): s.i = Image.new('RGB', (W, 3750), PAPER); s.d = ImageDraw.Draw(s.i)
    def t(s, x, y, txt, size, col=INK, wt=400, k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col); b = s.d.textbbox((x, y), txt, font=f); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= 3750, ('runs out', txt, b)
    def title(s, y, lines, z):
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in lines) > R - L: z -= 2
        for l in lines: s.t(L, y, l, z, INK, 650, 'n'); y += int(z * 1.02)
        return y + 70
    def marked(s, y, text, mark, size, x0, x1=R):
        a = text.index(mark) if mark else 0; b = a + len(mark or ''); f = font('n', size, 500); g = font('n', size, 700); sp = s.d.textlength(' ', font=f); lines = [[]]; x = x0; p = 0
        for w in text.split(' '):
            hot = a <= p + (w[0] in '"\u201c') < b; p += len(w) + 1; n = s.d.textlength(w, font=g if hot else f)
            if x + n > x1: lines.append([]); x = x0
            lines[-1].append((x, w, n, hot)); x += n + sp
        for l in lines:
            for j, (x, w, n, hot) in enumerate(l):
                if hot: s.d.rectangle([x - 8, y - size * .02, x + n + (sp + 1 if j + 1 < len(l) and l[j + 1][3] else 8), y + size * 1.08], fill=MARK)
            for x, w, n, hot in l: s.d.text((x, y), w, font=g if hot else f, fill=ACCT if hot else INK)
            y += int(size * 1.26)
        return y
    def said(s, y, who, text, mark, size):
        top = y
        if who: s.t(L + 75, y, who, 92, INK2); y += 130
        y = s.marked(y, text, mark, size, L + 75); s.d.rectangle([L, top + 8, L + 16, y - 15], fill=ACC); return y + 28
def foot(c, y, lines, name):
    c.d.rectangle([L, y, R, y + 3], fill=LINE); y += 30
    for l in lines: c.t(L, y, l, 70, MUTE); y += 86
    i = c.i.crop((0, 0, W, y + 30)); assert i.height <= 1.25 * W, i.height; i.save(f'{ROOT}/{name}', optimize=True); print(name, i.size)
def part(n, a, b=None):
    w = words(n); i = w.index(a); return w[i:w.index(b) + len(b) if b else len(w)]
def card():
    c = Card(); y = c.title(75, ['New York State took private land', 'for a New York Times tower'], 236)
    c.t(L, y, "New York's Appellate Division, June 20, 2002", 96, INK, 650); y += 150
    y = c.said(y, "The plan of June 2000 (ESDC is the State's agency):", '"' + part(3, 'ESDC would condemn', 'lease it to the Times') + '"', 'ESDC would condemn Site 8 South and lease it to the Times', 176) + 40
    c.t(L, y, 'Six owners sued. They lost.', 128, INK, 700); y += 200
    y = c.said(y, 'The court:', '"' + part(7, 'That a private', 'eminent domain') + '"', 'That a private business may obtain substantial benefits', 150) + 20
    foot(c, y, ('The court found that clearing blight was a public purpose. The State must pay owners for', "land it takes. The tenant was a company of the Times and its builder, Forest City Ratner.", 'Source: Matter of West 41st Street Realty v. New York State Urban Development Corp.'), 'CARD.png')
def card2():
    c = Card(); y = c.title(75, [f"The Times's tower: ${LAND / 1e6:.2f} million,", f'then the land for ${OPTION:.0f}'], 236)
    c.t(L, y, 'New York State tax paper on the deal, December 6, 2001', 96, INK, 650); y += 150
    y = c.said(y, 'First, the price of the land for the Times and its builder:', '"' + part(10, 'the transaction price') + '"', '$85,560,000', 128) + 20
    y = c.said(y, f'Then, {YEARS} years later:', '"' + part(12, 'an option to purchase the Land', 'price of $10') + '"', 'a purchase price of $10', 150) + 20
    y = c.said(y, 'And the people who were there:', '"' + part(13, 'the State Parties shall', 'occupants') + '"', 'remove all occupants', 150) + 20
    foot(c, y, ('The $10 is an option in the lease, not a payment made. Any land cost above $85.56 million', 'was to come back as a credit on payments in place of property tax.', 'Source: New York State tax department, advisory opinion TSB-A-01(8)R, pages 3 and 6.'), 'CARD_2.png')
card(); card2()
