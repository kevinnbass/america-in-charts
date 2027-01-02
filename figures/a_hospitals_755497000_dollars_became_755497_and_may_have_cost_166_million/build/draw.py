#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/passages.tsv (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, Q, H1R, H1W, H2R, H2W, H2S, d
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, MARK = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#f6cdb8'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s): s.i = Image.new('RGB', (W, 3750), PAPER); s.d = ImageDraw.Draw(s.i)
    def t(s, x, y, txt, size, col=INK, wt=400, k='i', a='la'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col, anchor=a); b = s.d.textbbox((x, y), txt, font=f, anchor=a); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= 3750, ('runs out', txt, b); return b
    def title(s, y, lines, z):
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in lines) > R - L: z -= 2
        for l in lines: s.t(L, y, l, z, INK, 650, 'n'); y += int(z * 1.04)
        return y + 50
    def wrap(s, txt, f, w):
        o = ['']
        for x in txt.split(' '):
            n = (o[-1] + ' ' + x).strip()
            if s.d.textlength(n, font=f) > w and o[-1]: o.append(x)
            else: o[-1] = n
        return o
    def marked(s, y, text, mark, size, x0, x1=R, line=False):
        a = text.index(mark); b = a + len(mark); f = font('n', size, 500); g = font('n', size, 700); sp = s.d.textlength(' ', font=f); rows = [[]]; x = x0; p = 0
        for w in text.split(' '):
            hot = a <= p < b; p += len(w) + 1; n = s.d.textlength(w, font=g if hot else f)
            if x + n > x1: rows.append([]); x = x0
            rows[-1].append((x, w, n, hot)); x += n + sp
        for r in rows:
            h = [q for q in r if q[3]]
            if h:
                s.d.rectangle([h[0][0] - 8, y - size * .02, h[-1][0] + h[-1][2] + 8, y + size * 1.1], fill=MARK)
                if line: s.d.rectangle([h[0][0], y + size * 1.1, h[-1][0] + h[-1][2], y + size * 1.1 + 10], fill=ACCT)
            for x, w, n, hot in r: s.d.text((x, y), w, font=g if hot else f, fill=ACCT if hot else INK)
            y += int(size * 1.34)
        return y
    def foot(s, y, src, n):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 34
        for l in src: s.t(L, y, l, 70, MUTE); y += 88
        i = s.i.crop((0, 0, W, y + 30)); assert i.height <= 1.25 * W, i.height; i.save(f'{ROOT}/{n}', optimize=True); print(n, i.size)
def card1():
    c = Card(); y = c.title(75, ['Three zeros went missing, and', 'it may have cost $166 million'], 236) + 40
    z = 410; f = font('i', z, 750); right, wrong = d(H1R), d(H1W); assert right == wrong + ',000'
    while c.d.textlength(right, font=f) > R - L - 30: z -= 4; f = font('i', z, 750)
    cut = L + c.d.textlength(wrong, font=f); end = cut + c.d.textlength(',000', font=f)
    c.t(L, y, "A hospital's income, January to March 2020", 100, INK, 650); y += 170
    c.d.rectangle([cut + 6, y + z * .1, end + 6, y + z * 1.14], fill=MARK)
    c.d.text((L, y), wrong, font=f, fill=INK); c.d.text((cut, y), ',000', font=f, fill=ACCT); y += int(z * 1.32)
    c.t(L, y, 'As a federal contractor counted it', 100, INK, 650); y += 170
    c.d.text((L, y), wrong, font=f, fill=INK)
    w = c.d.textlength(',', font=f); dw = (end - cut - w) / 3
    for k in range(3):
        x = cut + w + k * dw; box = [x + 14, y + z * .2, x + dw - 14, y + z * .98]
        for e in range(0, int(box[2] - box[0]), 44): c.d.rectangle([box[0] + e, box[1], min(box[0] + e + 24, box[2]), box[1] + 9], fill=ACC); c.d.rectangle([box[0] + e, box[3] - 9, min(box[0] + e + 24, box[2]), box[3]], fill=ACC)
        for e in range(0, int(box[3] - box[1]), 44): c.d.rectangle([box[0], box[1] + e, box[0] + 9, min(box[1] + e + 24, box[3])], fill=ACC); c.d.rectangle([box[2] - 9, box[1] + e, box[2], min(box[1] + e + 24, box[3])], fill=ACC)
    y += int(z * 1.34)
    c.d.rectangle([L, y, R, y + 440], fill=ACCT)
    b = c.t(L + 60, y + 220, '$166 million', 250, PAPER, 750, a='lm')
    for k, l in enumerate(['in COVID relief that the', 'hospital may have been', 'paid too much']): c.t(b[2] + 75, y + 98 + k * 122, l, 92, PAPER, 600, a='lm')
    y += 440 + 60
    c.foot(y, ["The hospital's application had wrong numbers in it. The contractor noticed, corrected", 'the next quarter and used this one. The report calls the $166,030,734 a "potential', 'overpayment". Source: HHS Office of Inspector General, October 29, 2026, page 12.'], 'CARD.png')
def card2():
    c = Card(); y = c.title(75, ['The typo was found and fixed.', 'The agency used it anyway.'], 236) + 40
    z = 410; f = font('i', z, 750); right, wrong = d(H2R), d(H2W); assert right == '$8' + wrong[1:]
    while c.d.textlength(right, font=f) > R - L - 30: z -= 4; f = font('i', z, 750)
    a = L + c.d.textlength('$', font=f); dw = c.d.textlength('8', font=f)
    c.t(L, y, "A second hospital's income in one quarter, as corrected", 100, INK, 650); y += 170
    c.d.rectangle([a - 2, y + z * .1, a + dw + 2, y + z * 1.14], fill=MARK)
    c.d.text((L, y), '$', font=f, fill=INK); c.d.text((a, y), '8', font=f, fill=ACCT); c.d.text((a + dw, y), wrong[1:], font=f, fill=INK); y += int(z * 1.32)
    c.t(L, y, 'The number that the agency used', 100, INK, 650); y += 170
    c.d.text((L, y), '$', font=f, fill=INK); c.d.text((a + dw, y), wrong[1:], font=f, fill=INK)
    box = [a + 10, y + z * .2, a + dw - 10, y + z * .98]
    for e in range(0, int(box[2] - box[0]), 44): c.d.rectangle([box[0] + e, box[1], min(box[0] + e + 24, box[2]), box[1] + 9], fill=ACC); c.d.rectangle([box[0] + e, box[3] - 9, min(box[0] + e + 24, box[2]), box[3]], fill=ACC)
    for e in range(0, int(box[3] - box[1]), 44): c.d.rectangle([box[0], box[1] + e, box[0] + 9, min(box[1] + e + 24, box[3])], fill=ACC); c.d.rectangle([box[2] - 9, box[1] + e, box[2], min(box[1] + e + 24, box[3])], fill=ACC)
    y += int(z * 1.34)
    c.d.rectangle([L, y, R, y + 440], fill=ACCT)
    b = c.t(L + 60, y + 220, f'${H2S / 1e6:.1f} million', 225, PAPER, 750, a='lm')
    for k, l in enumerate(['in COVID relief that the', 'hospital may have been', 'paid too much']): c.t(b[2] + 75, y + 98 + k * 122, l, 92, PAPER, 600, a='lm')
    y += 440 + 60
    c.foot(y, ["The wrong number stood in the hospital's application. A federal contractor called it", 'a typo and corrected it. The report calls the $137,637,092 a "potential overpayment".', 'Source: HHS Office of Inspector General, October 29, 2026, page 12.'], 'CARD_2.png')
card1(); card2()
