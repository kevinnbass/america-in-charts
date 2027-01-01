#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, SHARE, IN, LOWER
from PIL import Image, ImageChops, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACCT, PALE, MARK = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#9a3e20', '#f1dcd2', '#ffe14d'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s): s.i = Image.new('RGB', (W, 3750), PAPER); s.d = ImageDraw.Draw(s.i)
    def t(s, x, y, txt, size, col=INK, wt=400, a='la', k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col, anchor=a); b = s.d.textbbox((x, y), txt, font=f, anchor=a); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= 3750, ('runs out', txt, b); return b
    def head(s, kick, title):
        s.t(L, 95, kick.upper(), 72, MUTE, 600); s.d.rectangle([L, 205, R, 208], fill=LINE); y = 255; z = 236
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in title) > R - L: z -= 2
        for l in title: s.t(L, y, l, z, INK, 650, k='n'); y += int(z * 1.05)
        return y + 50
    def foot(s, y, src, name):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 40
        for l in src: s.t(L, y, l, 70, MUTE); y += 90
        i = s.i.crop((0, 0, W, y + 40)); assert i.height <= 1.25 * W, i.height; i.save(f'{ROOT}/{name}', optimize=True); print(name, i.size)
def card1():
    c = Card(); y = c.head("UCLA, College of Letters and Science", ['UCLA rated them the same.', 'Californians got in far less often.'])
    b = c.t(L - 10, y + 330, 'Almost 3\u00d7', 330, ACCT, 700, 'ls')
    for j, l in enumerate(('as likely to get in from', 'another U.S. state as from', 'California, same rating')): c.t(b[2] + 70, y + 130 + 104 * j, l, 86, INK2, 500, 'ls')
    y += 455
    p = Image.open(f'{ROOT}/sources/audit_page_64_passage.png').convert('L').convert('RGB')
    hi = Image.new('RGB', p.size, 'white'); d = ImageDraw.Draw(hi); k = 630 / 72; X = lambda v: (v - 195) * k; Y = lambda v: (v - 314) * k
    # the marked words, in points on page 64 of the report: "almost three times ... received the same rating."
    for x0, x1, top in ((343.5, 491.5, 405.8), (198, 489, 418.8), (198, 253.1, 431.8)): d.rectangle([X(x0) - 10, Y(top + 1.6), X(x1) + 10, Y(top + 14.6)], fill=MARK)
    p = ImageChops.multiply(p, hi); c.d.rectangle([L - 62, y - 12, R + 62, y + p.height + 44], fill='#ffffff', outline='#bdb7aa', width=4); c.i.paste(p, (L, y + 22)); y += p.height + 90
    c.foot(y, ['The passage: California State Auditor, Report 2019-113, September 22, 2020, page 64.', 'Its review covers admissions for 2017-18 to 2019-20. One college and one rating;', 'the report prints neither of the two rates.'], 'CARD.png')
def card2():
    c = Card(); y = c.head('UCLA, College of Letters and Science, 2019-20', ['UCLA turned down people it', f'recommended and took {LOWER:,} rated lower'])
    full = R - L; one = full * SHARE / 100 / IN
    y += 40; c.t(L, y, 'Rated "Recommend for Admission" by UCLA\'s own readers', 92, INK, 650); y += 150
    a = full * SHARE / 100; c.d.rectangle([L, y, R, y + 400], fill=PALE); c.d.rectangle([L, y, L + a, y + 400], fill=ACCT)
    c.t(L + a / 2, y + 200, f'{SHARE}%', 190, '#ffffff', 700, 'mm'); c.t(L + a + (full - a) / 2, y + 200, f'{100 - SHARE}% not admitted', 190, INK2, 700, 'mm')
    y += 440; c.t(L, y, f'about {IN:,} admitted', 92, ACCT, 650); y += 290
    c.t(L, y, 'Rated lower than that', 92, INK, 650); y += 150
    w = one * LOWER; c.d.rectangle([L, y, L + w, y + 400], fill=ACCT); c.t(L + w + 60, y + 165, f'more than {LOWER:,}', 190, ACCT, 700, 'lm'); c.t(L + w + 64, y + 315, 'admitted all the same', 92, INK2, 500, 'lm')
    y += 520
    c.foot(y, ['All applicants to the college, from California and elsewhere. Some of those rated', 'lower were athletes. How many people were rated lower is not printed. Bars to one scale.', 'Source: California State Auditor, Report 2019-113, September 22, 2020, pages 31-32.'], 'CARD_2.png')
card1(); card2()
