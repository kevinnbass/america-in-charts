#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from tables/ and sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, GROUPS, tables, rows
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, GREY, GREEN, GREENT = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#bdb7aa', '#3f7d78', '#1f5551'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s, h): s.i = Image.new('RGB', (W, h), PAPER); s.d = ImageDraw.Draw(s.i); s.h = h
    def t(s, x, y, txt, size, col=INK, wt=400, a='la', k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col, anchor=a); b = s.d.textbbox((x, y), txt, font=f, anchor=a); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= s.h, ('runs out', txt, b); return b
    def head(s, kick, title, sub):
        s.t(L, 80, kick.upper(), 72, MUTE, 600); s.d.rectangle([L, 185, R, 188], fill=LINE); y = 215; z = 236
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in title) > R - L: z -= 2
        for l in title: s.t(L, y, l, z, INK, 650, k='n'); y += int(z * 1.04)
        y += 22
        for l in sub: s.t(L, y, l, 84, INK2); y += 104
        return y
    def foot(s, y, src):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 32
        for l in src: s.t(L, y, l, 66, MUTE); y += 82
        s.i = s.i.crop((0, 0, W, y + 30)); s.h = y + 30
    def save(s, n): assert s.h <= 1.25 * W, s.h; s.i.save(f'{ROOT}/{n}', optimize=True)
V = {r.split('\t')[0]: float(r.split('\t')[1]) for r in tables()['3_every_answer.tsv'].split('\n')[1:] if r}; v = lambda s: next(x for k, x in V.items() if s in k)
C = {r[0]: float(r[1]) for r in rows('papers.tsv')}
def card1():
    c = Card(4300); y = c.head("Cents missing from her dollar when he makes a dollar", ['The pay gap is real, and', "it's widest between moms and dads"], []) + 20
    T = [('Do women earn less?', 'Full time, all year, 2025', v('P-40'), 0), ('For the same job?', "Boston's bus and train drivers", v('Boston'), 0), ('Hour for hour?', 'Full time, all jobs, 2025', v('pay for an hour'), 0), ('Young, no children?', 'Ages 22 to 30, 2025', v('22 to 30'), 0),
         ('Is it discrimination?', 'Left unexplained, 2010', v('same schooling'), 0), ('Without children?', 'Ages 25 to 44, 2025', v('no child, 25'), 2), ('Mothers and fathers?', 'Ages 25 to 44, 2025', v('mothers'), 1)]
    x0, one = 1560, 38
    for q, s, n, k in T:
        c.d.rectangle([L, y, R, y + 2], fill=LINE); mid = y + 150
        c.t(L, mid - 10, q, 116, (INK, ACCT, GREENT)[k], 650, 'ls'); c.t(L, mid + 86, s, 78, MUTE, 400, 'ls')
        c.d.rectangle([x0, mid - 78, x0 + n * one, mid + 78], fill=(GREY, ACC, GREEN)[k]); c.t(x0 + n * one + 30, mid, f'{n:.0f}¢', 150, (INK2, ACCT, GREENT)[k], 700, 'lm'); y += 284
    for q, a in (('Do employers pick the man?', 'No overall edge in 85 tests'), ('Is paying her less legal?', 'Not for equal work: law of 1963')):
        c.d.rectangle([L, y, R, y + 2], fill=LINE); c.t(L, y + 92, q, 92, INK, 650, 'lm'); c.t(R, y + 92, a, 84, INK2, 600, 'rm'); y += 184
    c.foot(y, ['Children: own, under 18, at home. Drivers: 2011 to 2017. Each row is its own comparison.', 'Unexplained: same schooling, experience, kind of job and industry.', 'Sources: Census Bureau; Bolotnyy and Emanuel; Blau and Kahn; Schaerer and others.']); c.save('CARD.png')
def card2():
    c = Card(3750); y = c.head('American wives and husbands, 1978 to 2011', ['After her first child she', 'made less, and he made more'], ['Average pay in a year, dollars of 2011, people without pay included']) + 50
    x0, one, bar = 1150, 1110 / 41000, 230
    for who, k, col, ink in (('Her pay', 'women', ACC, ACCT), ('His pay', 'men', GREEN, GREENT)):
        c.t(L, y + 245, who, 165, INK, 650, 'lm', 'n')
        for lab, p in (('Before', 'before'), ('After', 'after')):
            n = C[f'{k}_{p}']; a = p == 'after'; c.t(x0 - 40, y + bar / 2, lab, 92, INK, 600, 'rm'); c.d.rectangle([x0, y, x0 + n * one, y + bar], fill=col if a else GREY); c.t(x0 + n * one + 36, y + bar / 2, f'${n:,.0f}', 150, ink if a else INK2, 700, 'lm'); y += bar + 30
        y += 100
    c.foot(y, ['Before and after her first child. Couples married when they were asked.', 'Source: Chung, Downs, Sandler and Sienkiewicz, Census Bureau, 2017, table 3.']); c.save('CARD_2.png')
if __name__ == '__main__': card1(); card2()
