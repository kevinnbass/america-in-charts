#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, WT, YEARS, ASKED, GAP, DRUGS, TERROR, REST, SEARCH
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, GREY = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#bdb7aa'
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
    def head(s, kick, title, sub, top=232):
        s.t(L, 85, kick.upper(), 72, MUTE, 600); s.d.rectangle([L, 185, R, 188], fill=LINE); y = 225; z = top
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in title) > R - L: z -= 2
        for l in title: s.t(L, y, l, z, INK, 650, k='n'); y += int(z * 1.02)
        y += 45
        for l in sub: s.t(L, y, l, 84, INK2); y += 104
        return y
    def foot(s, y, src):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 30
        for l in src: s.t(L, y, l, 70, MUTE); y += 84
        s.i = s.i.crop((0, 0, W, y + 30))
    def save(s, n): assert s.i.height <= 1.25 * W, s.i.height; s.i.save(f'{ROOT}/{n}', optimize=True); print(n, s.i.size)
def card1():
    c = Card(); y = c.head('United States, 1987 to 2025', ['Judges approved all but', f'{GAP} of {ASKED:,} wiretap', 'requests in 39 years'], ['Wiretap requests that judges approved, by year,', 'federal and state courts'])
    H = 1500; base = y + 60 + H; step = (R - L) / len(YEARS); bw = step * .78; top = max(a for a, _ in WT.values())
    for i, v in enumerate(YEARS):
        x = L + i * step; c.d.rectangle([x, base - WT[v][1] / top * H, x + bw, base], fill=ACC)
        if v in (1987, 1995, 2005, 2015, 2025): c.t(x + bw / 2 if v not in (1987, 2025) else (L if v == 1987 else R - step + bw), base + 30, str(v), 84, MUTE, 400, 'ma' if v not in (1987, 2025) else ('la' if v == 1987 else 'ra'))
    c.d.rectangle([L, base, R, base + 5], fill=INK)
    c.t(L, y + 60, f'{ASKED:,}', 250, ACCT, 700); c.t(L + 8, y + 335, 'requests', 92, INK2, 600)
    c.t(L, y + 500, str(GAP), 330, INK, 700); c.t(L + 8, y + 855, 'not approved', 92, INK2, 600)
    px = L + YEARS.index(2015) * step + bw / 2; c.t(px, base - WT[2015][1] / top * H - 20, f'{WT[2015][1]:,}', 76, ACCT, 700, 'mb')
    c.foot(base + 165, ['Each year as first reported; thousands approved and reported late are not in it.', 'The tables have no line for requests that were dropped. Counted from Table 7 of the', 'Wiretap Reports for 1997, 2007, 2014, 2018 and 2025, Administrative Office of the', 'U.S. Courts.']); c.save('CARD.png')
def card2():
    c = Card(); y = c.head('Federal courts, the year to September 2024', ['Search now, tell later:', f'{DRUGS:,} requests for drugs,', f'{TERROR} for terrorism'], [f'{SEARCH[1]:,} requests to federal judges to search first and give', 'notice later, by the crime named (Patriot Act, section 213)'])
    H = 1340; base = y + 330 + H; g = (R - L) / 3; b = 560
    for i, (n, l, col, ink) in enumerate(((DRUGS, 'Drugs', ACC, ACCT), (TERROR, 'Terrorism', INK, INK), (REST, 'All other crimes', GREY, INK2))):
        m = L + g * (i + .5); h = n / DRUGS * H; c.d.rectangle([m - b / 2, base - h, m + b / 2, base], fill=col); c.t(m, base - h - 30, f'{n:,}', 190, ink, 700, 'mb'); c.t(m, base + 35, l, 92, INK, 600, 'ma')
    c.d.rectangle([L, base, R, base + 5], fill=INK)
    c.foot(base + 190, [f'Judges denied {SEARCH[4]} of the {SEARCH[1]:,}. The section covers any federal crime. The report does', 'not say how many of the searches were in homes. Source: Delayed-Notice Search', 'Warrant Report 2024, Table 2, Administrative Office of the U.S. Courts.']); c.save('CARD_2.png')
card1(); card2()
