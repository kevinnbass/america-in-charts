#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, EST, OUT, WORDS, TOTAL
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, PALE, GREY, MARK = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#e9b9a5', '#bdb7aa', '#ffe16b'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s, h): s.i = Image.new('RGB', (W, h), PAPER); s.d = ImageDraw.Draw(s.i); s.h = h
    def t(s, x, y, txt, size, col=INK, wt=400, a='la', k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col, anchor=a); b = s.d.textbbox((x, y), txt, font=f, anchor=a); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= s.h, ('runs out', txt, b); return b
    def head(s, kick, title, sub=()):
        s.t(L, 95, kick.upper(), 72, MUTE, 600); s.d.rectangle([L, 205, R, 208], fill=LINE); y = 255; z = 236
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in title) > R - L: z -= 2
        for l in title: s.t(L, y, l, z, INK, 650, k='n'); y += int(z * 1.05)
        y += 30
        for l in sub: s.t(L, y, l, 84, INK2); y += 108
        return y
    def marked(s, y, text, marks, size, x0, x1=R):
        hot = set()
        for m in marks: a = text.index(m); hot |= set(range(a, a + len(m)))
        f = font('n', size, 500); g = font('n', size, 700); sp = s.d.textlength(' ', font=f); lines = [[]]; x = x0; p = 0
        for w in text.split(' '):
            h = (p if w[0] != '(' else p + 1) in hot; p += len(w) + 1; n = s.d.textlength(w, font=g if h else f)
            if x + n > x1: lines.append([]); x = x0
            lines[-1].append((x, w, n, h)); x += n + sp
        for l in lines:
            for j, (x, w, n, h) in enumerate(l):
                if h: s.d.rectangle([x - 8, y - size * .02, x + n + (sp + 1 if j + 1 < len(l) and l[j + 1][3] else 8), y + size * 1.1], fill=MARK)
            for x, w, n, h in l: s.d.text((x, y), w, font=g if h else f, fill=INK)
            y += int(size * 1.28)
        return y
    def foot(s, y, src):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 40
        for l in src: s.t(L, y, l, 70, MUTE); y += 90
        s.i = s.i.crop((0, 0, W, y + 40)); s.h = y + 40
    def save(s, n): assert s.h <= 1.25 * W, s.h; s.i.save(f'{ROOT}/{n}', optimize=True); print(n, s.i.size)
def card():
    c = Card(3750); y = c.head('Medicaid, July 2021 through June 2022', ['Medicaid paid health plans', 'for members who were dead'])
    big = f"${EST['point estimate'][0]:,}"; z = 460
    while c.d.textlength(big, font=font('i', z, 700)) > R - L: z -= 2
    b = c.t(L - 12, y + 10, big, z, ACCT, 700); y = b[3] + 35
    c.t(L, y, 'estimated for one year, by federal auditors', 104, INK2, 600); y += 235
    c.t(L, y, 'The health department\'s inspector general, December 2025:', 84, INK2); y += 140; top = y
    y = c.marked(y, '"' + WORDS['estimate'] + '"', ['$207,501,380', 'payments to MCOs for enrollees whose date of death', 'occurred before the monthly service periods'], 118, L + 75)
    c.d.rectangle([L, top + 8, L + 16, y - 20], fill=ACC); y += 45
    c.foot(y, ['MCOs are the health plans. 35 states, Puerto Rico and Washington, DC. Projected from', '100 payments drawn, 90% range $170.9 to $244.1 million. Money recovered before the', 'auditors asked is not in it. Source: HHS Office of Inspector General, A-04-23-09010.']); c.save('CARD.png')
def card_2():
    n = [int(r['payments']) for r in OUT]; got, later, never, unsure = n; c = Card(3750)
    y = c.head('Medicaid, July 2021 through June 2022', ['Of 100 flagged payments,', '99 were for the dead'], ['Drawn at random from payments that death records had flagged.', 'Each square is the payment for one member and one month.']) + 70
    cell, gap = 138, 20; col = [ACCT] * (later + never) + [PALE] * got + [GREY] * unsure
    for i, k in enumerate(col):
        x, v = L + (i % 10) * (cell + gap), y + (i // 10) * (cell + gap); c.d.rectangle([x, v, x + cell, v + cell], fill=k)
    x = L + 10 * (cell + gap) + 70
    for v, num, words, k in ((y - 20, later + never, ('dead, and the money', 'not recovered when', 'the auditors asked'), ACCT), (y + 690, got, ('dead, and the money', 'already recovered'), INK), (y + 1235, unsure, ('death not confirmed',), MUTE)):
        c.t(x, v, str(num), 250 if num > 1 else 170, k, 700); v += 290 if num > 1 else 205
        for w in words: c.t(x, v, w, 92, INK2, 600); v += 112
    c.foot(y + 10 * (cell + gap) + 90, [f"Drawn from {int(TOTAL['payments_flagged']):,} flagged payments, so this is no error rate for all of Medicaid.", f'Medicaid agencies recovered {["", "one", "two", "three", "four", "five"][later]} of the {later + never} later.', 'Source: HHS Office of Inspector General, A-04-23-09010, December 2025, pp. 5-6.']); c.save('CARD_2.png')
card(); card_2()
