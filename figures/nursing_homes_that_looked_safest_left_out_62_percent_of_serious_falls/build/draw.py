#!/usr/bin/env python3
"""Draws CARD.png (serious falls left out, by public fall rate) and CARD_2.png (one home's drug number and a passage of the report) from sources/. Python 3 and Pillow."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, ALL, LEFT, DRUG, group, passage
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, GREY, MARK = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#8d897f', '#ffe27a'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s): s.i = Image.new('RGB', (W, 3750), PAPER); s.d = ImageDraw.Draw(s.i)
    def t(s, x, y, txt, size, col=INK, wt=400, a='la', k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col, anchor=a); b = s.d.textbbox((x, y), txt, font=f, anchor=a); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= 3750, ('runs out', txt, b); return b
    def head(s, kick, title, sub, z=236):
        s.t(L, 85, kick.upper(), 72, MUTE, 600); s.d.rectangle([L, 185, R, 188], fill=LINE); y = 225
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in title) > R - L: z -= 2
        for l in title: s.t(L, y, l, z, INK, 650, k='n'); y += int(z * 1.02)
        y += 50
        for l in sub: s.t(L, y, l, 88, INK2); y += 110
        return y
    def foot(s, y, src):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 32
        for l in src: s.t(L, y, l, 70, MUTE); y += 86
        s.i = s.i.crop((0, 0, W, y + 32))
    def passage(s, x, y, text, mark, size, right):
        words = text.split(' '); q = mark.split(' '); i = next(i for i in range(len(words)) if words[i:i + len(q)] == q); hot = set(range(i, i + len(q)))
        f = font('n', size, 560); sp = s.d.textlength(' ', font=f); rows = [[]]; cx = x
        for i, w in enumerate(words):
            n = s.d.textlength(w, font=f)
            if cx + n > right: rows.append([]); cx = x
            rows[-1].append((i, w, cx, n)); cx += n + sp
        for row in rows:
            for c in row:
                i, w, a, n = c
                if i in hot: s.d.rectangle([a - 10, y - size * .02, a + n + (sp + 10 if i + 1 in hot and c is not row[-1] else 10), y + size * 1.08], fill=MARK)
            for i, w, a, n in row: s.d.text((a, y), w, font=f, fill=INK)
            y += int(size * 1.3)
        return y
    def save(s, n): assert s.i.height <= 1.25 * W, s.i.height; s.i.save(f'{ROOT}/{n}', optimize=True); print(n, s.i.size)
def card1():
    c = Card(); y = c.head('United States, July 2022 to June 2023', ['Nursing homes that', 'looked safest left out', f'{group("public_fall_rate")[0][2]}% of serious falls'], ["Share of residents' serious falls that were missing from", "the nursing homes' own reports"])
    g = group('public_fall_rate'); base = y + 1500; step = (R - L) / 4; bw = step * .8; H = 1210
    for i, (n, _, p) in enumerate(g):
        x = L + i * step + (step - bw) / 2; h = p / g[0][2] * H; c.d.rectangle([x, base - h, x + bw, base], fill=ACC if i == 0 else GREY)
        c.t(x + bw / 2, base - h - 26, f'{p}%', 230 if i == 0 else 170, ACCT if i == 0 else INK2, 700, 'ms')
        lab = n.split(' (')[0].replace(' percent', '%').replace('5% or more', '5% and up'); c.t(x + bw / 2, base + 34, lab, 88, INK, 700 if i in (0, 3) else 500, 'ma')
        if i in (0, 3): c.t(x + bw / 2, base + 142, 'looked safest' if i == 0 else 'looked worst', 80, ACCT if i == 0 else INK2, 600, 'ma')
    c.d.rectangle([L, base, R, base + 5], fill=INK)
    c.t(W / 2, base + 270, "Homes by the fall rate that families saw on Medicare's website", 84, INK2, 500, 'ma')
    c.foot(base + 410, [f'Serious: a major injury and a hospital stay. All homes: {LEFT:,} of {ALL:,} falls left out.', "The report doesn't say why. Medicare patients only; rates of long-term residents.", 'Count and source: HHS Office of Inspector General, September 11, 2025, pages 6 and 10.']); c.save('CARD.png')
def card2():
    a, b = DRUG; c = Card(); y = c.head('One nursing home, inspected 2018 to 2021', ['Staff wrote in schizophrenia,', "and the home's drug number", f'fell to {b}%'], ["The home's reported share of residents on antipsychotic", 'drugs, before and after staff added the diagnoses'])
    y += 30; x0 = L; full = 2050
    for lab, v, col, big, n in (('Before', a, GREY, f'more than {a}%', 150), ('A few years later', b, ACC, f'{b}%', 210)):
        c.t(x0, y, lab, 84, INK2, 500); y += 120; w = full * v / 100; c.d.rectangle([x0, y, x0 + w, y + 230], fill=col); c.t(x0 + w + 40, y + 115, big, n if v == b else 130, ACCT if v == b else INK2, 700, 'lm'); y += 300
    c.d.rectangle([L, y + 10, R, y + 13], fill=LINE); y += 60
    c.t(L, y, 'A director of nursing, to government inspectors:', 88, INK, 650); y += 140
    top = y; y = c.passage(L + 75, y, '"' + passage('diagnoses', 'bad practice') + '"', 'schizophrenia will fix the Quality Measures."', 158, R); c.d.rectangle([L, top + 8, L + 16, y - 25], fill=ACC); y += 40
    c.foot(y, ['Residents with that diagnosis drop out of the number, which counts toward the stars.', "How many really got the drugs isn't given, nor if the director worked there.", 'One of 40 hand-picked inspections. HHS Inspector General, March 16, 2026, page 3.']); c.save('CARD_2.png')
card1(); card2()
