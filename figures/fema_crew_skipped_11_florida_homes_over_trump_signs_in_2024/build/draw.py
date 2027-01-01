#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, words, menu, nums
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, GREY, MARK = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#bdb6a8', '#ffe26b'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s): s.i = Image.new('RGB', (W, 3750), PAPER); s.d = ImageDraw.Draw(s.i)
    def n(s, txt, size, wt=400, k='i'): return s.d.textlength(txt, font=font(k, size, wt))
    def t(s, x, y, txt, size, col=INK, wt=400, k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col); b = s.d.textbbox((x, y), txt, font=f); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= 3750, ('runs out', txt, b)
    def head(s, kicker, lines, z):
        s.t(L, 95, kicker, 76, MUTE, 500); s.d.rectangle([L, 205, R, 208], fill=LINE); y = 235
        while max(s.n(l, z, 650, 'n') for l in lines) > R - L: z -= 2
        for l in lines: s.t(L, y, l, z, INK, 650, 'n'); y += int(z * 1.03)
        return y + 60
    def flow(s, y, text, marks, size, x0, x1=R):
        """the passage word for word; the words in marks stand on yellow"""
        hot = [False] * len(text)
        for m in marks: a = text.index(m); hot[a:a + len(m)] = [True] * len(m)
        sp = s.n(' ', size, 500, 'n'); lines = [[]]; x = x0; p = 0
        for w in text.split(' '):
            h = hot[p]; p += len(w) + 1; n = s.n(w, size, 700 if h else 500, 'n')
            if x + n > x1: lines.append([]); x = x0
            lines[-1].append((x, w, n, h)); x += n + sp
        for l in lines:
            for j, (x, w, n, h) in enumerate(l):
                if h: s.d.rectangle([x - 10, y - size * .07, x + n + (sp + 1 if j + 1 < len(l) and l[j + 1][3] else 10), y + size * 1.05], fill=MARK)
            for x, w, n, h in l: s.d.text((x, y), w, font=font('n', size, 700 if h else 500), fill=INK)
            y += int(size * 1.3)
        return y
    def foot(s, y, lines, name):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 42
        for l in lines: s.t(L, y, l, 70, MUTE); y += 89
        i = s.i.crop((0, 0, W, y + 45)); assert i.height <= 1.25 * W, i.height; i.save(f'{ROOT}/{name}', optimize=True); print(name, i.size)
def card():
    c = Card(); y = c.head('FLORIDA, 2024, AFTER HURRICANE MILTON', ['A FEMA crew skipped 11', 'Florida homes over Trump signs'], 232)
    c.t(L, y, "Homeland Security's inspector general, August 18, 2026, page 9:", 84, INK2); y += 150; top = y
    y = c.flow(y, words('flag_note'), ['\u201cdid not visit due to Trump flag.\u201d'], 190, L + 80)
    c.d.rectangle([L, top + 20, L + 18, y - 20], fill=ACC); y += 60
    n = str(nums('all_named')[0]); w = c.n(n, 640, 700); c.t(L - 10, y - 110, n, 640, ACCT, 700); x = L + w + 90
    c.t(x, y + 95, 'homes skipped by one crew.', 118, INK, 650); c.t(x, y + 240, 'The notes on all 11', 118, INK, 650); c.t(x, y + 385, 'named Donald Trump.', 118, INK, 650); y += 640
    c.foot(y, ["Counted from the crews' notes, and 96% of the records without contact have no note.", "FEMA's head testified in 2024 that 20 homes were skipped and all 20 revisited.", 'Sources: Homeland Security inspector general, OIG-26-21, pages 5, 6, 9; House hearing,', 'November 19, 2024, transcript, pages 17 and 46.'], 'CARD.png')
def card_2():
    c = Card(); y = c.head('FEMA, FLORIDA, 2024, THE 11 HOMES SKIPPED OVER TRUMP SIGNS', ['8 of 11 Trump-sign homes were', 'filed as "Not Able to Access"'], 232)
    c.t(L, y, 'What the crew picked on the form. It had five reasons for no contact,', 84, INK2); c.t(L, y + 108, 'and none of them was politics. The typed notes said Trump.', 84, INK2); y += 300
    full = 2280
    for name, v, _ in menu():
        c.t(L, y, name, 100, INK, 650); y += 138; h = 200
        if v: c.d.rectangle([L, y, L + full * v / 8, y + h], fill=ACCT if v == 8 else GREY)
        else: c.d.rectangle([L, y, L + 5, y + h], fill=GREY)
        c.t(L + full * v / 8 + 45, y + 2, str(v), 160, ACCT if v == 8 else INK, 700); y += h + 62
    c.foot(y + 15, ["FEMA didn't require a note. Another FEMA crew went back to these neighborhoods", "later, by FEMA's internal investigation.", 'Source: Homeland Security, Office of Inspector General, OIG-26-21, pages 4 to 6.'], 'CARD_2.png')
card(); card_2()
