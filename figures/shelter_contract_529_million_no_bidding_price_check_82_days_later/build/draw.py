#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, WORDS, FORE, n, after
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, GREY, MARK = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#bdb7aa', '#ffe27a'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s, h=3750): s.i = Image.new('RGB', (W, h), PAPER); s.d = ImageDraw.Draw(s.i); s.h = h
    def t(s, x, y, txt, size, col=INK, wt=400, a='la', k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col, anchor=a); b = s.d.textbbox((x, y), txt, font=f, anchor=a); assert b[0] >= 40 and b[2] <= R + 6 and b[3] <= s.h, ('runs out', txt, b); return b
    def head(s, kick, title, sub=()):
        s.t(L, 95, kick.upper(), 72, MUTE, 600); s.d.rectangle([L, 205, R, 208], fill=LINE); y = 255; z = 236
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in title) > R - L: z -= 2
        for l in title: s.t(L, y, l, z, INK, 650, k='n'); y += int(z * 1.05)
        y += 30
        for l in sub: s.t(L, y, l, 84, INK2); y += 108
        return y
    def marked(s, y, text, mark, size, x0, x1=R):
        a = text.index(mark); b = a + len(mark); f = font('n', size, 500); g = font('n', size, 700); sp = s.d.textlength(' ', font=f); lines = [[]]; x = x0; p = 0
        for w in text.split(' '):
            hot = a <= p < b; p += len(w) + 1; m = s.d.textlength(w, font=g if hot else f)
            if x + m > x1: lines.append([]); x = x0
            lines[-1].append((x, w, m, hot)); x += m + sp
        for l in lines:
            for j, (x, w, m, hot) in enumerate(l):
                if hot: s.d.rectangle([x - 10, y - size * .06, x + m + (sp + 1 if j + 1 < len(l) and l[j + 1][3] else 10), y + size * 1.06], fill=MARK)
            for x, w, m, hot in l: s.d.text((x, y), w, font=g if hot else f, fill=INK)
            y += int(size * 1.27)
        return y
    def foot(s, y, src):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 40
        for l in src: s.t(L, y, l, 70, MUTE); y += 90
        s.i = s.i.crop((0, 0, W, y + 40)); s.h = y + 40
    def save(s, name): assert s.h <= 1.25 * W, s.h; s.i.save(f'{ROOT}/{name}', optimize=True); print(name, s.i.size)
def card():
    c = Card(); y = c.head('Federal shelter contract, Pecos, Texas, 2021', ['$529 million, no bidding.', 'The written price check', f'came {after("check")} days later.']) + 45
    full = R - L; short = round(full * n('total') / n('contract'))
    c.t(L, y, 'The contract, awarded March 16, 2021', 104, INK, 650); y += 145
    c.d.rectangle([L, y, L + full, y + 290], fill=ACCT); c.t(L + full - 60, y + 145, f'${n("contract") // 10**6} million', 230, PAPER, 700, 'rm'); y += 375
    c.t(L, y, "The agency's own estimate in the price check, June 6, 2021", 96, INK, 650); y += 145
    c.d.rectangle([L, y, L + short, y + 290], fill=GREY); c.t(L + short + 55, y + 145, f'${n("total") / 1e6:.0f} million', 200, INK, 700, 'lm'); y += 400
    top = y; c.t(L + 75, y, 'The inspector general of the health department, 2026:', 84, INK2); y += 125
    y = c.marked(y, '"' + WORDS['card']['exact_words'] + '"', '$245 million, not the $529 million', 116, L + 75); c.d.rectangle([L, top + 8, L + 16, y - 15], fill=ACC); y += 55
    c.foot(y, ['Both for 12 months, options included. "ACF" is the agency, "Endeavors" the contractor.', 'The agency said emergencies cost more. It said an earlier estimate could not be found.', 'Source: HHS Office of Inspector General, audit A-03-22-00353, pages 4, 11-12, 14-18.']); c.save('CARD.png')
def card_2():
    c = Card(); y = c.head('Shelter beds for unaccompanied migrant children', ['Washington saw the shelter', 'shortage coming five months', 'before the contract'], ['Beds it expected to be short in June 2021, by the day of the forecast']) + 50
    x0 = 1010; top = max(int(r['beds_short_in_june_2021']) for r in FORE)
    for r in FORE:
        v = int(r['beds_short_in_june_2021']); x1 = x0 + round((R - 475 - x0) * v / top); c.t(x0 - 45, y + 85, r['label'], 92, INK, 600, 'rm')
        c.d.rectangle([x0, y, x1, y + 170], fill=GREY); c.t(x1 + 40, y + 85, f'{v:,}', 150, INK, 700, 'lm'); y += 225
    y += 15; c.d.rectangle([L, y, R, y + 190], fill=ACCT); c.t(L + 60, y + 95, 'March 16, 2021: $529 million contract, no bidding', 108, PAPER, 700, 'lm'); y += 260
    c.foot(y, ['Beds still missing after all known beds were used. A court order of November 2020', 'was expected to bring more children. The agency cited urgency and the pandemic.', 'Source: HHS Office of Inspector General, audit A-03-22-00353, pages 4, 7 to 10.']); c.save('CARD_2.png')
card(); card_2()
