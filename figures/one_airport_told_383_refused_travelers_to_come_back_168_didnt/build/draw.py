#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, N, words
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, MARK = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#ffe45c'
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
    def passage(s, y, text, marks, size, x0, x1=R):
        """word for word; a black box stands where the report has one"""
        hot = [False] * len(text)
        for m in marks: a = text.index(m); hot[a:a + len(m)] = [True] * len(m)
        f, g = font('n', size, 500), font('n', size, 700); sp = s.d.textlength(' ', font=f); rows = [[]]; x = x0; p = 0
        for w in text.split(' '):
            h = hot[p]; end = p + len(w); join = end < len(text) and hot[end]; p = end + 1; n = 150 if w == '\u25a0' else s.d.textlength(w, font=g if h else f)
            if x + n > x1: rows.append([]); x = x0
            rows[-1].append((x, w, n, h, join)); x += n + sp
        for row in rows:
            for j, (x, w, n, h, join) in enumerate(row):
                if h: s.d.rectangle([x - 8, y + size * .02, x + n + (sp + 1 if join and j + 1 < len(row) else 8), y + size * 1.12], fill=MARK)
            for x, w, n, h, join in row:
                if w == '\u25a0': s.d.rectangle([x, y + size * .1, x + n, y + size * 1.02], fill='#000000')
                else: s.d.text((x, y), w, font=g if h else f, fill=INK)
            y += int(size * 1.3)
        return y
    def foot(s, y, src, n):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 40
        for l in src: s.t(L, y, l, 70, MUTE); y += 90
        i = s.i.crop((0, 0, W, y + 40)); assert i.height <= 1.25 * W, i.height; i.save(f'{ROOT}/{n}', optimize=True); print(n, i.size)
def card1():
    c = Card(); m, r = N['missing'], N['released']
    y = c.head('One U.S. airport, fiscal 2021 to 2023', ['Removal by honor system:', f"{m} of {r} didn't come back"], ['Travelers found inadmissible, let out of custody and told', 'to return for their removal flights']) + 60
    b = c.t(L - 10, y + 400, str(m), 540, ACCT, 700, 'ls'); x = b[2] + 90
    c.t(x, y + 118, f'of {r} travelers', 130, INK, 700, 'ls'); c.t(x, y + 260, "didn't return for the flight,", 92, INK2, 600, 'ls'); c.t(x, y + 390, 'and there may be more', 92, INK2, 600, 'ls'); y += 520
    c.t(L + 75, y, "The inspector general's report, June 12, 2024:", 84, INK2); y += 140; top = y
    y = c.passage(y, '"' + words(1) + '"', [f'released at least {r} inadmissible travelers from custody', 'verbally instructed', f'at least {m} inadmissible travelers (44 percent) did not return.'], 118, L + 75)
    c.d.rectangle([L, top + 8, L + 16, y - 20], fill=ACC)
    c.foot(y + 45, ["CBP: Customs. ICE: detention. FY: budget year. The black boxes are the report's.", "Counted from files and emails; 383 and 168 are minimums. The report doesn't say", 'where the 168 went. Source: Homeland Security inspector general, OIG-24-30, p. 3.'], 'CARD.png')
def card2():
    c = Card(); y = c.head('One U.S. airport, fiscal 2021 to 2023', [f"Of {N['missing']} no-shows, {N['no_notice']} still had no", 'notice for immigration court'], ['Travelers told to come back for their removal flights. Files of', 'no-shows, photographed by the inspectors on June 27, 2023']) + 40
    p = Image.open(f'{ROOT}/sources/figure_1_page_6_photograph.jpg').convert('RGB').crop((0, 185, 958, 640)); h = round(p.height * (R - L) / p.width); c.i.paste(p.resize((R - L, h), Image.LANCZOS), (L, y)); y += h + 70
    b = c.t(L - 5, y + 330, str(N['no_notice']), 450, ACCT, 700, 'ls'); x = b[2] + 90
    c.t(x, y + 90, f"of the {N['missing']} had no notice to appear", 104, INK, 700, 'ls'); c.t(x, y + 212, f"in immigration court, even after at least {N['caught_up']}", 92, INK2, 500, 'ls'); c.t(x, y + 325, "notices went out after the inspectors' visit", 92, INK2, 500, 'ls')
    c.foot(y + 420, ['"P2D" means "parole to depart": released until the flight. The report blurred the labels.', 'By March 2025 the inspector general had closed its three recommendations.', 'Sources: Homeland Security inspector general, OIG-24-30, pp. 5 and 6; House hearing', 'of March 11, 2025.'], 'CARD_2.png')
card1(); card2()
