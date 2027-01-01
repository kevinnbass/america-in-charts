#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, DAYS, NOBODY, SOME, GAP, REST, LOW, HIGH, say, k
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, PALE, GREY, MARK = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#e9b9a5', '#bdb7aa', '#ffe16b'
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
        y += 40
        for l in sub: s.t(L, y, l, 84, INK2); y += 108
        return y
    def passage(s, y, text, marks, size):
        x0, sp = L + 75, s.d.textlength(' ', font=font('n', size, 500)); top = y; hot = [False] * len(text)
        for m in marks: a = text.index(m); hot[a:a + len(m)] = [True] * len(m)
        lines = [[]]; x = x0; p = 0
        for w in text.split(' '):
            h = hot[min(p + len(w) // 2, len(text) - 1)]; p += len(w) + 1; n = s.d.textlength(w, font=font('n', size, 700 if h else 500))
            if x + n > R: lines.append([]); x = x0
            lines[-1].append((x, w, n, h)); x += n + sp
        for l in lines:
            for j, (x, w, n, h) in enumerate(l):
                if h: s.d.rectangle([x - 10, y - size * .02, x + n + (sp + 1 if j + 1 < len(l) and l[j + 1][3] else 10), y + size * 1.1], fill=MARK)
            for x, w, n, h in l: s.d.text((x, y), w, font=font('n', size, 700 if h else 500), fill=INK)
            y += int(size * 1.28)
        s.d.rectangle([L, top + 8, L + 16, y - 20], fill=ACC); return y
    def foot(s, y, src, name):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 40
        for l in src: s.t(L, y, l, 70, MUTE); y += 90
        i = s.i.crop((0, 0, W, y + 40)); assert i.height <= 1.25 * W, i.height; i.save(f'{ROOT}/{name}', optimize=True); print(name, i.size)
def straight(x): return x.replace('\u2019', "'")
def card1():
    c = Card(); y = c.head('Veterans Affairs (VA), one case, March 2018', ['The VA packed the letter,', 'never sent it, then', 'denied the veteran']) + 20
    y = c.passage(y, '"' + straight(say('CASE_LETTER')) + ' ' + straight(say('CASE_UNSENT')) + '"', ['the package was never sent.'], 122) + 15
    f = font('i', 290, 700); m = f'{DAYS} days later'; n = c.d.textlength(m, font=f); x = (W - n) / 2; mid = y + 190
    c.d.rectangle([L, mid - 3, x - 60, mid + 3], fill=GREY); c.d.rectangle([x + n + 60, mid - 3, R, mid + 3], fill=GREY); c.t(W / 2, mid + 104, m, 290, ACCT, 700, 'ms'); y = mid + 205
    y = c.passage(y, '"' + straight(say('CASE_DENIED')) + '"', ["the veteran's claim was prematurely denied"], 122) + 50
    c.foot(y, ["The report couldn't determine what the letter would have changed. It estimates", f'that about {k(GAP)} letter packages of 2018 to 2022 had no evidence of going to', 'everyone intended. Source: VA inspector general, November 14, 2024, pages 7 and 8.'], 'CARD.png')
def card2():
    c = Card(); c.head('Veterans Affairs (VA), 2018 to 2022', ['VA files lacked proof of sending', f'for about {k(GAP)} packages'], ['Letter packages still marked new or draft on November 10, 2022:', 'what the inspector general estimates had become of them'])
    base, tall, top = 2760, 1380, 1400000; g = (R - L) / 3; b = 620
    for i, (v, col, ink, l) in enumerate(((NOBODY, ACCT, ACCT, ('No evidence', 'it was sent to anyone')), (SOME, ACC, ACCT, ('Sent to some,', 'no evidence for the rest')), (REST, GREY, INK2, ('Sent another way,', 'not needed, or deleted')))):
        mid = L + g * (i + .5); h = v / top * tall; c.d.rectangle([mid - b / 2, base - h, mid + b / 2, base], fill=col); c.t(mid, base - h - 32, k(v), 150, ink, 700, 'ms')
        for j, t in enumerate(l): c.t(mid, base + 40 + 98 * j, t, 80, INK, 600 if j == 0 else 400, 'ma')
    x0, x1, y = L + g * .5 - b / 2, L + g * 1.5 + b / 2, base - SOME / top * tall - 240
    c.d.rectangle([x0, y, x1, y + 8], fill=ACCT); c.d.rectangle([x0, y, x0 + 8, y + 50], fill=ACCT); c.d.rectangle([x1 - 8, y, x1, y + 50], fill=ACCT); c.t((x0 + x1) / 2, y - 45, k(GAP), 230, ACCT, 700, 'ms')
    c.d.rectangle([L, base, R, base + 4], fill=GREY)
    c.foot(3060, [f'Estimates from a sample of 96 packages. For the {k(GAP)} the 90% range is', f'{k(LOW)} to {k(HIGH)}. Staff could have mailed some by hand without a record.', 'Source: VA inspector general, November 14, 2024, pages 7 and 13 to 15.'], 'CARD_2.png')
if __name__ == '__main__': card1(); card2()
