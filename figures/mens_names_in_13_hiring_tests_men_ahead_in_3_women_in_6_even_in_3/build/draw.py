#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, T, states, grants, contracts
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, GREY, MARK = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#bdb7aa', '#ffe066'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s): s.i = Image.new('RGB', (W, 3750), PAPER); s.d = ImageDraw.Draw(s.i)
    def t(s, x, y, txt, size, col=INK, wt=400, a='la', k='i', x1=W - 40):
        while s.d.textlength(txt, font=font(k, size, wt)) > x1 - x and a[0] == 'l': size -= 1
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col, anchor=a); b = s.d.textbbox((x, y), txt, font=f, anchor=a); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= 3750, ('runs out', txt, b); return b
    def title(s, y, lines, z=220):
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in lines) > R - L: z -= 2
        for l in lines: s.t(L, y, l, z, INK, 650, k='n'); y += int(z * 1.05)
        return y
    def foot(s, y, src, n):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 26
        for l in src: s.t(L, y, l, 66, MUTE); y += 80
        i = s.i.crop((0, 0, W, y + 25)); assert i.height <= 1.25 * W, i.height; i.save(f'{ROOT}/{n}', optimize=True); print(n, i.size)
COLS = {'men': (1945, 2235, GREY, INK, 'MEN'), 'neither': (2255, 2545, MARK, INK, 'EVEN'), 'women': (2565, 2865, ACC, PAPER, 'WOMEN')}
def card1():
    c = Card(); y = c.title(50, ['They said men had the edge.', 'Most tests said no.']) + 8
    c.t(L, y, 'Who got the better chance at the job', 84, INK2); y += 118; h = 188
    def line(y, yr, head, sub, hit, strong=False):
        c.d.rectangle([L, y, R, y + 3], fill=INK if strong else LINE)
        c.t(L, y + 92, yr, 84, INK, 700, 'lm'); c.t(430, y + 16, head, 74, INK, 600, x1=1925); c.t(430, y + 101, sub, 66, INK2, x1=1925)
        for k in hit:
            a, b, fill, col, word = COLS[k]; c.d.rounded_rectangle([a, y + 18, b, y + h - 12], 16, fill=fill); c.t((a + b) / 2, y + h / 2 + 3, word, 64, col, 700, 'mm')
    for r in T: line(y, r['year'], f"{r['place']}: {int(r['how_many']):,} {r['what_of']}", r['on_card'], ('men', 'women') if r['better'] == 'split' else (r['better'],)); y += h
    line(y, 'All', '85 tests pooled: 361,645 applications', "Even in men's and mixed jobs, women in women's", ('neither', 'women'), True); y += h
    c.foot(y, ['EVEN: no certain edge. 2010, U.S.: a count of real offers, not equal candidates. 1986 and 1994:', 'years of the tests. Pooled in 2023, some of these included. Not every test ever made.', 'Sources: the 14 studies named on the page.'], 'CARD.png')
def card2():
    c = Card(); y = c.title(75, ['Three rules', 'were harder on men'], 236) + 45; g, o = grants()
    for when, what, big, l1, l2 in (('1981 to 2025', 'Extra proof in court', f'{len(states())} states', 'Their federal appeals courts had backed it: men', 'who sued over their job needed an extra sign of bias.'),
            ('May 2021', 'Aid for restaurants', f'{o} of {g:,}', 'The first grants: one went to a place not owned by', 'women, by veterans or by the "disadvantaged".'),
            ('Budget year 2024', 'Federal contracts', f'${contracts(2024) / 1e9:.1f} billion', 'Held for firms owned by women, in fields', 'where the government found too few of them.')):
        c.d.rectangle([L, y, R, y + 3], fill=LINE); y += 42; c.t(L, y, what, 110, INK, 700); c.t(R, y + 18, when, 84, MUTE, 600, 'ra'); y += 145
        c.t(L, y, big, 300, ACCT, 700); y += 365; c.t(L, y, l1, 92, INK2); y += 118; c.t(L, y, l2, 92, INK2); y += 165
    c.foot(y, ['Ended by the Supreme Court, 9 to 0, June 5, 2025. Its words: courts "held or suggested" it.', 'Restaurants: May 7 to 26. Men who were veterans or minorities could go first, too.', 'Sources: Supreme Court; 28 U.S.C. 41; Small Business Administration; USAspending.'], 'CARD_2.png')
card1(); card2()
