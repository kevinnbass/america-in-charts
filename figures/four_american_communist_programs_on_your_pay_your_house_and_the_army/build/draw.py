#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, ROWS, tsv
from PIL import Image, ImageChops, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, GREY, MARK = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#bdb7aa', '#ffe27a'
W, L, R = 3000, 135, 2865
MARKS = tsv('sources/marks')
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
def words(key, about): return next(r['exact_words'] for r in ROWS if (r['source_key'], r['about']) == (key, about)).replace('\u2019', "'")
class Card:
    def __init__(s): s.i = Image.new('RGB', (W, 3750), PAPER); s.d = ImageDraw.Draw(s.i)
    def t(s, x, y, txt, size, col=INK, wt=400, k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col); b = s.d.textbbox((x, y), txt, font=f); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= 3750, ('runs out', txt, b)
    def head(s, kick, title, sub):
        s.t(L, 95, kick.upper(), 72, MUTE, 600); s.d.rectangle([L, 205, R, 208], fill=LINE); y = 255; z = 236
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in title) > R - L: z -= 2
        for l in title: s.t(L, y, l, z, INK, 650, 'n'); y += int(z * 1.05)
        y += 34
        for l in sub: s.t(L, y, l, 84, INK2); y += 108
        return y
    def foot(s, y, lines, n):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 40
        for l in lines: s.t(L, y, l, 70, MUTE); y += 90
        i = s.i.crop((0, 0, W, y + 30)); assert i.height <= 1.25 * W, i.height; i.save(f'{ROOT}/{n}', optimize=True); print(n, i.size)
    def scan(s, y, names):
        """pieces of one printed page under each other, as wide as the card; the marks stand in sources/marks.tsv"""
        ps = []
        for name in names:
            p = Image.open(f'{ROOT}/sources/{name}.png').convert('RGB'); m = Image.new('RGB', p.size, 'white'); d = ImageDraw.Draw(m)
            for b in MARKS:
                if b['piece'] == name: d.rectangle([int(b[k]) for k in ('x0', 'y0', 'x1', 'y1')], fill=MARK)
            p = ImageChops.multiply(p, m); w = R - L - 90; ps.append(p.resize((w, round(p.height * w / p.width)), Image.LANCZOS))
        h = sum(p.height for p in ps) + 90 + 45 * (len(ps) - 1); s.d.rectangle([L, y, R, y + h], fill='white', outline=GREY, width=4); yy = y + 45
        for i, p in enumerate(ps):
            s.i.paste(p, (L + 45, yy)); yy += p.height + 45
            if i < len(ps) - 1: s.d.rectangle([L + 45, yy - 24, R - 45, yy - 21], fill=LINE)
        return y + h
    def quote(s, y, txt, size, hot=()):
        """a quotation word for word; the words in hot are marked in yellow"""
        f = font('n', size, 500); ws = ('"' + txt + '"').split(); hs = [h.split() for h in hot]; on = [False] * len(ws); bare = [w.strip('"') for w in ws]
        for h in hs:
            k = next(i for i in range(len(ws)) if bare[i:i + len(h)] == h)
            for i in range(k, k + len(h)): on[i] = True
        rows, row = [], []
        for i, w in enumerate(ws):
            if row and s.d.textlength(' '.join(ws[j] for j in row + [i]), font=f) > R - L - 75: rows.append(row); row = []
            row.append(i)
        rows.append(row); y0 = y; sp = s.d.textlength(' ', font=f); st = int(size * 1.24)
        for row in rows:
            x = L + 75
            for n, i in enumerate(row):
                w = s.d.textlength(ws[i], font=f)
                if on[i]: s.d.rectangle([x - 6, y - 10, x + w + (sp if n + 1 < len(row) and on[row[n + 1]] else 6), y + st - 20], fill=MARK)
                s.d.text((x, y), ws[i], font=f, fill=INK); x += w + sp
            y += st
        s.d.rectangle([L, y0 + 6, L + 16, y - 6], fill=ACC); return y
def card1():
    c = Card()
    y = c.head('Revolutionary Communist Party, USA, October 2010', ['This Communist plan', 'lets you keep your house,', 'but not sell it'], ['From its draft constitution for a new America, page 80']) + 50
    y = c.scan(y, ['page_80_heading', 'page_80_the_house']) + 60
    c.foot(y, ['"They" are owners who weren\'t part of the ruling class and didn\'t play an active role', 'in opposing the revolution. A small group adopted this draft and offers it on its website.', 'Source: revcom.us, "Constitution for the New Socialist Republic in North America".'], 'CARD.png')
def card2():
    c = Card()
    y = c.head('Progressive Labor Party, "Our Fight"', ['Another Communist party wants', 'a Red Army and no money'], ['From its website, January 1, 2027']) + 60
    y = c.quote(y, words('plp', 'Pay and money'), 150, ['abolish work for wages, money']) + 70
    y = c.quote(y, words('plp', 'The way there'), 150, ['a mass Red Army']) + 100
    c.t(L, y, 'The Communist Party USA sounds milder in its program of 2025', 84, INK, 650); y += 145
    y = c.quote(y, words('cpusa', 'The way there, the other side'), 118) + 80
    c.foot(y, ['PLP is the Progressive Labor Party. Both groups publish this openly.', 'Sources: plp.org, "Our Fight"; cpusa.org, "CPUSA Party Program".'], 'CARD_2.png')
card1(); card2()
