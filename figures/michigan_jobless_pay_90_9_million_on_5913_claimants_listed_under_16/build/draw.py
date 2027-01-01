#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, groups, words, add, YOUNG
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, GREY, MARK = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#bdb7aa', '#fbe27a'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s, h=3750): s.i = Image.new('RGB', (W, h), PAPER); s.d = ImageDraw.Draw(s.i); s.h = h
    def t(s, x, y, txt, size, col=INK, wt=400, a='la', k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col, anchor=a); b = s.d.textbbox((x, y), txt, font=f, anchor=a); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= s.h, ('runs out', txt, b); return b
    def head(s, kick, title, sub):
        s.t(L, 95, kick.upper(), 72, MUTE, 600); s.d.rectangle([L, 205, R, 208], fill=LINE); y = 255; z = 236
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in title) > R - L: z -= 2
        for l in title: s.t(L, y, l, z, INK, 650, k='n'); y += int(z * 1.05)
        y += 30
        for l in sub: s.t(L, y, l, 84, INK2); y += 108
        return y
    def marked(s, y, text, mark, size, x0):
        a = text.index(mark) if mark else 0; b = a + len(mark or ''); f = font('n', size, 500); g = font('n', size, 700); sp = s.d.textlength(' ', font=f); lines = [[]]; x = x0; p = 0
        for w in text.split(' '):
            hot = a <= p < b; p += len(w) + 1; n = s.d.textlength(w, font=g if hot else f)
            if x + n > R: lines.append([]); x = x0
            lines[-1].append((x, w, n, hot)); x += n + sp
        for l in lines:
            for j, (x, w, n, hot) in enumerate(l):
                if hot: s.d.rectangle([x - 8, y - size * .02, x + n + (sp + 1 if j + 1 < len(l) and l[j + 1][3] else 8), y + size * 1.1], fill=MARK)
            for x, w, n, hot in l: s.d.text((x, y), w, font=g if hot else f, fill=INK)
            y += int(size * 1.26)
        return y
    def said(s, y, who, text, mark, size):
        s.t(L, y, who, 92, INK, 650); y += 140; top = y; y = s.marked(y, text, mark, size, L + 75); s.d.rectangle([L, top + 8, L + 16, y - 15], fill=ACC); return y + 50
    def save(s, n, y, src):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 40
        for l in src: s.t(L, y, l, 70, MUTE); y += 90
        assert y + 40 <= 1.25 * W, y; s.i.crop((0, 0, W, y + 40)).save(f'{ROOT}/{n}', optimize=True); print(n, W, y + 40)
NAMES = {'Incarcerated': 'Prisoners', 'Deceased': 'The dead', 'Long-term care facility residents': 'Long-term care residents', 'UIA contractors and LEO employees': "The office's contractors and its department's employees"}
def card1():
    c = Card(); y = c.head('Michigan unemployment pay, January 2020 to October 2022', [f'Michigan paid {add(YOUNG)[1]:,} jobless', 'claimants listed as under 16'], ['Payments that the state auditors flagged as', '"potentially improper", in millions of dollars']) + 75
    g = groups(); top = g[0][2]
    for i, (n, people, usd, _) in enumerate(g):
        hot = i == 0; h = 300 if hot else 140; c.t(L, y, NAMES.get(n, n), 104 if hot else 84, INK if hot else INK2, 700 if hot else 600); y += 140 if hot else 112
        x = L + usd / top * (R - L); c.d.rectangle([L, y, x, y + h], fill=ACCT if hot else GREY); v = f'${usd / 1e6:.1f}' + (' million' if hot else '')
        if hot: c.t(L + 60, y + h / 2, v, 236, PAPER, 700, 'lm')
        elif usd / top > .5: c.t(x - 40, y + h / 2, v, 104, INK, 700, 'rm')
        else: c.t(x + 35, y + h / 2, v, 104, INK, 700, 'lm')
        y += h + (90 if hot else 62)
    c.save('CARD.png', y + 20, ['Ages as listed, not verified. Flagged is not proven: a 15-year-old could have had a', 'real job. Counted by the Michigan Auditor General; the two age groups are our sums.', 'Source: audit 186-0320-22, December 27, 2023, pages 14 to 16.'])
def card2():
    c = Card(); q = lambda n: '"' + words(n) + '"'
    y = c.head("Michigan's Unemployment Insurance Agency (UIA)", ['Michigan warned its staff about', 'age and ran no age analysis'], []) + 20
    y = c.said(y, 'What it told its staff in late 2020, according to the audit', q(2), '16 or younger or 80 or older,', 104)
    y = c.said(y, 'What it told the auditors', q(3), 'did not perform any age-related analyses', 120)
    y = c.said(y, 'What it wrote in September 2024', q(8), None, 120)
    y = c.said(y, 'What the auditors answered in October 2024', q(10), 'misleading', 104)
    c.save('CARD_2.png', y, ['PUA was a federal pandemic program without an age limit. In July 2020 the U.S. Labor', 'Department warned that child labor laws might still rule a minor out.', 'Sources: audit 186-0320-22, page 16; corrective action plan of 2024, PDF page 10.'])
card1(); card2()
