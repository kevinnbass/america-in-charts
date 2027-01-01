#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, sections, day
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
    c = Card(); n = day(11).year - day(1).year
    y = c.head(f'The Communist Control Act, {n} years', ['Congress never repealed the law', 'against the Communist Party'], ['What courts, Congress and a President did with it since 1954']) + 45
    rows = [('1954', ["New Jersey's highest court uses it, 7 to 0,", "to keep the Communist Party's label off the ballot"]), ('1960', ["New York's highest court calls it constitutional"]),
            ('1961', ['The U.S. Supreme Court reverses New York over', 'unemployment insurance, leaves the big question open']), ('1968', ['A federal court has grave doubts, but rules on', 'the ballot and not on the Act']),
            ('1973', ['One trial judge in Arizona calls two of its', 'sections unconstitutional']), ('1982', ['An appeals court warns that a law "long ignored', 'may suddenly be resurrected"']),
            ('1993', ['Congress names it in a law on friendship with', 'Russia, and leaves it on the books']), ('2024', ['Sections 841 to 844 still stand in the U.S. Code']), ('2026', ['The President makes enforcing it a priority'])]
    top = y + 55
    c.d.rectangle([566, top, 574, top + sum(118 * len(l) + 62 for _, l in rows[:-1])], fill=GREY)
    for yr, ls in rows:
        hot = yr == '1993'; az = yr == '1973'; h = 118 * len(ls) + 62
        if hot: c.d.rectangle([L - 30, y - 24, R + 30, y + h - 38], fill=MARK)
        col = ACCT if az else INK; c.t(L, y - 8, yr, 124, col, 700); r = 34 if az or hot else 24; c.d.ellipse([570 - r, y + 55 - r, 570 + r, y + 55 + r], fill=ACCT if az else INK)
        for i, l in enumerate(ls): c.t(690, y + 118 * i, l, 88, col, 650 if az or hot else 450)
        y += h
    c.foot(y + 10, ["One trial judge's ruling isn't binding precedent. The penalties on members that the", "Act borrows from a law of 1950 were repealed by 1993. The Party's loss of rights wasn't.", 'Sources: court opinions, Statutes at Large, U.S. Code 2024, White House.'], 'CARD.png')
def card2():
    c = Card(); n = len(sections())
    y = c.head('Public Law 103-199, December 17, 1993', ['In 1993 Congress named this law', 'and left it on the books'], ['From the FRIENDSHIP Act, on relations with Russia']) + 60
    c.t(L, y, 'It speaks of old laws still in force:', 88, INK, 650); y = c.scan(y + 125, 'page_2319_relics_of_the_cold_war', [(112, 51, 714, 105)]) + 60
    c.t(L, y, 'Number 6 on its list:', 88, INK, 650); y = c.scan(y + 125, 'page_2320_the_communist_control_act', [(206, 0, 1146, 51)]) + 60
    c.t(L, y, 'All it says about the laws on the list is that they', 88, INK, 650); y = c.scan(y + 125, 'page_2320_not_directed_against_russia', []) + 90
    mid = W // 2; c.t(L, y, str(n), 400, INK2, 700); c.t(mid + 40, y, '0', 400, ACCT, 700); y += 450
    for x, ls, col in ((L, ['sections repealed of', 'the 1950 law against', 'Communist groups'], INK2), (mid + 40, ['sections repealed of', 'the Communist', 'Control Act of 1954'], ACCT)):
        for i, l in enumerate(ls): c.t(x, y + 108 * i, l, 88, col, 600)
    c.foot(y + 390, ["The Act's penalties on members came from that 1950 law and were repealed by 1993.", 'Source: 107 Stat. 2319, 2320 and 2329, pieces of the printed pages.'], 'CARD_2.png')
card1(); card2()
