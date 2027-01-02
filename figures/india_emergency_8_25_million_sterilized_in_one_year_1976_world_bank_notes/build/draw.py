#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, YEAR, MEN, WOMEN, ALL
from PIL import Image, ImageChops, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, SOFT, GREY, YEL = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#e9b9a5', '#bdb7aa', '#ffe45c'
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
        return y + 40
    def foot(s, y, src, name):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 40
        for l in src: s.t(L, y, l, 70, MUTE); y += 90
        i = s.i.crop((0, 0, W, y + 30)); assert i.height <= 1.25 * W, i.height; i.save(f'{ROOT}/{name}', optimize=True); print(name, i.size)
def strip(scan, box, marks, width):
    """a piece of the scanned page, enlarged, the marked words on yellow"""
    p = scan.crop(box); m = Image.new('RGB', p.size, 'white'); d = ImageDraw.Draw(m)
    for a, b in marks: d.rectangle([a - box[0], 1, b - box[0], p.height - 2], fill=YEL)
    k = width / p.width; z = (width, round(p.height * k)); return ImageChops.multiply(p.resize(z, Image.LANCZOS), m.resize(z, Image.NEAREST))
def card():
    c = Card(); y = c.head('World Bank, notes on a visit to India, November 1976', ["The World Bank's president counted", '5 million sterilizations as progress'])
    scan = Image.open(f'{ROOT}/sources/world_bank_folder_1771080_pdf_page_19.jpg').convert('RGB')
    c.t(L, y, "Robert McNamara's own notes, point 7:", 92, INK2, 600); y += 150
    for box, marks in STRIPS:
        s = strip(scan, box, marks, R - L - 60); c.d.rectangle([L, y - 6, R, y + s.height + 46], fill='white', outline=GREY, width=4); c.i.paste(s, (L + 30, y + 20)); y += s.height + 85
    y += 55; c.d.rectangle([L, y, L + 18, y + 570], fill=ACC)
    c.t(L + 75, y - 8, 'November 6, 1976, 3 a.m., the day his visit began', 104, ACCT, 700); y += 165
    for l in ('Police surrounded a village near Delhi and took', 'about 400 men away. From there, men were', 'taken to clinics to be sterilized.'): c.t(L + 75, y, l, 112, INK, 500); y += 142
    c.foot(y + 60, ['Nothing shows that he knew of the village. Many people took a payment and', "weren't forced. India's count for the full year is 8.25 million.", 'Sources: World Bank Group Archives, folder 1771080; Gwatkin, 1979.'], 'CARD.png')
STRIPS = [((160, 250, 1186, 279), [(212, 383)]), ((160, 506, 1186, 535), [(468, 823)])]
def card_2():
    c = Card(); y = c.head('India, sterilizations a year, 1956 to 1982', ["Sterilizations tripled under India's", 'Emergency and collapsed when it ended'])
    c.t(L, y, 'Millions of people, years from April to March', 84, INK2); y0, y1, x0, x1 = 2860, 860, 250, R; top = 8.6; Y = lambda v: y0 - v * (y0 - y1) / top; n = len(YEAR); w = (x1 - x0) / n
    for v in (0, 2, 4, 6, 8): c.d.rectangle([x0, Y(v) - 2, x1, Y(v) + 1], fill=LINE); c.t(x0 - 35, Y(v), str(v), 78, MUTE, 400, 'rm')
    X = lambda yr: x0 + (yr - 1956) * w
    for yr, v in YEAR.items():
        a, b = X(yr) + 9, X(yr) + w - 9
        if yr == 1976: c.d.rectangle([a, Y(ALL), b, Y(MEN) - 5], fill=ACC); c.d.rectangle([a, Y(MEN), b, Y(0)], fill=ACCT)
        else: c.d.rectangle([a, Y(v), b, Y(0)], fill=SOFT if yr == 1975 else GREY)
    for yr in (1956, 1966, 1976, 1982): c.t(X(yr) + w / 2, y0 + 30, str(yr), 84, INK if yr == 1976 else MUTE, 700 if yr == 1976 else 400, 'ma')
    def lab(x, yy, a, b, col=INK2, z=92):
        f = c.d.textbbox((x, yy), a, font=font('i', z, 700), anchor='rs'); g = c.d.textbbox((x, yy + 105), b, font=font('i', 84, 500), anchor='rs') if b else f; c.d.rectangle([min(f[0], g[0]) - 12, f[1] - 12, x + 6, g[3] + 12], fill=PAPER); c.t(x, yy, a, z, col, 700, 'rs'); b and c.t(x, yy + 105, b, 84, INK2, 500, 'rs')
    x = X(1976) - 30; lab(x, Y(7.75), '8.25 million', 'April 1976 to March 1977', ACCT, 200); lab(x, Y(6.5), '2.05 million women', None, ACC); lab(x, Y(5.55), '6.2 million men', None, ACCT)
    lab(x, Y(3.95), '2.67 million', 'the year before'); lab(R, Y(5.0), '0.95 million', 'the year after')
    c.foot(3015, ['The Emergency ran from June 1975 to March 1977. Official counts; not all were forced.', 'Other years are read off a published chart of the yearbooks, to about 0.02 million.', 'Sources: Gwatkin, 1979 (1976-77); Sur, 2022, figure A.2 (the other years).'], 'CARD_2.png')
if __name__ == '__main__': card(); card_2()
