#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, UC, REAL, SENT, WORDS
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, MARK = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#ffe27a'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s): s.i = Image.new('RGB', (W, 3750), PAPER); s.d = ImageDraw.Draw(s.i)
    def t(s, x, y, txt, size, col=INK, wt=400, a='la', k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col, anchor=a); b = s.d.textbbox((x, y), txt, font=f, anchor=a); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= 3750, ('runs out', txt, b); return b
    def head(s, kick, title, sub=()):
        s.t(L, 95, kick.upper(), 72, MUTE, 600); s.d.rectangle([L, 205, R, 208], fill=LINE); y = 255; z = 236
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in title) > R - L: z -= 2
        for l in title: s.t(L, y, l, z, INK, 650, k='n'); y += int(z * 1.05)
        y += 30
        for l in sub: s.t(L, y, l, 84, INK2); y += 108
        return y
    def marked(s, y, text, mark, size, x0):
        """the passage word for word, the key words on yellow"""
        a = text.index(mark); b = a + len(mark); f = font('n', size, 500); g = font('n', size, 700); sp = s.d.textlength(' ', font=f); lines = [[]]; x = x0; p = 0; top = y
        for w in text.split(' '):
            hot = a <= p + (w[0] == '"') < b; p += len(w) + 1; n = s.d.textlength(w, font=g if hot else f)
            if x + n > R: lines.append([]); x = x0
            lines[-1].append((x, w, n, hot)); x += n + sp
        for l in lines:
            for j, (x, w, n, hot) in enumerate(l):
                if hot: s.d.rectangle([x - 8, y - size * .02, x + n + (sp + 1 if j + 1 < len(l) and l[j + 1][3] else 8), y + size * 1.1], fill=MARK)
            for x, w, n, hot in l: s.d.text((x, y), w, font=g if hot else f, fill=INK)
            y += int(size * 1.28)
        s.d.rectangle([L, top + 8, L + 16, y - 15], fill=ACC); return y
    def foot(s, y, src, n):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 40
        for l in src: s.t(L, y, l, 70, MUTE); y += 90
        i = s.i.crop((0, 0, W, y + 40)); assert i.height <= 1.25 * W, i.height; i.save(f'{ROOT}/{n}', optimize=True); print(n, i.size)
def card():
    c = Card(); y = c.head('University of California (UC), school year 2023-24', ['Barred from Pell Grants,', 'undocumented students', 'got $48 million from UC']) + 50
    b = c.t(L - 15, y, f"${UC['2023-24']} million", 400, ACCT, 700); y = b[3] + 50
    c.t(L, y, "of UC's own aid money in one year", 104, INK2, 600); y += 220
    c.t(L, y, "UC's budget, page 144", 84, MUTE, 600); y += 125
    y = c.marked(y, '"' + SENT['2023-24'] + '"', '$48 million in UC-funded need-based financial aid.', 106, L + 75) + 65
    c.t(L, y, 'Page 143, on where its aid money comes from', 84, MUTE, 600); y += 125
    q = WORDS['fund']; e = 'Tuition and fee increases'; q = q[:q.index(e) + len(e)]
    y = c.marked(y, '"' + q + '"', 'revenue from Tuition and fee increases', 106, L + 75) + 60
    c.foot(y, ["Pell Grants are federal. Cal Grants are the state's. AB 540 is a California law of 2001.", "The budget doesn't say how much of the $48 million came from tuition.", 'Source: University of California, 2026-27 Budget Detail, pages 143 and 144.'], 'CARD.png')
def card_2():
    c = Card(); c.head('University of California (UC), 2017-18 to 2023-24', ["UC's aid to undocumented students:", 'about $440 million in seven years'], ["UC's own aid in each school year, in millions of 2023 dollars"])
    y0, y1, ys = 2960, 960, sorted(REAL); step = (R - L) / len(ys); top = 80
    for i, y in enumerate(ys):
        x = L + i * step + 28; x1 = L + (i + 1) * step - 28; h = (y0 - y1) * REAL[y] / top; last = y == ys[-1]
        c.d.rectangle([x, y0 - h, x1, y0], fill=ACC if last else '#e9b9a5'); c.t((x + x1) / 2, y0 - h - 30, f'${REAL[y]:.0f}M', 124, ACCT if last else INK, 700, 'ms'); c.t((x + x1) / 2, y0 + 40, y, 84, INK if last else INK2, 700 if last else 500, 'ma')
    c.d.rectangle([L, y0, R, y0 + 4], fill=INK2)
    c.foot(3160, ["It fell every year after 2019-20. Without the state's Cal Grants. UC prints whole millions.", "Source: UC's budgets for 2020-21 to 2026-27, one school year in each.", 'Our sum and prices: consumer price index, Minneapolis Fed.'], 'CARD_2.png')
card(); card_2()
