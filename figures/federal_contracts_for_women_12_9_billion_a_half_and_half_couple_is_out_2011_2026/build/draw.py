#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, YEARS, real, total, rows
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, MARK, PALE, GREY = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#ffe27a', '#e9b9a5', '#bdb7aa'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s): s.h = 3750; s.i = Image.new('RGB', (W, s.h), PAPER); s.d = ImageDraw.Draw(s.i)
    def t(s, x, y, txt, size, col=INK, wt=400, a='la', k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col, anchor=a); b = s.d.textbbox((x, y), txt, font=f, anchor=a); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= s.h, ('runs out', txt, b); return b
    def head(s, kick, title, sub):
        s.t(L, 95, kick.upper(), 72, MUTE, 600); s.d.rectangle([L, 205, R, 208], fill=LINE); y = 255; z = 260
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in title) > R - L: z -= 2
        for l in title: s.t(L, y, l, z, INK, 650, k='n'); y += int(z * 1.05)
        y += 40
        for l in sub: s.t(L, y, l, 84, INK2); y += 108
        return y
    def marked(s, y, text, mark, size, x0):
        a = text.index(mark); b = a + len(mark); f = font('n', size, 500); g = font('n', size, 700); sp = s.d.textlength(' ', font=f); lines = [[]]; x = x0; p = 0
        for w in text.split(' '):
            hot = a <= p < b; p += len(w) + 1; n = s.d.textlength(w, font=g if hot else f)
            if x + n > R: lines.append([]); x = x0
            lines[-1].append((x, w, n, hot)); x += n + sp
        for l in lines:
            for j, (x, w, n, hot) in enumerate(l):
                if hot: s.d.rectangle([x - 8, y - size * .02, x + n + (sp + 1 if j + 1 < len(l) and l[j + 1][3] else 8), y + size * 1.1], fill=MARK)
            for x, w, n, hot in l: s.d.text((x, y), w, font=g if hot else f, fill=INK)
            y += int(size * 1.28)
        return y
    def foot(s, y, src):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 40
        for l in src: s.t(L, y, l, 70, MUTE); y += 90
        s.i = s.i.crop((0, 0, W, y + 40)); s.h = y + 40
    def save(s, n): assert s.h <= 1.25 * W, s.h; s.i.save(f'{ROOT}/{n}', optimize=True); print(n, s.i.size)
def card1():
    c = Card(); rule = next(r['words'] for r in rows('passages.tsv') if r['what'] == 'the rule, 2026').split('. ')[0] + '.'
    y = c.head("Federal contracts reserved for women", ['A wife who owned half', "didn't own enough"], []) + 30
    c.t(L, y, "The government's rule, word for word", 92, INK, 650); y += 150; top = y
    y = c.marked(y, '"' + rule + '"', 'at least 51 percent', 150, L + 75); c.d.rectangle([L, top + 8, L + 16, y - 15], fill=ACC); y += 20
    c.t(L + 75, y, 'WOSB is a small business owned by women. Concern means company.', 76, INK2); y += 215
    c.t(L, y, 'Husband and wife, 50 and 50: out', 150, ACCT, 700); y += 250
    c.t(L - 8, y, f'${total() / 1e9:.1f} billion', 330, INK, 700); y += 405
    c.t(L, y, 'in contracts reserved for companies that pass, 2011 to 2026', 92, INK2, 500); y += 185
    c.foot(y, ['In 2026 dollars, fiscal years. The couple can still bid as any small business can.', 'Sources: 13 CFR 127.201(a), 2026; USAspending.gov; Minneapolis Fed price index.']); c.save('CARD.png')
def card2():
    c = Card(); v = {y: real(y) / 1e9 for y in YEARS}
    c.head('Federal contracts reserved for women', [f'Washington reserved ${total() / 1e9:.1f} billion', 'for companies owned by women'], ['Contracts that only small companies at least 51 percent owned by', 'women could get, by fiscal year, in billions of 2026 dollars'])
    x0, base, tall = 290, 2960, 1520; X = lambda i: x0 + i * (R - x0) / len(YEARS); Y = lambda p: base - p / 1.5 * tall; b = (R - x0) / len(YEARS) - 26
    for p in (0, .5, 1, 1.5): c.d.rectangle([x0, Y(p) - 2, R, Y(p) + 1], fill=GREY if p == 0 else LINE); c.t(x0 - 30, Y(p), f'${p:g}' if p != .5 and p != 1.5 else f'${p:.1f}', 78, MUTE, 400, 'rm')
    for i, y in enumerate(YEARS):
        hot = y in (2011, 2026); c.d.rectangle([X(i) + 13, Y(v[y]), X(i) + 13 + b, base], fill=ACCT if y == 2026 else ACC)
        if hot or y in (2016, 2021): c.t(X(i) + 13 + b / 2, base + 35, str(y), 84, INK if hot else MUTE, 700 if hot else 400, 'ma')
    c.t(X(0) + 13, Y(.37), '$31 million', 100, INK, 700, 'ls'); c.t(X(0) + 13, Y(.29), 'in 2011', 84, INK2, 600, 'ls'); assert round(real(2011) / 1e6) == 31
    c.t(R - 13, Y(1.5) - 45, f'${v[2026]:.2f} billion in 2026', 130, ACCT, 700, 'rs')
    c.foot(3160, ['About 0.14 percent of all federal contract dollars in 2026. Late reports can still change it.', 'Sources: USAspending.gov, January 2, 2027; Minneapolis Fed price index.']); c.save('CARD_2.png')
card1(); card2()
