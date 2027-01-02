#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/passages.tsv and sources/table_ES1.tsv (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, words, by_state
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, MARK, GREY = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#fbe38a', '#b9b3a5'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s): s.i = Image.new('RGB', (W, 3750), PAPER); s.d = ImageDraw.Draw(s.i)
    def t(s, x, y, txt, size, col=INK, wt=400, k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col); b = s.d.textbbox((x, y), txt, font=f); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= 3750, ('runs out', txt, b); return b
    def title(s, y, lines, z):
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in lines) > R - L: z -= 2
        for l in lines: s.t(L, y, l, z, INK, 650, 'n'); y += int(z * 1.02)
        return y + 70
    def marked(s, y, text, mark, size, x0, x1=R):
        a = text.index(mark); b = a + len(mark); f = font('n', size, 500); g = font('n', size, 700); sp = s.d.textlength(' ', font=f); lines = [[]]; x = x0; p = 0
        for w in text.split(' '):
            hot = a <= p + (w[0] == '"') < b; p += len(w) + 1; n = s.d.textlength(w, font=g if hot else f)
            if x + n > x1: lines.append([]); x = x0
            lines[-1].append((x, w, n, hot)); x += n + sp
        for l in lines:
            for j, (x, w, n, hot) in enumerate(l):
                if hot: s.d.rectangle([x - 8, y - size * .08, x + n + (sp + 1 if j + 1 < len(l) and l[j + 1][3] else 8), y + size * 1.02], fill=MARK)
            for x, w, n, hot in l: s.d.text((x, y), w, font=g if hot else f, fill=INK)
            y += int(size * 1.26)
        return y
    def said(s, y, text, mark, size):
        top = y; y = s.marked(y, text, mark, size, L + 75); s.d.rectangle([L, top + 8, L + 16, y - 15], fill=ACC); return y + 28
    def foot(s, y, lines, name):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 34
        f = font('i', 70); out = []
        for p in lines:
            out.append('')
            for w in p.split(' '):
                if s.d.textlength(f'{out[-1]} {w}', font=f) > R - L: out.append('')
                out[-1] = f'{out[-1]} {w}'.strip()
        for l in out: s.t(L, y, l, 70, MUTE); y += 86
        i = s.i.crop((0, 0, W, y + 30)); assert i.height <= 1.25 * W, i.height; i.save(f'{ROOT}/{name}', optimize=True); print(name, i.size)
def card():
    c = Card(); y = c.title(75, ['Kodak got fallout maps.', "The bombs' neighbors were", 'told not to worry.'], 250)
    c.t(L, y, '1951: what the government sent to Kodak', 104, INK, 650); y += 150
    y = c.said(y, '"' + words('film_maps_spring') + '"', 'daily maps showing possible contaminated areas', 150) + 15
    m = '4 years later'; f = font('i', 104, 700); n = c.d.textlength(m, font=f); x = (W - n) / 2; c.d.rectangle([L, y + 62, x - 50, y + 66], fill=MUTE); c.d.rectangle([x + n + 50, y + 62, R, y + 66], fill=MUTE); c.t(x, y, m, 104, ACCT, 700); y += 190
    c.t(L, y, '1955: what people near the Nevada test site got', 104, INK, 650); y += 150
    q = words('booklet'); q = q[:q.index('advised.') + 8]
    y = c.said(y, '"' + q + '"', 'Your best action is not to be worried about fall-out.', 150) + 20
    c.foot(y, ['The first maps were for tests in the Pacific, those of the fall for each Nevada test. Kodak wrote in 1951 that much smaller amounts damage film than would harm people.', 'Sources: Atomic Energy Commission, report of January 17, 1952, page 6, and its booklet "Atomic Test Effects in the Nevada Test Site Region", January 1955.'], 'CARD.png')
def card_2():
    c = Card(); rows = by_state(); total = sum(r[1] for r in rows)
    y = c.title(75, [f'Montana has {rows[0][1]} of {total} highest-dose', 'places. The law leaves it out.'], 250) - 20
    for l in ('Places where the average thyroid dose from the Nevada bomb tests', 'is put at 9 rads or more. The national average was about 2.'): c.t(L, y, l, 88, INK2); y += 112
    y += 60; x0, step, h = 900, 116, 250
    for s, n, top, law in rows:
        out = law == 'no'; c.t(L, y + 20, s, 104, INK, 650); c.t(L, y + 142, 'not in the law' if out else ('in the law since 2025' if '2025' in law else 'in the law'), 68, ACCT if out else MUTE, 600 if out else 400)
        c.d.rectangle([x0, y + 30, x0 + n * step, y + 30 + 180], fill=ACC if out else GREY)
        c.t(x0 + n * step + 32, y + 30 + (18 if n > 9 else 32), str(n), 150 if n > 9 else 120, ACCT if out else INK2, 700); y += h + 40
    y += 30
    c.foot(y, ['25 entries in the table; three are parts of two Utah counties. Averages over all ages, estimated with models, iodine-131 only. The five highest: four in Idaho, one in Montana. The law: places for people who lived downwind, Radiation Exposure Compensation Act, as amended July 4, 2025.', 'Sources: National Cancer Institute, 1997, Table ES.1; Public Law 119-21.'], 'CARD_2.png')
card(); card_2()
