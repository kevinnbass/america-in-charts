#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from the page pictures and numbers in sources/ (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, V
from PIL import Image, ImageChops, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACCT, YEL = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#9a3e20', '#ffe45c'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s): s.i = Image.new('RGB', (W, 3750), PAPER); s.d = ImageDraw.Draw(s.i)
    def t(s, x, y, txt, size, col=INK, wt=400, k='i', a='la'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col, anchor=a); b = s.d.textbbox((x, y), txt, font=f, anchor=a); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= 3750, ('runs out', txt, b); return b
    def title(s, kick, lines):
        s.t(L, 95, kick.upper(), 72, MUTE, 600); s.d.rectangle([L, 205, R, 208], fill=LINE); y = 255; z = 236
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in lines) > R - L: z -= 2
        for l in lines: s.t(L, y, l, z, INK, 650, 'n'); y += int(z * 1.05)
        return y + 40
    def page(s, y, n, box, marks, x=L, w=R - L, pad=50):
        """box: piece of the page picture; marks: pieces of it in yellow; all in pixels of sources/page_NNN.png"""
        p = Image.open(f'{ROOT}/sources/page_{n:03d}.png').convert('L').crop(box); c = Image.new('RGB', p.size, 'white'); d = ImageDraw.Draw(c)
        for a, b, e, f in marks: d.rectangle([a - box[0], b - box[1], e - box[0], f - box[1]], fill=YEL)
        c = ImageChops.multiply(c, Image.merge('RGB', (p, p, p))); k = (w - 2 * pad) / p.width; c = c.resize((w - 2 * pad, round(p.height * k)), Image.LANCZOS)
        h = c.height + 2 * pad; s.d.rectangle([x, y, x + w, y + h], fill='white', outline=LINE, width=4); s.i.paste(c, (x + pad, y + pad)); return y + h
    def foot(s, y, src, n):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 40
        for l in src: s.t(L, y, l, 70, MUTE); y += 90
        i = s.i.crop((0, 0, W, y + 30)); assert i.height <= 1.25 * W, i.height; i.save(f'{ROOT}/{n}', optimize=True); print(n, i.size)
def card1():
    c = Card(); y = c.title('United States, May 1918 to January 1, 1921', ['Women were locked up to protect', 'soldiers. 28 places were there to stay.'])
    b = c.t(L - 15, y + 40, f"{V['held']:,.0f}", 520, ACCT, 700); x = b[2] + 90
    for i, l in enumerate(('women with a venereal', 'disease, held in', f"{V['places']:.0f} places that", 'Washington helped fund')): c.t(x, b[1] + 5 + 108 * i, l, 88, INK2, 500)
    y = b[3] + 120
    c.t(L, y, "The government's own report, 1922:", 92, INK, 650); y += 145
    y = c.page(y, 3, (1640, 1935, 3000, 2040), [(1648, 1940, 2994, 2038)]) + 45
    y = c.page(y, 3, (345, 1735, 3015, 2235), [(1648, 1946, 2994, 2040), (366, 2044, 2396, 2124)]) + 65
    c.foot(y, ['Some women came by themselves. States and cities paid most of the cost.', 'Source: U.S. Interdepartmental Social Hygiene Board, "Detention Houses and', 'Reformatories", June 1922, pp. 3 and 33. The upper strip is enlarged.'], 'CARD.png')
def card2():
    c = Card(); y = c.title('The report of 1922 on 15,520 women held', ['Washington called locking up', 'women "profitable"']) + 20
    for l in ('Its sum: what Army and Navy hospitals', 'would have spent on infected men.'): c.t(L, y, l, 92, INK2); y += 116
    y += 50
    y = c.page(y, 9, (1455, 1000, 3035, 1097), [(1463, 1003, 3018, 1096)]) + 45
    y = c.page(y, 9, (350, 700, 3040, 1390), [(1463, 1003, 3018, 1098), (380, 1103, 668, 1198), (384, 1303, 1990, 1384)]) + 65
    c.foot(y, ["The 3,000 percent is the report's own estimate, built on assumptions", 'about how many men each woman would have infected.', 'Source: U.S. Interdepartmental Social Hygiene Board, June 1922, pp. 7 and 9.'], 'CARD_2.png')
card1(); card2()
