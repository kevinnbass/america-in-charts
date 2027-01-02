#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, MEN, WOMEN, SF, LAW, hits
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, MARK = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#f6cdb8'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s): s.i = Image.new('RGB', (W, 3750), PAPER); s.d = ImageDraw.Draw(s.i)
    def t(s, x, y, txt, size, col=INK, wt=400, a='la', k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col, anchor=a); b = s.d.textbbox((x, y), txt, font=f, anchor=a); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= 3750, ('runs out', txt, b); return b
    def title(s, y, lines, z):
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in lines) > R - L: z -= 2
        for l in lines: s.t(L, y, l, z, INK, 650, k='n'); y += int(z * 1.05)
        return y + 35
    def quote(s, y, text, mark, size):
        a = text.index(mark); b = a + len(mark); f, g = font('n', size, 500), font('n', size, 700); sp = s.d.textlength(' ', font=f); lines = [[]]; x = x0 = L + 75; p = 0; top = y
        for w in text.split(' '):
            hot = a <= p < b; p += len(w) + 1; n = s.d.textlength(w, font=g if hot else f)
            if x + n > R: lines.append([]); x = x0
            lines[-1].append((x, w, n, hot)); x += n + sp
        for l in lines:
            for j, (x, w, n, hot) in enumerate(l):
                if hot: s.d.rectangle([x - 8, y, x + n + (sp + 1 if j + 1 < len(l) and l[j + 1][3] else 8), y + size * 1.1], fill=MARK)
            for x, w, n, hot in l: s.d.text((x, y), w, font=g if hot else f, fill=ACCT if hot else INK)
            y += int(size * 1.28)
        s.d.rectangle([L, top + 8, L + 16, y - 15], fill=ACC); return y
    def foot(s, y, lines, name):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 38
        for l in lines: s.t(L, y, l, 70, MUTE); y += 90
        i = s.i.crop((0, 0, W, y + 36)); assert i.height <= 1.25 * W, i.height; i.save(f'{ROOT}/{name}', optimize=True); print(name, i.size)
def card():
    c = Card(); y = c.title(80, ['Overdoses killed more American', 'men and boys than San Francisco', 'has people'], 236)
    c.t(L, y, 'Drug overdose deaths in each year, 1999 to 2024', 88, INK2)
    x0, x1, y0, y1, top = 300, 2790, 2990, 1020, 80000; ys = sorted(MEN)
    X = lambda v: x0 + (v - ys[0]) * (x1 - x0) / (ys[-1] - ys[0]); Y = lambda v: y0 - v * (y0 - y1) / top
    for v in range(0, top + 1, 20000): c.d.rectangle([x0, Y(v) - 2, x1, Y(v) + 1], fill=LINE); c.t(x0 - 28, Y(v), f'{v // 1000}K' if v else '0', 78, MUTE, a='rm')
    m, w = ([(X(q), Y(d[q])) for q in ys] for d in (MEN, WOMEN))
    c.d.polygon([(X(ys[0]), y0)] + m + [(X(ys[-1]), y0)], fill='#f1dcd2'); c.d.line(w, fill=INK2, width=12, joint='curve'); c.d.line(m, fill=ACC, width=26, joint='curve')
    for d, q, r, col in ((MEN, 1999, 32, ACCT), (MEN, 2022, 32, ACCT), (MEN, 2024, 32, ACCT), (WOMEN, 2024, 18, INK2)): c.d.ellipse([X(q) - r, Y(d[q]) - r, X(q) + r, Y(d[q]) + r], fill=col)
    for v in (1999, 2005, 2010, 2015, 2024): e = v in (1999, 2024); c.t(X(v), y0 + 30, str(v), 84, INK if e else MUTE, 700 if e else 400, 'ma')
    c.d.rectangle([x0 + 20, 1080, 1800, 1905], fill=PAPER)
    c.t(x0 + 30, 1100, f'{sum(MEN.values()):,}', 300, ACCT, 700); c.t(x0 + 42, 1455, 'men and boys dead, 1999 to 2024', 92, INK, 650)
    c.t(x0 + 42, 1650, f'{SF[2025]:,}', 128, INK2, 700); c.t(x0 + 42, 1805, 'people living in San Francisco, 2025', 84, INK2, 500)
    c.t(X(2020.2), Y(72500), f'{MEN[2022]:,} in 2022', 88, ACCT, 700, 'rs')
    c.t(X(2016.3), Y(15200), 'women and girls', 84, INK, 650, 'ls'); c.t(X(1999) + 20, Y(MEN[1999]) - 130, f'{MEN[1999]:,}', 88, ACCT, 700, 'ls')
    c.foot(3160, [f'Women and girls: {sum(WOMEN.values()):,} deaths in the same years. Number of deaths, all drugs.', 'In 2025 all overdose deaths together were 69,391. Sources: CDC counts, from NIDA (to', '2023) and NCHS Data Brief 549 (2024); Census Bureau, San Francisco city, July 1, 2025.'], 'CARD.png')
def card_2():
    c = Card(); y = c.title(80, ['The drug treatment law says', '"women" and never says "men"'], 236)
    c.t(L, y, 'The law on federal drug treatment grants to the states', 88, INK2); y += 190
    sec = {r['text']: r for r in LAW}; head = '(b) Allocations regarding women'; assert head in sec, 'heading'
    part = 'treatment services designed for pregnant women and women with dependent children'; assert any(part in t for t in sec)
    c.t(L, y, 'Heading of section 300x-22(b)', 84, INK, 650); y += 125; y = c.quote(y, '"Allocations regarding women"', 'women"', 178) + 75
    c.t(L, y, 'What the states must set money aside for', 84, INK, 650); y += 125; y = c.quote(y, '"' + part + '"', 'pregnant women and women with dependent children"', 150) + 100
    c.d.rectangle([L, y, R, y + 3], fill=LINE); y += 50; c.t(L, y, 'How often the words stand in the rules for the grant', 84, INK, 650); y += 120
    for x, n, txt, col in ((L, hits('woman') + hits('women'), '"woman" or "women"', INK2), (1560, hits('man') + hits('men'), '"man" or "men"', ACCT)): c.t(x, y, str(n), 430, col, 700); c.t(x + 12, y + 490, txt, 100, INK, 650)
    c.foot(y + 690, ['A state can ask for a waiver. The rest of the grant is open to men, too. Our count, without', "the editors' notes. Source: 42 U.S.C. 300x-21 to 300x-35, 2024 edition."], 'CARD_2.png')
card(); card_2()
