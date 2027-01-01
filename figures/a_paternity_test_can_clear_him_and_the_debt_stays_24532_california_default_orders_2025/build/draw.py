#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, STATE, LA, REST, words
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, PALE, MARK, GREY = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#e9b9a5', '#ffe07a', '#bdb7aa'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s): s.h = 3750; s.i = Image.new('RGB', (W, s.h), PAPER); s.d = ImageDraw.Draw(s.i)
    def t(s, x, y, txt, size, col=INK, wt=400, a='la', k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col, anchor=a); b = s.d.textbbox((x, y), txt, font=f, anchor=a); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= s.h, ('runs out', txt, b); return b
    def head(s, kick, title, sub=()):
        s.t(L, 95, kick.upper(), 72, MUTE, 600); s.d.rectangle([L, 205, R, 208], fill=LINE); y = 255; z = 236
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in title) > R - L: z -= 2
        for l in title: s.t(L, y, l, z, INK, 650, k='n'); y += int(z * 1.05)
        y += 30
        for l in sub: s.t(L, y, l, 84, INK2); y += 108
        return y
    def quote(s, y, who, text, mark, size):
        s.t(L + 75, y, who, 88, INK2, 600); top = y; y += 128; a = text.index(mark); b = a + len(mark); f = font('n', size, 500); g = font('n', size, 700); sp = s.d.textlength(' ', font=f); rows = [[]]; x = L + 75; p = 0
        for w in text.split(' '):
            hot = a <= p + (w[0] == '"') < b; p += len(w) + 1; n = s.d.textlength(w, font=g if hot else f)
            if x + n > R: rows.append([]); x = L + 75
            rows[-1].append((x, w, n, hot)); x += n + sp
        for l in rows:
            for j, (x, w, n, hot) in enumerate(l):
                if hot: s.d.rectangle([x - 8, y - size * .02, x + n + (sp + 1 if j + 1 < len(l) and l[j + 1][3] else 8), y + size * 1.08], fill=MARK)
            for x, w, n, hot in l: s.d.text((x, y), w, font=g if hot else f, fill=INK)
            y += int(size * 1.26)
        s.d.rectangle([L, top + 8, L + 16, y - 15], fill=ACC); return y + 50
    def foot(s, y, src, name):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 40
        for l in src: s.t(L, y, l, 70, MUTE); y += 90
        s.i = s.i.crop((0, 0, W, y + 40)); assert s.i.height <= 1.25 * W, s.i.height; s.i.save(f'{ROOT}/{name}', optimize=True); print(name, s.i.size)
def card1():
    c = Card(); y = c.head('Texas Family Code, section 161.005', ['The paternity test clears him.', 'Texas can still collect the old bill.']) + 25
    y = c.quote(y, 'If the test rules him out, the judge ends his fatherhood.', '"' + words('texas', '(i)') + '"', 'enforceable until satisfied', 128)
    k = words('texas', '(k)').split(' the date on which')[0]
    y = c.quote(y, 'If the court then finds the real father, its order', '"' + k + '" that day.', 'may not require the other man to pay', 128) + 25
    c.t(L, y + 300, '65%', 400, ACCT, 700, 'ls')
    for j, l in enumerate(('of take-home pay: the most that federal', 'law lets a court order take for child', 'support more than 12 weeks late')): c.t(L + 960, y + 20 + 108 * j, l, 88, INK2)
    c.foot(y + 400, ['For a man who was misled into signing a paternity form, or was named the father by', 'a court without a test. He has two years from finding out. The 65% is 55% if he supports', 'another spouse or child. Sources: Texas Family Code 161.005 (c) to (k); 15 U.S.C. 1673.'], 'CARD.png')
def card2():
    c = Card(); c.head('California, child support program', ["Nearly half of California's new child", 'support orders came by default'], ['Share of the cases that got a support order in fiscal 2025 where the', 'order came by default, as when a parent never answers the complaint'])
    base, tall = 2830, 1900; g = (R - L) / 3; b = 560
    for i, (lab, (n, d), col, ink) in enumerate((('All of California', STATE, ACCT, ACCT), ('Los Angeles', LA, PALE, INK2), ('All other agencies', REST, PALE, INK2))):
        m = L + g * (i + .5); p = 100 * d / n; h = p / 80 * tall; c.d.rectangle([m - b / 2, base - h, m + b / 2, base], fill=col)
        c.t(m, base - h - 30, f'{p:.0f}%', 250 if i == 0 else 190, ink, 700, 'ms'); c.t(m, base + 35, lab, 88, INK, 600, 'ma'); c.t(m, base + 145, f'{d:,} of {n:,}', 78, INK2, 400, 'ma')
    c.d.rectangle([L, base, R, base + 4], fill=GREY)
    c.foot(3110, ["A default order doesn't show that the man isn't the father. Fiscal 2025 ended", 'September 30, 2025. All other agencies: our subtraction. Source: California', 'Department of Child Support Services, February 2026, table 3.12.'], 'CARD_2.png')
card1(); card2()
