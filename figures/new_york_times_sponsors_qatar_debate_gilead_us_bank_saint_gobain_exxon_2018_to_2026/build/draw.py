#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png (Python 3 and Pillow). The quoted words come from sources/quotations.tsv."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, words
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, MARK = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#f6cdb8'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s): s.i = Image.new('RGB', (W, 3750), PAPER); s.d = ImageDraw.Draw(s.i)
    def t(s, x, y, txt, size, col=INK, wt=400, k='i', hot=False):
        f = font(k, size, wt); b = s.d.textbbox((x, y), txt, font=f); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= 3750, ('runs out', txt, b)
        if hot: s.d.rectangle([x - 12, y - size * .02, b[2] + 12, y + size * 1.22], fill=MARK)
        s.d.text((x, y), txt, font=f, fill=col); return b[2]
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
            for x, w, n, hot in l: s.d.text((x, y), w, font=g if hot else f, fill=ACCT if hot else INK)
            y += int(size * 1.26)
        return y
    def foot(s, y, lines, name):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 34
        for l in lines: s.t(L, y, l, 70, MUTE); y += 90
        i = s.i.crop((0, 0, W, y + 30)); assert i.height <= 1.25 * W, i.height; i.save(f'{ROOT}/{name}', optimize=True); print(name, i.size)
ROWS = [('Qatar Debate', '"The New York Times Debate" at Davos, January 2025', 'The motion: "it is time for the U.S. to step aside"'),
        ('Gilead', "The Times's Well Festival, May 2025", '$202 million kickback settlement, April 2025'),
        ('U.S. Bank', "The Times's DealBook Summit, 2022 to 2026", 'Fined $37.5 million in 2022 for accounts without consent'),
        ('Saint-Gobain', 'A Times dinner on construction, September 2024', 'Its plant in Hoosick Falls: on the EPA\'s toxic site list in 2017'),
        ('Exxon', 'Algae fuel ads in the Times, September 2018', 'Its own presentation, August 2018: "still decades away"')]
def one():
    assert 'it is time for the U.S. to step aside' in words(1) and 'till decades away' in words(26)
    c = Card(); y = c.title(75, ['The New York Times sells its name.', 'Look who bought it.'], 236)
    for who, what, rec in ROWS:
        c.d.rectangle([L, y + 12, L + 16, y + 445], fill=ACC)
        c.t(L + 75, y - 8, who, 150, INK, 650, 'n'); c.t(L + 75, y + 185, what, 92, INK2); c.t(L + 75, y + 322, rec, 92, ACCT, 650, 'i', True); y += 520
    c.foot(y, ['Each sponsor was named in public, and Gilead before its settlement. Sources: The', 'New York Times Company, Kite Insights, U.S. Attorney, Consumer Federation of', 'America, New York State, two House committees, Center for Climate Integrity.'], 'CARD.png')
def two():
    q = words(27); c = Card(); y = c.title(75, ['Exxon ran its ads in the Times', 'for "credibility"'], 236)
    c.t(L, y, "From the award entry for Exxon's 2018 campaign", 96, INK, 650); y += 165; top = y
    y = c.marked(y, '"' + q + '"', 'ensured authenticity, credibility and relevance', 134, L + 75); c.d.rectangle([L, top + 8, L + 16, y - 15], fill=ACC); y += 70
    c.t(L, y, 'The budget', 96, INK, 650); y += 125; c.t(L, y, '$5,000,000', 330, ACCT, 700); y += 420
    c.t(L, y, '"confidential information, if possible, not to be shared"', 100, INK2); y += 190
    c.foot(y, ['NYT is The New York Times. The ads were labeled as paid. The budget covers media', 'and production, not only what the Times got. Source: House Committee on Natural', 'Resources, majority staff report, September 14, 2022, Appendix 3.'], 'CARD_2.png')
one(); two()
