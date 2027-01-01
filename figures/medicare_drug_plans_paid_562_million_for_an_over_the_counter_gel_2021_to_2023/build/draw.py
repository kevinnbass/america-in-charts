#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, GEL, WORDS, YEARS, share
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, PALE, GREY, MARK = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#e9b9a5', '#bdb7aa', '#ffe682'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s, h): s.i = Image.new('RGB', (W, h), PAPER); s.d = ImageDraw.Draw(s.i); s.h = h
    def t(s, x, y, txt, size, col=INK, wt=400, a='la', k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col, anchor=a); b = s.d.textbbox((x, y), txt, font=f, anchor=a); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= s.h, ('runs out', txt, b); return b
    def head(s, kick, title, sub):
        s.t(L, 95, kick.upper(), 72, MUTE, 600); s.d.rectangle([L, 205, R, 208], fill=LINE); y = 255; z = 236
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in title) > R - L: z -= 2
        for l in title: s.t(L, y, l, z, INK, 650, k='n'); y += int(z * 1.05)
        y += 30
        for l in sub: s.t(L, y, l, 84, INK2); y += 108
        return y
    def marked(s, y, text, marks, size, x0):
        f, g = font('n', size, 500), font('n', size, 700); sp = s.d.textlength(' ', font=f); spans = [(text.index(m), text.index(m) + len(m)) for m in marks]; lines = [[]]; x = x0; p = 0
        for w in text.split(' '):
            hot = any(a < p + len(w) and p < b for a, b in spans); p += len(w) + 1; n = s.d.textlength(w, font=g if hot else f)
            if x + n > R: lines.append([]); x = x0
            lines[-1].append((x, w, n, hot)); x += n + sp
        for l in lines:
            for j, (x, w, n, hot) in enumerate(l):
                if hot: s.d.rectangle([x - 10, y - size * .02, x + n + (sp + 1 if j + 1 < len(l) and l[j + 1][3] else 10), y + size * 1.1], fill=MARK)
            for x, w, n, hot in l: s.d.text((x, y), w, font=g if hot else f, fill=INK)
            y += int(size * 1.3)
        return y
    def foot(s, y, src):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 40
        for l in src: s.t(L, y, l, 70, MUTE); y += 90
        s.i = s.i.crop((0, 0, W, y + 40)); s.h = y + 40
    def save(s, n): assert s.h <= 1.25 * W, s.h; s.i.save(f'{ROOT}/{n}', optimize=True); print(n, s.i.size)
def card1():
    c = Card(3750)
    y = c.head("Medicare's drug plans, 2021 through 2023", ["Medicare's plans paid", f'${GEL[3] / 1e6:.0f} million in prescriptions', 'for an over-the-counter gel'], ['Generic versions of Voltaren, a gel for arthritis pain. The brand', 'had been sold without a prescription since 2020.'])
    b = c.t(L - 12, y + 330, f'{GEL[2] / 1e6:.1f} million', 340, ACCT, 700, 'ls'); c.t(b[2] + 55, y + 210, 'filled', 104, INK2, 600, 'ls'); c.t(b[2] + 55, y + 330, 'prescriptions', 104, INK2, 600, 'ls')
    y += 465; c.t(L, y, "The health department's inspectors, August 2026:", 96, INK, 650); y += 150; top = y
    y = c.marked(y, '"' + WORDS['the_gel'] + '"', ['$562.1 million', 'almost 16 million', 'more than 1 year after the brand-name drug became available for purchase as an OTC drug.'], 119, L + 75)
    c.d.rectangle([L, top + 8, L + 16, y - 20], fill=ACC)
    c.foot(y + 45, ['OTC: over the counter. PDE: a filled prescription; refills count again. The generics were', 'labeled prescription-only, and the plans followed Medicare\'s own list and guidance.', 'Source: HHS Office of Inspector General, audit OAS-24-02-004, pp. 5-6.']); c.save('CARD.png')
def card2():
    c = Card(3750); c.head("Medicare's drug plans, five drugs", ['Five over-the-counter drugs', f"cost Medicare's plans", f'${YEARS[2023]:.0f} million in 2023'], ['Paid as prescriptions, more than a year after each brand', f'could be bought without one. {share(GEL):.0f}% of the three-year total is one gel.'])
    base, tall = 2870, 1420; g = (R - L) / 3; b = 560
    for i, (y, v) in enumerate(YEARS.items()):
        mid = L + g * (i + .5); last = y == 2023; h = v / 209.14 * tall; c.d.rectangle([mid - b / 2, base - h, mid + b / 2, base], fill=ACCT if last else ACC if y == 2022 else PALE)
        c.t(mid, base - h - 34, f'${v:.0f} million', 124, ACCT if last else INK2, 700, 'ms'); c.t(mid, base + 30, str(y), 96, INK, 700, 'ma')
        if y == 2021: c.t(mid, base + 148, 'not a full year', 78, MUTE, 400, 'ma')
    c.d.rectangle([L, base, R, base + 4], fill=GREY)
    c.foot(3165, ['Dollars of each year. To allow for old stock, the first year after each switch is not counted,', 'so 2021 starts late. The report gives no yearly number for the gel alone.', 'Source: HHS Office of Inspector General, audit OAS-24-02-004, pp. 5-6.']); c.save('CARD_2.png')
card1(); card2()
