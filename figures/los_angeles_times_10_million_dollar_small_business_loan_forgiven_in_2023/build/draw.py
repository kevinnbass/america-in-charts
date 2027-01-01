#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, LAT, SDUT, MEDIAN, WORDS, amount, loan, day
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, PALE, GREY, MARK = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#e9b9a5', '#bdb7aa', '#ffe16b'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
def us(d): return f'{d:%B} {d.day}, {d.year}'
class Card:
    def __init__(s): s.i = Image.new('RGB', (W, 3750), PAPER); s.d = ImageDraw.Draw(s.i)
    def t(s, x, y, txt, size, col=INK, wt=400, a='la', k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col, anchor=a); b = s.d.textbbox((x, y), txt, font=f, anchor=a); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= 3750, ('runs out', txt, b); return b
    def title(s, y, lines, z):
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in lines) > R - L: z -= 2
        for l in lines: s.t(L, y, l, z, INK, 650, k='n'); y += int(z * 1.05)
        return y
    def marked(s, y, text, marks, size, x0):
        spans = [(text.index(m), text.index(m) + len(m)) for m in marks]; f = font('n', size, 500); g = font('n', size, 700); sp = s.d.textlength(' ', font=f); lines = [[]]; x = x0; p = 0
        for w in text.split(' '):
            hot = any(a <= p < b for a, b in spans); p += len(w) + 1; n = s.d.textlength(w, font=g if hot else f)
            if x + n > R: lines.append([]); x = x0
            lines[-1].append((x, w, n, hot)); x += n + sp
        for l in lines:
            for j, (x, w, n, hot) in enumerate(l):
                if hot: s.d.rectangle([x - 8, y - size * .02, x + n + (sp + 1 if j + 1 < len(l) and l[j + 1][3] else 8), y + size * 1.12], fill=MARK)
            for x, w, n, hot in l: s.d.text((x, y), w, font=g if hot else f, fill=INK)
            y += int(size * 1.28)
        return y
    def foot(s, y, src, n):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 40
        for l in src: s.t(L, y, l, 70, MUTE); y += 90
        i = s.i.crop((0, 0, W, y + 40)); assert i.height <= 1.25 * W, i.height; i.save(f'{ROOT}/{n}', optimize=True); print(n, i.size)
def card1():
    c = Card(); r = loan(LAT); y = c.title(80, ["A billionaire's newspaper was", 'forgiven a $10 million', 'small business loan'], 226) + 60
    c.t(L, y, 'The loan, in the file of the Small Business Administration', 88, INK, 650); y += 150
    top = y; c.t(L + 75, y, r['BorrowerName'], 96, INK, 600); y += 140
    c.t(L + 60, y, f'${amount(LAT):,.0f}', 330, ACCT, 700); y += 400
    for k, v in (('Approved', us(day(r['DateApproved']))), ('Forgiven, with interest', f"${float(r['ForgivenessAmount']):,.0f}, {us(day(r['ForgivenessDate']))}")): c.t(L + 75, y, k, 88, INK2); c.t(R, y, v, 88, INK, 650, 'ra'); y += 128
    c.d.rectangle([L, top + 5, L + 16, y - 15], fill=ACC); y += 65
    c.t(L, y, 'The law of December 27, 2020, on which newspapers could get in', 88, INK, 650); y += 150; top = y
    w = WORDS['law_location']; a, rest = w.split(', or the size standard established by the Administrator for the North American Industry Classification System code applicable to the business concern, '); rest = rest.split(' that is assigned')[0]
    y = c.marked(y, f'"{a}, or the size standard ..., {rest} ..."', ['per physical location', 'majority owned or controlled by a business concern'], 124, L + 75)
    c.d.rectangle([L, top + 5, L + 16, y - 15], fill=ACC); y += 50
    c.foot(y, ['Forbes put the owner at $7.5 billion in April 2021. The law allowed such loans. The file', "doesn't say which rule this one used. The company said it would pay for staff costs.", 'Sources: SBA loan file of September 30, 2024; Public Law 116-260, sec. 317; Forbes.'], 'CARD.png')
def card2():
    c = Card(); y = c.title(80, ["One billionaire's two newspapers", 'were approved for $18.6 million'], 236) + 30
    for l in ('Loans of the Paycheck Protection Program, the pandemic rescue', 'for small businesses, in dollars'): c.t(L, y, l, 84, INK2); y += 108
    base, tall = 2870, 1680; g = (R - L) / 3; b = 480
    for i, (v, top, col, ink, name) in enumerate(((amount(LAT), '$10,000,000', ACCT, ACCT, ('Los Angeles Times', 'March 17, 2021')), (amount(SDUT), '$8,621,197', ACCT, ACCT, ('San Diego Union-Tribune', 'March 28, 2021')), (MEDIAN, '$20,690', GREY, INK, ('The middle loan', 'of all 11.5 million')))):
        mid = L + g * (i + .5); h = float(v) / 1e7 * tall; c.d.rectangle([mid - b / 2, base - h, mid + b / 2, base], fill=col); c.t(mid, base - h - 32, top, 140, ink, 700, 'ms')
        for j, t in enumerate(name): c.t(mid, base + 45 + 100 * j, t, 76, INK if j == 0 else INK2, 650 if j == 0 else 400, 'ma')
    c.d.rectangle([L, base, R, base + 4], fill=INK2)
    c.foot(3190, ['Both loans have a forgiveness payment on record. The limit for one corporate group was', '$20 million. Half of all loans were for $20,690 or less. The owner sold the Union-Tribune', 'in 2023. Counted in all 13 SBA loan files of September 30, 2024.'], 'CARD_2.png')
card1(); card2()
