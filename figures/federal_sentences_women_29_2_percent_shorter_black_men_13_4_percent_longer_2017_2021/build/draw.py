#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, A, est
from PIL import Image, ImageChops, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, GREY = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#bdb7aa'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s): s.i = Image.new('RGB', (W, 3750), PAPER); s.d = ImageDraw.Draw(s.i)
    def t(s, x, y, txt, size, col=INK, wt=400, a='la', k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col, anchor=a); b = s.d.textbbox((x, y), txt, font=f, anchor=a); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= 3750, ('runs out', txt, b); return b
    def head(s, kick, title, sub):
        s.t(L, 95, kick.upper(), 72, MUTE, 600); s.d.rectangle([L, 205, R, 208], fill=LINE); y = 255; z = 236
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in title) > R - L: z -= 2
        for l in title: s.t(L, y, l, z, INK, 650, k='n'); y += int(z * 1.05)
        y += 30
        for l in sub: s.t(L, y, l, 84, INK2); y += 108
        return y
    def foot(s, y, src, n):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 40
        for l in src: s.t(L, y, l, 70, MUTE); y += 90
        i = s.i.crop((0, 0, W, y + 40)); assert i.height <= 1.25 * W, i.height; i.save(f'{ROOT}/{n}', optimize=True); print(n, i.size)
def card1():
    c = Card(); y = c.head('United States, federal courts, 2017 to 2021', ['The gap between men and women', 'was over twice the Black-white gap'], ['Difference in the length of sentences, for the same kind of', 'crime and the same kind of record'])
    base, unit, b = 2720, 50, 1020
    for x, g, col, ink, n, lab in ((L + 130, 'women', ACCT, ACCT, 'shorter', ("Women's sentences", "against men's")), (R - 130 - b, 'Black men', GREY, INK, 'longer', ("Black men's sentences", "against white men's"))):
        e = abs(est(A[0], g)); m = x + b / 2; top = base - e * unit
        c.d.rectangle([x, top, x + b, base], fill=col)
        c.t(m, top - 45, f'{e}%', 270, ink, 700, 'ms')
        c.t(m, base - 60 if e * unit < 400 else base - 90, n, 170, '#ffffff' if col == ACCT else INK, 700, 'ms')
        c.t(m, base + 45, lab[0], 112, INK, 700, 'ma'); c.t(m, base + 190, lab[1], 104, INK2, 400, 'ma')
    c.d.rectangle([L, base, R, base + 5], fill=INK)
    c.foot(base + 370, ['Hispanic women got 27.8% longer sentences than white women. The report names no', 'cause. 309,411 people sentenced in fiscal years 2017 to 2021, probation counted as zero.', 'Source: U.S. Sentencing Commission, report of November 2023, table 2.'], 'CARD.png')
def card2():
    c = Card(); y = c.head('U.S. Sentencing Commission, November 2023', ['Finding 5 of 5: women got', '29.2% shorter sentences than men'], ['The last of the key findings in its report on race and sex']) + 40
    p = Image.open(f'{ROOT}/sources/commission_2023_page_5_finding_5.png').convert('RGB'); m = Image.new('RGB', p.size, '#ffffff'); d = ImageDraw.Draw(m)
    for q in ((66, 604, 1318, 676), (66, 688, 668, 760)): d.rectangle(q, fill='#ffe45c')
    p = ImageChops.multiply(p, m); w = R - L; p = p.resize((w, round(p.height * w / p.width)), Image.LANCZOS)
    c.i.paste(p, (L, y)); c.d.rectangle([L, y, L + w, y + p.height], outline=GREY, width=4); y += p.height + 60
    c.foot(y, ['Page 5 of the report, marking added. Finding 1 gives the gaps by race.', 'Source: Demographic Differences in Federal Sentencing, fiscal years 2017 to 2021.'], 'CARD_2.png')
card1(); card2()
