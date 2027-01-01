#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, LAWS, GONE, amount, states
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, SOFT, GREY, MARK = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#f1dcd2', '#e6e2d8', '#ffe27a'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s, h=3750): s.i = Image.new('RGB', (W, h), PAPER); s.d = ImageDraw.Draw(s.i); s.h = h
    def t(s, x, y, txt, size, col=INK, wt=400, a='la', k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col, anchor=a); b = s.d.textbbox((x, y), txt, font=f, anchor=a); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= s.h, ('runs out', txt, b); return b
    def head(s, kick, title, sub):
        s.t(L, 95, kick.upper(), 72, MUTE, 600); s.d.rectangle([L, 205, R, 208], fill=LINE); y = 255; z = 236
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in title) > R - L: z -= 2
        for l in title: s.t(L, y, l, z, INK, 650, k='n'); y += int(z * 1.05)
        y += 30
        for l in sub: s.t(L, y, l, 84, INK2); y += 108
        return y
    def words(s, y, text, marks, size, x0, x1=R):
        """a passage word for word; the key words are marked"""
        hot = set()
        for m in marks:
            a = text.index(m); hot |= set(range(a, a + len(m)))
        f, g = font('n', size, 500), font('n', size, 700); sp = s.d.textlength(' ', font=f); lines = [[]]; x = x0; p = 0
        for w in text.split(' '):
            h = p in hot; p += len(w) + 1; n = s.d.textlength(w, font=g if h else f)
            if x + n > x1: lines.append([]); x = x0
            lines[-1].append((x, w, n, h)); x += n + sp
        for l in lines:
            for j, (x, w, n, h) in enumerate(l):
                if h: s.d.rectangle([x - 8, y - size * .02, x + n + (sp + 1 if j + 1 < len(l) and l[j + 1][3] else 8), y + size * 1.08], fill=MARK)
            for x, w, n, h in l: s.d.text((x, y), w, font=g if h else f, fill=INK)
            y += int(size * 1.26)
        return y
    def foot(s, y, src):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 40
        for l in src: s.t(L, y, l, 70, MUTE); y += 90
        s.i = s.i.crop((0, 0, W, y + 40)); s.h = y + 40
    def save(s, n): assert s.h <= 1.25 * W, s.h; s.i.save(f'{ROOT}/{n}', optimize=True); print(n, s.i.size)
def card1():
    c = Card(); n = f'${int(amount()):,}'
    y = c.head('Superior Court of Pennsylvania, May 7, 2012', ['A court ruled a son owed his', "mother's nursing home bill"], []) + 20
    c.t(L - 12, y, n, 560, ACCT, 700); y += 650
    c.t(L, y, 'The appeals court: "Judgment affirmed."', 96, INK2, 600); y += 190
    c.t(L, y, 'The state law behind it, in force on January 1, 2027', 84, INK, 650); y += 135; top = y
    law = next(r for r in LAWS if r['state'] == 'Pennsylvania')['duty_exact_words']
    y = c.words(y, '"' + law.split(', regardless')[0] + ' ..."', ['responsibility to care for and maintain or financially assist an indigent person'], 124, L + 75) + 15
    y = c.words(y, '"(ii) A child of the indigent person."', ['A child'], 124, L + 75)
    c.d.rectangle([L, top + 8, L + 16, y - 15], fill=ACC); y += 60
    c.foot(y, ["Not if the child can't afford it, or was abandoned for ten years as a minor.", 'The home had to prove that the son could pay. Left out after "person":', '"regardless of whether the indigent person is a public charge".', 'Sources: opinion 2012 PA Super 96, pp. 2, 7 and 10; 23 Pa.C.S. 4603(a).']); c.save('CARD.png')
TILE = {'AK': (0, 0), 'ME': (11, 0), 'VT': (10, 1), 'NH': (11, 1), 'WA': (1, 2), 'ID': (2, 2), 'MT': (3, 2), 'ND': (4, 2), 'MN': (5, 2), 'IL': (6, 2), 'WI': (7, 2), 'MI': (8, 2), 'NY': (9, 2), 'RI': (10, 2), 'MA': (11, 2),
        'OR': (1, 3), 'NV': (2, 3), 'WY': (3, 3), 'SD': (4, 3), 'IA': (5, 3), 'IN': (6, 3), 'OH': (7, 3), 'PA': (8, 3), 'NJ': (9, 3), 'CT': (10, 3), 'CA': (1, 4), 'UT': (2, 4), 'CO': (3, 4), 'NE': (4, 4), 'MO': (5, 4), 'KY': (6, 4), 'WV': (7, 4), 'VA': (8, 4), 'MD': (9, 4), 'DE': (10, 4),
        'AZ': (2, 5), 'NM': (3, 5), 'KS': (4, 5), 'AR': (5, 5), 'TN': (6, 5), 'NC': (7, 5), 'SC': (8, 5), 'OK': (4, 6), 'LA': (5, 6), 'MS': (6, 6), 'AL': (7, 6), 'GA': (8, 6), 'HI': (0, 7), 'TX': (4, 7), 'FL': (9, 7)}
CODE = {'California': 'CA', 'Delaware': 'DE', 'Indiana': 'IN', 'Kentucky': 'KY', 'Louisiana': 'LA', 'Massachusetts': 'MA', 'New Jersey': 'NJ', 'North Dakota': 'ND', 'Ohio': 'OH', 'Oregon': 'OR', 'Pennsylvania': 'PA', 'Rhode Island': 'RI', 'South Dakota': 'SD', 'Iowa': 'IA', 'Montana': 'MT', 'North Carolina': 'NC'}
def card2():
    assert len(TILE) == 50 and len(set(TILE.values())) == 50
    c = Card(); on = {CODE[s] for s in states()}; off = {CODE[r['state']]: r['year'] for r in GONE}
    y = c.head('State laws on January 1, 2027', [f'At least {len(on)} states tell grown', 'children to support', 'a needy parent'], ['Each law has its own limits. Most ask if the child can pay.'])
    y += 50; g = (R - L) / 12; b = g - 14
    for s, (i, j) in TILE.items():
        x, t = L + i * g, y + j * g; col, ink = (ACCT, PAPER) if s in on else (SOFT, ACCT) if s in off else (GREY, MUTE)
        c.d.rounded_rectangle([x, t, x + b, t + b], 18, fill=col)
        c.t(x + b / 2, t + b / 2 - (26 if s in off else 0), s, 96 if s in on else 84, ink, 700 if s in on or s in off else 400, 'mm')
        if s in off: c.t(x + b / 2, t + b / 2 + 56, off[s], 56, ink, 600, 'mm')
    y += 8 * g + 30; x = L
    for col, l in ((ACCT, 'Has the law'), (SOFT, 'Repealed it, year'), (GREY, 'Not in this count')):
        c.d.rounded_rectangle([x, y, x + 84, y + 84], 12, fill=col); e = c.t(x + 110, y + 42, l, 80, INK, 600, 'lm'); x = e[2] + 110
    y += 140
    c.foot(y, ['Counted from the text of each law. Gray says nothing about a state: it may have', 'such a law or not. In KY, MA, OH and RI the law is written as a crime.', 'Sources: the 13 state codes and 3 repeal acts, listed on the page.']); c.save('CARD_2.png')
card1(); card2()
