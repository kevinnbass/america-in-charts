#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, SALES, LOSS, FOREIGN, words
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, PALE, GREY, MARK = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#e9b9a5', '#bdb7aa', '#fbe27a'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s, h): s.i = Image.new('RGB', (W, h), PAPER); s.d = ImageDraw.Draw(s.i); s.h = h
    def t(s, x, y, txt, size, col=INK, wt=400, a='la', k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col, anchor=a); b = s.d.textbbox((x, y), txt, font=f, anchor=a); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= s.h, ('runs out', txt, b); return b
    def head(s, kick, title, sub):
        s.t(L, 95, kick.upper(), 72, MUTE, 600); s.d.rectangle([L, 205, R, 208], fill=LINE); y = 255; z = 236
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in title) > R - L: z -= 2
        for l in title: s.t(L, y, l, z, INK, 650, k='n'); y += int(z * 1.05)
        y += 30
        for l in sub: s.t(L, y, l, 84, INK2); y += 108
        return y
    def foot(s, y, src):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 40
        for l in src: s.t(L, y, l, 70, MUTE); y += 90
        s.i = s.i.crop((0, 0, W, y + 40)); s.h = y + 40
    def quote(s, y, text, marks, size):
        """a passage word for word, the key words on yellow"""
        text = '"' + text + '"'; spans = [(text.index(m), text.index(m) + len(m)) for m in marks]; f, g = font('n', size, 500), font('n', size, 700); sp = s.d.textlength(' ', font=f); x0 = L + 75; rows = [[]]; x = x0; p = 0
        for w in text.split(' '):
            hot = any(a <= p < b for a, b in spans); p += len(w) + 1; n = s.d.textlength(w, font=g if hot else f)
            if x + n > R: rows.append([]); x = x0
            rows[-1].append((x, w, n, hot)); x += n + sp
        top = y
        for r in rows:
            for j, (x, w, n, hot) in enumerate(r):
                if hot: s.d.rectangle([x - 8, y - size * .05, x + n + (sp + 1 if j + 1 < len(r) and r[j + 1][3] else 8), y + size * 1.1], fill=MARK)
            for x, w, n, hot in r: s.d.text((x, y), w, font=g if hot else f, fill=INK)
            y += int(size * 1.27)
        s.d.rectangle([L, top + 8, L + 16, y - 15], fill=ACC); return y
    def save(s, n): assert s.h <= 1.25 * W, s.h; s.i.save(f'{ROOT}/{n}', optimize=True); print(n, s.i.size)
def card_1():
    c = Card(3750); c.head('Pfizer, tax year 2019', ['Pfizer sold $20 billion of drugs here.', 'Its taxable income was abroad.'], ['Billions of dollars. Sales are before costs, taxable income is after.', 'The U.S. loss leaves out the foreign companies that Pfizer controls.'])
    zero, unit = 2560, 1290 / 22; g = (R - L) / 3; b = 620
    bars = ((SALES, f'${SALES}B+', INK, GREY, ('Drugs sold', 'in the United States')), (LOSS[2019], f'-${-LOSS[2019]}B', ACCT, ACCT, ('Taxable income', 'in the United States')), (FOREIGN, f'${FOREIGN}B', INK, PALE, ('Income of its', 'foreign companies')))
    for i, (v, num, ink, col, lab) in enumerate(bars):
        m = L + g * (i + .5); v = float(v); y = zero - v * unit
        c.d.rectangle([m - b / 2, min(y, zero), m + b / 2, max(y, zero)], fill=col); c.t(m, min(y, zero) - 45, num.replace('-', '\u2212'), 250 if i == 1 else 200, ink, 700, 'ms')
        for j, l in enumerate(lab): c.t(m, zero + 130 + 102 * j, l, 88, INK, 600 if j == 0 else 400, 'ma')
    c.d.rectangle([L, zero - 3, R, zero + 3], fill=INK2)
    c.foot(2960, ['The $21.28 billion adds four lines of the tax return, one of them a tax adjustment.', 'The report calls it tax avoidance. It names no broken law. Count: Democratic staff,', "Senate Finance Committee, March 2025, from figures that Pfizer supplied."]); c.save('CARD.png')
def card_2():
    c = Card(3750); y = c.head('What two other drug companies told the Senate', ['The drugs were sold here.', 'The patents were owned abroad.'], []) + 30
    c.t(L, y, 'Merck on its cancer drug Keytruda, April 2022', 96, INK, 650); y = c.quote(y + 140, words('merck'), ['its patents have always been owned outside the United States,', 'taxed in jurisdictions outside the United States.'], 108) + 55
    c.t(L, y, 'AbbVie on its arthritis drug Humira, September 2021', 96, INK, 650); y = c.quote(y + 140, words('abbvie_patents') + ' ...', ['holds the patents,', 'for sales of Humira in the United States.', 'legal domicile is Bermuda,'], 108) + 55
    c.t(L, y, 'AbbVie, March 2022', 96, INK, 650); y = c.quote(y + 140, words('abbvie_people').replace('2018 - 2021', '2018 \u2013 2021') + ' ...', ['did not have a requirement for employees in Bermuda'], 108) + 45
    c.foot(y, ["The Senate report on Pfizer doesn't say where Pfizer's patents were.", 'Sources: Senate Finance Committee, reports of July 2022 (page 2)', 'and March 2025 (page 5), quoting letters of the companies.']); c.save('CARD_2.png')
if __name__ == '__main__': card_1(); card_2()
