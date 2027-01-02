#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, LINKS, ORDER, best, held, tsv, col
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, GREY = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#8d897f'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s): s.i = Image.new('RGB', (W, 3750), PAPER); s.d = ImageDraw.Draw(s.i); s.boxes = []
    def t(s, x, y, txt, size, col=INK, wt=400, a='la', k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col, anchor=a); b = s.d.textbbox((x, y), txt, font=f, anchor=a)
        assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= 3750, ('runs out', txt, b)
        for q, n in s.boxes: assert b[2] <= q[0] or b[0] >= q[2] or b[3] <= q[1] or b[1] >= q[3], ('covers', txt, n)
        s.boxes.append((b, txt)); return b
    def parts(s, x, y, bits, size):
        for txt, col, wt in bits: x = s.t(x, y, txt, size, col, wt)[2] + 22
    def head(s, kick, title):
        s.t(L, 85, kick.upper(), 72, MUTE, 600); s.d.rectangle([L, 185, R, 188], fill=LINE); y = 225; z = 232
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in title) > R - L: z -= 2
        for l in title: s.t(L, y, l, z, INK, 650, k='n'); y += int(z * 1.02)
        return y + 40
    def foot(s, y, src):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 30
        for l in src: s.t(L, y, l, 70, MUTE); y += 84
        s.i = s.i.crop((0, 0, W, y + 30))
    def save(s, n): assert s.i.height <= 1.25 * W, s.i.height; s.i.save(f'{ROOT}/{n}', optimize=True); print(n, s.i.size)
NAME = {'births': ['More births than deaths'], 'homes': ['Homes raising a child'], 'father': ['Children with no', 'father at home'], 'wife': ['Men 25 to 29 who', 'live with a wife'], 'parents': ['Men 25 to 29 who', 'live with parents'],
        'baby': ['Women 25 to 29 who', 'never gave birth'], 'big': ['Women 40 to 44 with', 'four or more children'], 'never': ['Men 35 to 44 who', 'never married'], 'none40': ['Women 40 to 44 who', 'never gave birth'], 'one': ['Mothers 40 to 44', 'with just one child']}
MEN = 100 * 7158430 / 22728143      # never married at 35 to 44 in 2025: 31.496 percent, which is 31 and not 32
def num(k, v): return f'{v:.1f}m' if k == 'births' else f'{MEN:.0f}%' if (k, v) == ('never', 31.5) else f'{v:.0f}%'
def dot(c, x, y, r, col): c.d.ellipse([x - r, y - r, x + r, y + r], fill=col)
def card1():
    c = Card(); y = c.head('United States, 1957 to 2026', ['America stopped', 'making families'])
    c.parts(L, y, [('Ten links, by the year each was last at its best.', INK2, 400)], 84); y += 108
    c.parts(L, y, [('Orange: kept breaking.', ACCT, 700), ('Grey: held since 1990.', MUTE, 700)], 84); y += 125
    x0, x1 = 1440, 2240; X = lambda a: x0 + (a - 1955) * (x1 - x0) / 71; h = 234; top = y + 90
    for a in (1960, 1990, 2020): c.t(X(a), y, str(a), 72, INK if a == 1990 else MUTE, 700 if a == 1990 else 400, 'ma')
    for a in (1960, 2020): c.d.rectangle([X(a) - 1, top, X(a) + 1, top + 10 * h], fill=LINE)
    c.d.rectangle([X(1990) - 3, top, X(1990) + 3, top + 10 * h], fill='#b9b4a8')
    for i, k in enumerate(ORDER):
        a = top + i * h; s = {q: v for q, v in LINKS[k][3].items() if q >= 1955}; by, bv = best(k); n = max(s); H = held(k); c.d.rectangle([L, a, R, a + 3], fill=LINE)
        Y = lambda v: a + h - 26 - v * (h - 62) / max(s.values())
        c.t(L, a + h / 2, str(by), 112, INK, 700, 'lm')
        nm = NAME[k]; nm = ['More births', 'than deaths'] if k == 'births' else ['Homes raising', 'a child'] if k == 'homes' else nm
        for j, l in enumerate(nm): c.t(470, a + h / 2 + (-44 if j == 0 else 44), l, 84, INK, 600, 'lm')
        pts = [(q, s[q]) for q in sorted(s)]; before = [p for p in pts if p[0] <= by]; mid = [p for p in pts if by <= p[0] <= (1990 if H else n)]; after = [p for p in pts if p[0] >= 1990] if H else []
        for g, colr, wd in ((before, INK, 9), (after, GREY, 15), (mid, ACC, 15)):
            if len(g) > 1: c.d.line([(X(q), Y(v)) for q, v in g], fill=colr, width=wd, joint='curve')
        dot(c, X(by), Y(bv), 21, INK); dot(c, X(n), Y(s[n]), 21, GREY if H else ACC)
        c.t(2478, a + h / 2, num(k, bv), 92, MUTE, 500, 'rm'); c.d.line([(2502, a + h / 2), (2548, a + h / 2)], fill=MUTE, width=6); c.d.polygon([(2544, a + h / 2 - 15), (2568, a + h / 2), (2544, a + h / 2 + 15)], fill=MUTE)
        c.t(R, a + h / 2, num(k, s[n]), 112, INK2 if H else ACCT, 700, 'rm')
    y = top + 10 * h
    c.foot(y, ['Homes raising a child: since 1980, only if the parent is the head of the house.', 'First count of fathers: 1960, of births by age: 1976. Newest: 2024 to 2026.', 'Each line has its own scale, from zero. Source: U.S. Census Bureau.']); c.save('CARD.png')
