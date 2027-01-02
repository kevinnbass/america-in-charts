#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, years, total, status
from PIL import Image, ImageChops, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, GREY, YEL = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#ddd7ca', '#ffe14d'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s): s.i = Image.new('RGB', (W, 3750), PAPER); s.d = ImageDraw.Draw(s.i)
    def t(s, x, y, txt, size, col=INK, wt=400, a='la', k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col, anchor=a); b = s.d.textbbox((x, y), txt, font=f, anchor=a); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= 3750, ('runs out', txt, b); return b
    def head(s, kick, title):
        s.t(L, 85, kick.upper(), 72, MUTE, 600); s.d.rectangle([L, 190, R, 193], fill=LINE); y = 232; z = 236
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in title) > R - L: z -= 2
        for l in title: s.t(L, y, l, z, INK, 650, k='n'); y += int(z * 1.05)
        return y
    def foot(s, y, src, n):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 34
        for l in src: s.t(L, y, l, 68, MUTE); y += 86
        i = s.i.crop((0, 0, W, y + 30)); assert i.height <= 1.25 * W, i.height; i.save(f'{ROOT}/{n}', optimize=True); print(n, i.size)
# The passage is the letter itself, PDF page 56 at 900 dots an inch; its left upper corner is at x 68, y 124 points. One strip: line of print, from x, to x, key words or not
PX, X0, Y0 = 12.5, 68, 124
STRIPS = [(0, 286.6, 433.6, True), (0, 435.2, 541.6, False), (1, 71, 239.4, False), (1, 240.6, 392.6, True)]
def strips():
    p = Image.open(f'{ROOT}/sources/letter_2026_06_25_addendum_page_6_passage.png').convert('L')
    for line, a, b, key in STRIPS:
        top = (141.0, 154.9)[line]; c = p.crop((int((a - X0) * PX), int((top - Y0) * PX), int((b - X0) * PX), int((top + 14.0 - Y0) * PX))).convert('RGB')
        yield ImageChops.multiply(c, Image.new('RGB', c.size, YEL)) if key else c
def card1():
    c = Card(); n, p = total(); y = c.head('New York City, sample of 180 children, 2022 to 2025', ["New York City's schools lost count", 'of therapy owed to disabled children']) + 45
    b = c.t(L - 8, y + 335, '1 in 6', 430, ACCT, 700, 'ls'); x = b[2] + 75
    c.t(x, y + 120, 'therapy sessions in the sample', 88, INK, 650, 'ls'); c.t(x, y + 228, 'has no record. Not even a note that', 88, INK2, 400, 'ls'); c.t(x, y + 336, 'the child or the therapist was absent.', 88, INK2, 400, 'ls')
    y += 425; x0, x1 = 560, R
    for l, v in years():
        c.t(L, y + 72, l, 92, INK, 600, 'lm'); c.d.rectangle([x0, y, x1, y + 144], fill=GREY); xe = x0 + v / 100 * (x1 - x0); c.d.rectangle([x0, y, xe, y + 144], fill=ACCT); c.t(xe + 35, y + 72, f'{v}%', 104, ACCT, 700, 'lm')
        if l == years()[0][0]: c.t(xe + 400, y + 72, 'no record', 84, ACCT, 600, 'lm'); c.t(x1 - 45, y + 72, 'all sessions owed: 100%', 76, INK2, 400, 'rm')
        y += 172
    y += 42; c.t(L, y, 'The schools on the money, in their letter of June 25, 2026:', 92, INK, 650); y += 142
    S = list(strips()); h = S[0].height + 12; c.d.rectangle([L, y, R, y + 4 * h + 90], fill='#ffffff', outline='#cfc9bb', width=4); yy = y + 45
    for s in S: c.i.paste(s, (L + 110, yy)); yy += h
    c.foot(y + 4 * h + 90 + 50, [f'Auditors found no record of {n:,} sessions ({p}%) of speech, physical and occupational', "therapy. A missing record doesn't prove a missed session, and the sample is small.", "The sentence is cut from the schools' letter, its lines set anew. Yellow added.", 'Source: New York City Comptroller, follow-up audit, July 22, 2026, PDF pp. 15, 32, 45, 56.'], 'CARD.png')
def card2():
    c = Card(); y = c.head('New York City, therapy records and Medicaid claims', ["New York's schools agreed to 21 repairs", 'in 2021. Three were finished.']) + 85; m = status(['agreed']); q, g = 215, 32
    for (l, col), k in zip((('fully made', INK), ('made in part', '#a9a294'), ('not implemented', ACC)), m):
        b = c.t(L, y + 130, str(k), 190, ACCT if col == ACC else INK, 700, 'ls'); c.t(b[2] + 40, y + 130, l, 104, INK, 600, 'ls'); y += 185
        for i in range(k):
            x = L + i * (q + g + 25); c.d.rectangle([x, y, x + q, y + q], fill=ACCT if col == ACC and i < 2 else col)
        y += q + 95
    x = L; y -= 62; w = 2 * q + g + 25; c.d.rectangle([x, y, x + w, y + 8], fill=ACCT); y += 45
    c.t(L, y, 'Two of the ten:', 104, ACCT, 700); y += 145
    for l in ('Compare the therapy each child is owed with the sessions on record.', "Follow up with schools and providers that aren't recording sessions."): c.t(L, y, l, 84, INK, 500); y += 118
    c.foot(y + 60, ["Status as the city's auditors give it. The schools say a dashboard compares the two.", "By the schools' letter of 2021, two of the three were already in place. The auditors", 'count 25 repairs as agreed; four of those the schools took "under advisement".', 'Source: New York City Comptroller, audits of July 14, 2021 and July 22, 2026.'], 'CARD_2.png')
if __name__ == '__main__': card1(); card2()
