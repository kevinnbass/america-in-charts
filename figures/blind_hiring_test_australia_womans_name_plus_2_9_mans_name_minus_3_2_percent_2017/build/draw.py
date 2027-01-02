#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, WOMAN, MAN, CARD2
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, GREY, MARK = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#bdb7aa', '#fbe38a'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s, h=3750): s.i = Image.new('RGB', (W, h), PAPER); s.d = ImageDraw.Draw(s.i); s.h = h
    def t(s, x, y, txt, size, col=INK, wt=400, a='la', k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col, anchor=a); b = s.d.textbbox((x, y), txt, font=f, anchor=a); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= s.h, ('runs out', txt, b); return b
    def head(s, kick, title, sub):
        s.t(L, 95, kick.upper(), 72, MUTE, 600); s.d.rectangle([L, 205, R, 208], fill=LINE); y = 255; z = 250
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in title) > R - L: z -= 2
        for l in title: s.t(L, y, l, z, INK, 650, k='n'); y += int(z * 1.05)
        y += 30
        for l in sub: s.t(L, y, l, 84, INK2); y += 108
        return y
    def marked(s, y, text, mark, size, x0):
        a = text.index(mark); b = a + len(mark); f = font('n', size, 500); g = font('n', size, 700); sp = s.d.textlength(' ', font=f); lines = [[]]; x = x0; p = 0
        for w in text.split(' '):
            hot = a <= p < b; p += len(w) + 1; n = s.d.textlength(w, font=g if hot else f)
            if x + n > R: lines.append([]); x = x0
            lines[-1].append((x, w, n, hot)); x += n + sp
        for l in lines:
            for j, (x, w, n, hot) in enumerate(l):
                if hot: s.d.rectangle([x - 8, y - size * .02, x + n + (sp + 1 if j + 1 < len(l) and l[j + 1][3] else 8), y + size * 1.1], fill=MARK)
            for x, w, n, hot in l: s.d.text((x, y), w, font=g if hot else f, fill=INK)
            y += int(size * 1.28)
        return y
    def foot(s, y, src):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 40
        for l in src: s.t(L, y, l, 70, MUTE); y += 90
        s.i = s.i.crop((0, 0, W, y + 40)); s.h = y + 40
    def save(s, n): assert s.h <= 1.25 * W, s.h; s.i.save(f'{ROOT}/{n}', optimize=True); print(n, s.i.size)
def card1():
    c = Card(); y = c.head('Australia, government hiring test, 2016', ["A woman's name helped.", "A man's name hurt."], ['The government tested hiding names to help women into senior jobs.', 'Change in the chance of making the shortlist, against the same', 'made-up résumé with no name on it'])
    k = 215; z = y + 260 + int(3.2 * k); xs = (L + 760, R - 760); bw = 760
    for x, v, col, who in ((xs[0], WOMAN, GREY, "Woman's name"), (xs[1], MAN, ACCT, "Man's name")):
        e = z - v * k; c.d.rectangle([x - bw / 2, min(z, e), x + bw / 2, max(z, e)], fill=col)
        c.t(x, e - 40 if v > 0 else e + 40, ('+' if v > 0 else '\u2212') + f'{abs(v)}%', 270, INK if v > 0 else ACCT, 700, 'ms' if v > 0 else 'mt')
        c.t(x, z + 50 if v > 0 else z - 50, who, 124, INK if v > 0 else ACCT, 700, 'mt' if v > 0 else 'ms')
    c.d.rectangle([L, z - 5, R, z + 5], fill=INK); c.t(R, z - 30, 'no name', 84, INK2, 600, 'rs')
    c.foot(z + int(3.2 * k) + 380, ['2,108 officials in 14 agencies each picked 5 of 16 résumés. They knew it was a study.', 'Small gaps, both statistically significant. Only the shortlist was tested.', "Source: Department of the Prime Minister and Cabinet, June 2017, page 13."]); c.save('CARD.png')
def card2():
    c = Card(); y = c.head('Australia, government hiring test, 2016', ['Hiding names helped men.', 'The report urged caution.'], []) + 60
    for what, text, mark in CARD2:
        c.t(L, y, what, 96, INK2, 650); y += 150; top = y
        q = '"' + ('... ' if text[0].islower() else '') + text + '"'; y = c.marked(y, q, mark + '"', 138, L + 75); c.d.rectangle([L, top + 8, L + 16, y - 20], fill=ACC); y += 90
    c.foot(y + 10, ['"De-identification" means taking the names off. The views are the authors\'.', 'Source: Department of the Prime Minister and Cabinet, "Going blind to see', 'more clearly", June 2017, pages 13 and 6.']); c.save('CARD_2.png')
card1(); card2()
