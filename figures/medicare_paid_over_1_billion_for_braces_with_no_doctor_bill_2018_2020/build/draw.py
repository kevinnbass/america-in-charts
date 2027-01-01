#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, YEARS, got
from PIL import Image, ImageChops, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, GREY, YELLOW = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#bdb7aa', '#ffe45c'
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
    def foot(s, y, src):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 40
        for l in src: s.t(L, y, l, 70, MUTE); y += 90
        s.i = s.i.crop((0, 0, W, y + 40)); s.h = y + 40
    def save(s, n): assert s.h <= 1.25 * W, s.h; s.i.save(f'{ROOT}/{n}', optimize=True); print(n, s.i.size)
# the key words on page 8 of the audit, in points of the page: left, top, right, bottom of each marked stretch
MARKS = [(207, 218.6, 308.6, 232.6), (122.6, 277.2, 328.4, 291.2), (70.6, 291.9, 281.8, 305.9)]
def passage(c, y):
    """the paragraph as it stands on page 8, its key words marked"""
    p = Image.open(f'{ROOT}/sources/page_8_paragraph.png').convert('RGB'); k = 640 / 72; m = Image.new('RGB', p.size, 'white'); d = ImageDraw.Draw(m)
    for a, t, b, u in MARKS: d.rectangle([(a - 69.975) * k, (t - 203.06) * k, (b - 69.975) * k, (u - 203.06) * k], fill=YELLOW)
    c.d.rectangle([L, y, R, y + p.height + 110], fill='white', outline=GREY, width=4); c.i.paste(ImageChops.multiply(p, m), (L + 103, y + 62)); return y + p.height + 110
def card():
    c = Card(3900); y = c.head('Medicare, 2018 to 2020', ['Medicare paid for braces with', 'no bill from the doctor'])
    assert got('finding', r'paid (more than \$1 billion)') == 'more than $1 billion'
    c.t(L - 10, y + 345, '$1 billion+', 430, ACCT, 700, 'ls')
    for i, l in enumerate(('paid on orders from doctors who had sent Medicare no bill', 'for that patient, that day or in the 12 months before')): c.t(L, y + 500 + i * 108, l, 92, INK2, 500, 'ls')
    y = passage(c, y + 675) + 45
    c.foot(y, ['"Doctor" includes nurse practitioners and others who may order. OTS: ready-made.', "A missing bill doesn't prove a missing visit. Stolen numbers weren't ruled out.", 'Source: HHS Office of Inspector General, A-09-21-03019, May 24, 2024, page 8.']); c.save('CARD.png')
def card_2():
    c = Card(3900); c.head('Medicare, 2014 to 2020', ["Medicare's spending on ready-made", 'braces quadrupled in four years'], ['Medicare payments for off-the-shelf braces, million dollars'])
    y0, y1, top, x0, x1 = 2960, 1230, 809, L, R; step = (x1 - x0) / 7; w = 300
    for i, (y, (v, _)) in enumerate(sorted(YEARS.items())):
        a = x0 + i * step + (step - w) / 2; h = v * (y0 - y1) / top; big = y in (2014, 2018)
        c.d.rectangle([a, y0 - h, a + w, y0], fill=ACCT if y == 2018 else GREY); c.t(a + w / 2, y0 - h - 30, f'${v}', 150 if big else 104, ACCT if y == 2018 else INK, 700, 'ms'); c.t(a + w / 2, y0 + 35, str(y), 84, INK if big else MUTE, 700 if big else 400, 'ma')
    c.d.rectangle([x0, y0, x1, y0 + 4], fill=INK2)
    c.foot(3135, ['New billing codes came in 2014 and 2015, and sellers switched to them from custom-', "fitted braces. The fall after 2018 coincided with a big fraud case.", 'Source: HHS Office of Inspector General, A-09-21-03019, May 24, 2024, page 5.']); c.save('CARD_2.png')
if __name__ == '__main__': card(); card_2()
