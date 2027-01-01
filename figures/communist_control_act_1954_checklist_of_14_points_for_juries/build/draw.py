#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, POINTS, SIGNS, JURY
from PIL import Image, ImageChops, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, GREY, MARK = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#bdb7aa', '#ffe27a'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s): s.i = Image.new('RGB', (W, 3750), PAPER); s.d = ImageDraw.Draw(s.i)
    def t(s, x, y, txt, size, col=INK, wt=400, k='i', a='la'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col, anchor=a); b = s.d.textbbox((x, y), txt, font=f, anchor=a); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= 3750, ('runs out', txt, b)
    def head(s, kick, title, sub):
        s.t(L, 95, kick.upper(), 72, MUTE, 600); s.d.rectangle([L, 205, R, 208], fill=LINE); y = 255; z = 236
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in title) > R - L: z -= 2
        for l in title: s.t(L, y, l, z, INK, 650, 'n'); y += int(z * 1.05)
        y += 30
        for l in sub: s.t(L, y, l, 84, INK2); y += 108
        return y
    def foot(s, y, lines, n):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 40
        for l in lines: s.t(L, y, l, 70, MUTE); y += 90
        i = s.i.crop((0, 0, W, y + 30)); assert i.height <= 1.25 * W, i.height; i.save(f'{ROOT}/{n}', optimize=True); print(n, i.size)
    def scan(s, y, name, marks):
        """a piece of the printed page, as wide as the card; marks are boxes in the pixels of the piece"""
        p = Image.open(f'{ROOT}/sources/{name}.png').convert('RGB'); m = Image.new('RGB', p.size, 'white'); d = ImageDraw.Draw(m)
        for b in marks: d.rectangle(b, fill=MARK)
        p = ImageChops.multiply(p, m); w = R - L - 60; h = round(p.height * w / p.width); p = p.resize((w, h), Image.LANCZOS)
        s.d.rectangle([L, y, R, y + h + 50], fill='white', outline=GREY, width=4); s.i.paste(p, (L + 30, y + 25)); return y + h + 50
def card1():
    c = Card(); y = c.head('50 U.S.C. 844, in the law since 1954', ['America still has an official', 'checklist for spotting a Communist'], [f'What a jury "shall consider", {len(SIGNS)} signs and a last line']) + 40
    for r in POINTS:
        n = int(r['number']); hot = n in (2, 8, 12)
        if hot: c.d.rectangle([L - 30, y - 14, R + 30, y + 136], fill=MARK)
        col = MUTE if n == 14 else INK
        c.t(L + 130, y, r['number'], 100, col, 700, a='ra'); c.t(L + 200, y + 7, '"' + r['words_on_the_card'] + '"', 90, col, 650 if hot else 450); y += 158
    c.foot(y + 20, ['Evidence of membership, not a crime. The penalties on members that the Act', 'borrowed were repealed by 1993. Number 14 says that the list is not complete.', 'Source: U.S. Code, 2024 edition, title 50, section 844. Words taken out of each point.'], 'CARD.png')
def card2():
    c = Card(); y = c.head('Where the checklist came from', ["Hubert Humphrey's list made it", 'to the Supreme Court'], ['A liberal Democrat and later Vice President put it before the Senate']) + 50
    c.t(L, y, 'Humphrey in the Senate, August 17, 1954:', 88, INK, 650); y = c.scan(y + 125, 'page_14722_humphrey', [(62, 8, 662, 52)]) + 60
    c.t(L, y, 'The Supreme Court on a list given to a jury, 1961:', 88, INK, 650); y = c.scan(y + 125, 'page_252_twelve_of_the_fourteen', [(944, 78, 1552, 150), (10, 152, 352, 224)]) + 30
    y = c.scan(y, 'page_252_proper', [(316, 225, 720, 292)]) + 60
    c.foot(y, ['The case: a union officer, convicted of swearing falsely that he was no member. It was', "sent back over records on informers. The Court didn't rule on the law's own list.", 'Sources: Congressional Record, page 14722; 368 U.S. 231, page 252.'], 'CARD_2.png')
card1(); card2()
