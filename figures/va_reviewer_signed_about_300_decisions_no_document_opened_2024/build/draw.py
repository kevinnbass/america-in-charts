#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, words, rnd, DECISIONS, UNOPENED, DRAWN, WRONG, SCORE
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, GREY, MARK = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#d3cdc0', '#ffe066'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s, h=3750): s.i = Image.new('RGB', (W, h), PAPER); s.d = ImageDraw.Draw(s.i); s.h = h
    def t(s, x, y, txt, size, col=INK, wt=400, a='la', k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col, anchor=a); b = s.d.textbbox((x, y), txt, font=f, anchor=a); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= s.h, ('runs out', txt, b); return b
    def head(s, kick, title, sub=()):
        s.t(L, 95, kick.upper(), 72, MUTE, 600); s.d.rectangle([L, 205, R, 208], fill=LINE); y = 255; z = 236
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in title) > R - L: z -= 2
        for l in title: s.t(L, y, l, z, INK, 650, k='n'); y += int(z * 1.05)
        y += 30
        for l in sub: s.t(L, y, l, 84, INK2); y += 108
        return y
    def quote(s, y, text, mark, size):
        """a passage word for word, its key words on yellow"""
        a = text.index(mark); b = a + len(mark); f = font('n', size, 500); g = font('n', size, 700); sp = s.d.textlength(' ', font=f); rows = [[]]; x = x0 = L + 80; p = 0; top = y
        for w in text.split(' '):
            hot = a <= p < b; p += len(w) + 1; n = s.d.textlength(w, font=g if hot else f)
            if x + n > R: rows.append([]); x = x0
            rows[-1].append((x, w, n, hot)); x += n + sp
        for r in rows:
            for j, (x, w, n, hot) in enumerate(r):
                if hot: s.d.rectangle([x - 10, y - size * .03, x + n + (sp + 1 if j + 1 < len(r) and r[j + 1][3] else 10), y + size * 1.08], fill=MARK)
            for x, w, n, hot in r: s.d.text((x, y), w, font=g if hot else f, fill=INK)
            y += int(size * 1.3)
        s.d.rectangle([L, top + 10, L + 18, y - 20], fill=ACC); return y
    def foot(s, y, src):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 40
        for l in src: s.t(L, y, l, 70, MUTE); y += 90
        s.i = s.i.crop((0, 0, W, y + 40)); s.h = y + 40
    def save(s, n): assert s.h <= 1.25 * W, s.h; s.i.save(f'{ROOT}/{n}', optimize=True); print(n, s.i.size)
def card():
    c = Card(); y = c.head('Philadelphia VA office, January to June 2024', ["The VA's last check signed", 'about 300 decisions without', 'opening a document']) + 130
    b = c.t(L - 14, y + 420, f'{UNOPENED}', 560, ACCT, 700, 'ls'); x = b[2] + 90
    c.t(L, y - 110, 'about', 100, ACCT, 600)
    c.t(x, y + 60, 'disability decisions signed,', 112, INK, 650); c.t(x, y + 200, 'no document opened', 112, INK, 650)
    c.t(x, y + 350, f'The same reviewer signed {DECISIONS:,} in all.', 84, INK2)
    y = c.quote(y + 590, '"' + words('about_300') + '"', 'did not open any documents', 176)
    c.t(L + 80, y + 15, "VA inspector general, page 7. VSR: veterans service representative.", 76, INK2)
    c.foot(y + 170, ['Other staff had made the decisions, yes and no. This was the last check before release.', "Documents: those in the veteran's electronic claims folder.", 'Source: VA Office of Inspector General, report 24-03608-203, September 29, 2025.']); c.save('CARD.png')
def card_2():
    c = Card(); y = c.head("The same reviewer's work, graded twice", ['VA scored a reviewer 97%.', 'Auditors faulted 27 of 32 decisions'], ['One senior reviewer of disability decisions in Philadelphia']) + 90
    m = 1560
    c.t(L, y, "The VA's own quality score", 88, INK, 650); c.t(m, y, "The inspector general's sample", 88, INK, 650)
    c.t(L - 10, y + 490, f'{rnd(SCORE)}%', 400, INK, 700, 'ls'); c.t(m - 10, y + 490, f'{WRONG} of {DRAWN}', 340, ACCT, 700, 'ls')
    for i, l in enumerate(('It checked less than 1%', 'of the work')): c.t(L, y + 560 + 108 * i, l, 88, INK2)
    for i, l in enumerate(('drawn at random had', 'at least one mistake')): c.t(m, y + 560 + 108 * i, l, 88, INK2)
    y += 900; n = 8; gap = 36; w = (R - L - gap * (n - 1)) / n; h = 225
    for k in range(int(DRAWN)):
        x0 = L + (k % n) * (w + gap); y0 = y + (k // n) * (h + gap); hit = k < WRONG
        c.d.rounded_rectangle([x0, y0, x0 + w, y0 + h], 18, fill=ACC if hit else GREY)
    y += 4 * (h + gap) + 25
    c.d.rounded_rectangle([L, y + 8, L + 70, y + 78], 10, fill=ACC); c.t(L + 100, y, 'at least one mistake', 78, INK2, 500); c.d.rounded_rectangle([1150, y + 8, 1220, y + 78], 10, fill=GREY); c.t(1250, y, 'no mistake', 78, INK2, 500)
    c.foot(y + 170, ['Score: about 96.9%, fiscal 2023 and 2024. Sample: January to June 2024.', 'The two count differently. Some mistakes were only paperwork, 4 decisions had a wrong', 'payment. Source: VA Office of Inspector General, September 29, 2025, pages 14, 22, 42.']); c.save('CARD_2.png')
card(); card_2()
