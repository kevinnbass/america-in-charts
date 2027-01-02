#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png: one small house for each homeowner, all the same size (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, SAID, REFUSED, LOST, LISTED, LATER, COLS
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, PALE, MARK = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#cfc8b8', '#f6cdb8'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s): s.i = Image.new('RGB', (W, 3750), PAPER); s.d = ImageDraw.Draw(s.i)
    def t(s, x, y, txt, size, col=INK, wt=400, k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col); b = s.d.textbbox((x, y), txt, font=f); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= 3750, ('runs out', txt, b); return b[2]
    def title(s, y, lines, z):
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in lines) > R - L: z -= 2
        for l in lines: s.t(L, y, l, z, INK, 650, 'n'); y += int(z * 1.04)
        return y + 50
    def houses(s, y, groups, cols, ph):
        pw = (R - L) / cols; w, h = pw * .74, ph * .80; n = 0
        for many, col in groups:
            for _ in range(many):
                x, t = L + (n % cols) * pw, y + (n // cols) * ph; n += 1
                s.d.polygon([(x + w / 2, t), (x + w, t + h * .42), (x + w * .9, t + h * .42), (x + w * .9, t + h), (x + w * .1, t + h), (x + w * .1, t + h * .42), (x, t + h * .42)], fill=col)
        return y + -(-n // cols) * ph, n
    def quote(s, y, who, text, mark, size):
        s.t(L, y, who, 84, INK, 650); y += 125; a = text.index(mark); b = a + len(mark); f, g = font('n', size, 500), font('n', size, 700); sp = s.d.textlength(' ', font=f); x, top, p, end = L + 65, y, 0, None
        for w in text.split(' '):
            hot = a <= p < b; p += len(w) + 1; n = s.d.textlength(w, font=g if hot else f)
            if x + n > R: x = L + 65; y += int(size * 1.26); end = None
            if hot: s.d.rectangle([end or x - 8, y - size * .02, x + n + 8, y + size * 1.1], fill=MARK); end = x + n + 8
            s.d.text((x, y), w, font=g if hot else f, fill=ACCT if hot else INK); x += n + sp
        y += int(size * 1.26); s.d.rectangle([L, top + 8, L + 16, y - 12], fill=ACC); return y + 45
    def foot(s, y, lines, name):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 32
        for l in lines: s.t(L, y, l, 70, MUTE); y += 88
        i = s.i.crop((0, 0, W, y + 40)); assert i.height <= 1.25 * W, i.height; i.save(f'{ROOT}/{name}', optimize=True); print(name, i.size)
def key(c, y, big, text, col, x=L):
    e = c.t(x, y, big, 200, col, 750); return c.t(e + 32, y + 92, text, 92, col if col == ACCT else INK2, 600)
def one():
    c = Card(); y = c.title(75, ["Wells Fargo's software wrongly refused", '870 homeowners. 545 lost their homes.'], 190)
    key(c, y, str(LOST), 'lost their homes', ACCT); key(c, y, str(REFUSED - LOST), 'others were refused, too', MUTE, 1420); y += 275
    y, n = c.houses(y, [(LOST, ACC), (REFUSED - LOST, PALE)], COLS['1'], 65); assert n == REFUSED == 870; y += 50
    y = c.quote(y, 'A federal court, June 3, 2019:', '"' + SAID['all_2019']['passage'] + '"', '545 of which lost their homes in foreclosure."', 108)
    c.foot(y, ['Each house is one homeowner, refused easier mortgage terms between 2010 and 2018.', "They were behind on their loans. The count is from 2019; later orders count more.", 'Source: U.S. District Court, Northern District of California, June 3, 2019, pp. 2-3.'], 'CARD_2.png')
def two():
    c = Card(); y = c.title(75, ['Wells Fargo listed 510 lost homes.', 'Then it found 741 more.'], 200)
    key(c, y, str(LISTED), 'in the 2020 settlement', MUTE); key(c, y, str(LATER), 'named after it', ACCT, 1700); y += 275
    y, n = c.houses(y, [(LISTED, PALE), (LATER, ACC)], COLS['2'], 57); assert n == 1251; y += 45
    y = c.quote(y, 'A federal court, January 9, 2022:', '"Shortly after final approval of the original class settlement, the bank identified 741 additional affected borrowers"', '741 additional affected borrowers"', 108)
    c.foot(y, ['Each house is one borrower, wrongly refused easier terms between 2010 and 2018,', 'whose home the bank sold in foreclosure. They were behind on their loans.', 'Source: U.S. District Court, N.D. California, Oct. 12, 2020, p. 10, and Jan. 9, 2022, p. 6.'], 'CARD.png')
one(); two()
