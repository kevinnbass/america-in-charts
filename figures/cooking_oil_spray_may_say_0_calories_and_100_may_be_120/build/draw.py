#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from the passages and the count (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, words, sprays, limits, show, SERVING, KCAL
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, MARK, PALE = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#ffe27a', '#cfc9bb'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s): s.i = Image.new('RGB', (W, 3750), PAPER); s.d = ImageDraw.Draw(s.i)
    def t(s, x, y, txt, size, col=INK, wt=400, k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col); b = s.d.textbbox((x, y), txt, font=f); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= 3750, ('runs out', txt, b); return b
    def head(s, kicker, lines, sub, z=236):
        s.t(L, 100, kicker, 72, MUTE, 600); s.d.rectangle([L, 205, R, 208], fill=LINE); y = 235
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in lines) > R - L: z -= 2
        for l in lines: s.t(L, y, l, z, INK, 650, 'n'); y += int(z * 1.02)
        y += 50
        for l in sub: s.t(L, y, l, 88, INK2); y += 112
        return y + 30
    def said(s, y, where, text, mark, size=104):
        top = y; s.t(L + 75, y, where, 76, INK2, 500); y += 112
        a = text.index(mark); b = a + len(mark); f = font('n', size, 500); g = font('n', size, 700); sp = s.d.textlength(' ', font=f); lines = [[]]; x = L + 75; p = 0
        for w in text.split(' '):
            hot = a <= p + (w[0] == '"') < b; p += len(w) + 1; n = s.d.textlength(w, font=g if hot else f)
            if x + n > R: lines.append([]); x = L + 75
            lines[-1].append((x, w, n, hot)); x += n + sp
        for l in lines:
            for j, (x, w, n, hot) in enumerate(l):
                if hot: s.d.rectangle([x - 8, y - size * .02, x + n + (sp + 1 if j + 1 < len(l) and l[j + 1][3] else 8), y + size * 1.08], fill=MARK)
            for x, w, n, hot in l: s.d.text((x, y), w, font=g if hot else f, fill=INK)
            y += int(size * 1.24)
        s.d.rectangle([L, top + 8, L + 16, y - 8], fill=ACC); return y + 42
    def foot(s, y, lines, name):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 32
        for l in lines: s.t(L, y, l, 70, MUTE); y += 88
        i = s.i.crop((0, 0, W, y + 35)); assert i.height <= 1.25 * W, i.height; i.save(f'{ROOT}/{name}', optimize=True); print(name, i.size)
def one():
    c = Card(); y = c.head('U.S. FOOD LABEL RULES, 2026', ['A spray can of pure oil', 'may say 0 calories'], ['One serving is a quarter of a gram, about 1/3 second of spray'])
    three = round(float(sprays()[4][3])); m = 1560
    c.t(L, y, '0', 560, INK, 700); c.t(L, y + 620, 'calories a serving', 96, INK2, 600); c.t(L, y + 735, 'allowed on the label', 96, INK2, 600)
    c.d.rectangle([m - 130, y + 90, m - 126, y + 830], fill=LINE)
    c.t(m, y + 190, 'about', 110, ACCT, 600); c.t(m + 330, y, str(three), 560, ACCT, 700); c.t(m, y + 620, 'calories in a 3-second', 96, INK2, 600); c.t(m, y + 735, 'spray, by arithmetic', 96, INK2, 600); y += 930
    q = lambda k: '"' + words(k) + '"'
    y = c.said(y, 'The size of one serving, table 2, "Fats and Oils"', f'Spray types \u2026 {show(SERVING)} g', f'{show(SERVING)} g')
    y = c.said(y, f'Calories: that serving of oil has {show(SERVING * KCAL)}', q('zero_calories'), 'may be expressed as zero')
    y = c.said(y, f'Fat: that serving of oil has {show(SERVING)} gram', q('zero_fat'), 'shall be expressed as zero.')
    c.foot(y + 10, [f'Our arithmetic: pure oil, {show(KCAL)} calories a gram, nine servings in 3 seconds. USDA lists one', 'spray of a common brand at about 1/3 second. Real cans differ. These limits date', 'from 1993. Source: 21 CFR 101.9 and 101.12, edition of April 1, 2026.'], 'CARD.png')
def two():
    c = Card(); y = c.head('U.S. FOOD LABEL RULES, 2026', ['Food labeled 100 calories', 'can average 120 and pass'], ['The test mixes 12 packages from one batch'])
    y += 35; top = float(limits()[2][1]); full = 2050
    for v, lab, col, tc in ((100, 'printed on the label', PALE, INK), (top, 'highest average that passes', ACC, ACCT)):
        c.t(L, y, lab, 88, INK2, 600); y += 118; n = full * v / top; c.d.rectangle([L, y, L + n, y + 210], fill=col); c.t(L + n + 45, y - 22, f'{v:g}', 210, tc, 700); y += 275
    y += 35
    y = c.said(y, 'The rule of 2026; the 20 percent dates from 1973', '"... misbranded ... if the nutrient content of the composite is greater than 20 percent in excess of the value for that nutrient declared on the label."', 'greater than 20 percent in excess', 99)
    y = c.said(y, 'The FDA in 1993, asked to put a warning about it on the label', '"Such statements on the label informing consumers of the possible variation between labeled and analytical values would cause great confusion with no real benefit."', 'would cause great confusion with no real benefit.', 99)
    c.foot(y + 10, ['A ceiling for one batch, not the usual error. The test\'s own measuring error comes', 'on top. The FDA also wrote that highs and lows tend to balance out over a day.', 'Sources: 21 CFR 101.9(g), April 1, 2026; Federal Register, 1973 and 1993.'], 'CARD_2.png')
one(); two()