def card2():
    kids = col('mothers_40_to_44_by_children', 'june_of_year', 'children_a_mother'); c = Card(); y = c.head('United States, then, 1990 and now', ['Families stopped shrinking.', 'They stopped starting.'])
    cx = (1900, 2330, R); y += 5
    def row(name, v, yr, hot):
        nonlocal y
        c.d.rectangle([L, y, R, y + 3], fill=LINE); m = y + 104
        c.t(L, m, name, 84, INK, 500, 'lm')
        for j, (x, q, z) in enumerate(zip(cx, v, yr)): c.t(x, m - 22, q, 104, (ACCT if hot else INK2) if j == 2 else MUTE if j == 0 else INK, 700 if j else 500, 'rm'); c.t(x, m + 58, str(z), 70, MUTE, 400, 'rm')
        y += 208
    def links(ks, hot):
        for k in ks: s = LINKS[k][3]; n = max(s); b, v = best(k); row(ROW[k], (num(k, v), num(k, s[1990]), num(k, s[n])), (b, 1990, n), hot)
    ROW = {'homes': 'Homes raising a child', 'wife': 'Men 25-29 living with a wife', 'parents': 'Men 25-29 living with parents', 'baby': 'Women 25-29 with no birth yet', 'never': 'Men 35-44 who never married', 'big': 'Women 40-44 with 4 or more kids', 'one': 'Mothers 40-44 with just one child', 'father': 'Children with no father at home', 'none40': 'Women 40-44 with no birth'}
    c.parts(L, y, [('Held since 1990', INK2, 700)], 92); y += 125
    row('Children a mother 40-44 has had', [f'{kids[q]:.1f}' for q in (1977, 1990, 2024)], (1977, 1990, 2024), False); links(['big', 'one', 'father', 'none40'], False)
    y += 42; c.parts(L, y, [('Kept breaking', ACCT, 700)], 92); y += 125; links(['homes', 'wife', 'parents', 'baby', 'never'], True)
    c.foot(y, ['First number: the best year of each count. Held: within 3 points of 1990.', 'Women 40-44 with no birth: 14% in 2016, up in every survey since.', 'Source: U.S. Census Bureau.']); c.save('CARD_2.png')
card1(); card2()
