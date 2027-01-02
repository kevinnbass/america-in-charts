#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/passages.tsv (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, W as WORDS, COLLECT, CLAIM, SUE
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, MARK, GREY = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#ffe27a', '#bdb7aa'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s): s.i = Image.new('RGB', (W, 3750), PAPER); s.d = ImageDraw.Draw(s.i)
    def t(s, x, y, txt, size, col=INK, wt=400, a='la', k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col, anchor=a); b = s.d.textbbox((x, y), txt, font=f, anchor=a); assert b[0] >= 40 and b[2] <= R + 5 and b[3] <= 3750, ('runs out', txt, b); return b
    def head(s, kick, title):
        s.t(L, 95, kick.upper(), 72, MUTE, 600); s.d.rectangle([L, 205, R, 208], fill=LINE); y = 255; z = 250
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in title) > R - L: z -= 2
        for l in title: s.t(L, y, l, z, INK, 650, k='n'); y += int(z * 1.05)
        return y + 60
    def marked(s, y, text, mark, size, x0):
        a = text.index(mark); b = a + len(mark); f = font('n', size, 500); g = font('n', size, 700); sp = s.d.textlength(' ', font=f); lines = [[]]; x = x0; p = 0
        for w in text.split(' '):
            hot = a <= p + (w[0] == '"') < b; p += len(w) + 1; n = s.d.textlength(w, font=g if hot else f)
            if x + n > R: lines.append([]); x = x0
            lines[-1].append((x, w, n, hot)); x += n + sp
        for l in lines:
            for j, (x, w, n, hot) in enumerate(l):
                if hot: s.d.rectangle([x - 8, y - size * .02, x + n + (sp + 1 if j + 1 < len(l) and l[j + 1][3] else 8), y + size * 1.1], fill=MARK)
            for x, w, n, hot in l: s.d.text((x, y), w, font=g if hot else f, fill=INK)
            y += int(size * 1.26)
        return y
    def said(s, y, who, text, mark, size):
        for l in who: s.t(L, y, l, 92, INK, 650); y += 122
        y += 14; top = y; y = s.marked(y, text, mark, size, L + 75); s.d.rectangle([L, top + 8, L + 16, y - 15], fill=ACC); return y + 100
    def foot(s, y, src, name):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 40
        for l in src: s.t(L, y, l, 70, MUTE); y += 90
        i = s.i.crop((0, 0, W, y + 40)); assert i.height <= 1.25 * W, i.height; i.save(f'{ROOT}/{name}', optimize=True); print(name, i.size)
def card1():
    c = Card(); y = c.head('American federal tax, time limits in years', ['The IRS gets ten years to collect.', 'You get two to sue.']); unit = (R - L) / COLLECT
    for n, what, col, ink in ((COLLECT, 'The IRS, to collect a tax from you', GREY, INK), (CLAIM, 'You, to ask for your own money back', ACC, INK), (SUE, 'You, to sue when the IRS refuses', ACCT, ACCT)):
        c.t(L, y, what, 112, INK, 650); y += 165; c.d.rectangle([L, y, L + n * unit, y + 300], fill=col)
        for k in range(1, n): c.d.rectangle([L + k * unit - 3, y, L + k * unit + 2, y + 300], fill=PAPER)
        if n == COLLECT: c.t(R, y - 62, f'{n} years', 210, ink, 700, 'rs')
        else: c.t(L + n * unit + 55, y + 150, f'{n} years', 210, ink, 700, 'lm')
        y += 300 + 110
    c.foot(y + 20, ['General rules, with exceptions. The ten years run from the day the IRS books the tax,', 'the three from your return (or two from your payment, if later), the two from the day', 'the refusal is mailed. One block is one year.', 'Sources: IRS pages on both limits; 26 U.S. Code 6502, 6511 and 6532. January 1, 2027.'], 'CARD.png')
def card2():
    c = Card(); y = c.head('What an appeal does to the time limits', ["You appeal: the IRS's clock stops.", 'Yours keeps running.'])
    y = c.said(y, ["The IRS on its ten years to collect from you, when", 'you appeal over a refused payment plan'], '"' + WORDS['pause_irs'] + '"', 'suspended throughout the appeal process', 150)
    y = c.said(y, ['The IRS on your two years to sue, when you appeal', 'over a refused refund'], '"' + WORDS['appeal'] + '"', 'does not extend', 150)
    c.foot(y, ['CSED is the IRS\'s name for the last day on which it can collect.', 'A law of December 28, 2026, pauses your two years as well during an appeal made', 'within 30 days, but only for claims that reach the IRS after December 28, 2027.', 'Sources: IRS, Time IRS can collect tax; IRS Form 907, July 2026; H.R. 11373, sec. 2603.'], 'CARD_2.png')
card1(); card2()
