#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, FIVE, W as words
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, MARK = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#f6cdb8'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s): s.i = Image.new('RGB', (W, 3750), PAPER); s.d = ImageDraw.Draw(s.i)
    def t(s, x, y, txt, size, col=INK, wt=400, k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col); b = s.d.textbbox((x, y), txt, font=f); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= 3750, ('runs out', txt, b); return b
    def title(s, y, lines, z):
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in lines) > R - L: z -= 2
        for l in lines: s.t(L, y, l, z, INK, 650, 'n'); y += int(z * 1.02)
        return y + 55
    def wrap(s, txt, f, w):
        o = ['']
        for x in txt.split(' '):
            n = (o[-1] + ' ' + x).strip()
            if s.d.textlength(n, font=f) > w: o.append(x)
            else: o[-1] = n
        return o
    def foot(s, y, lines, n):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 34
        for l in lines: s.t(L, y, l, 68, MUTE); y += 86
        i = s.i.crop((0, 0, W, y + 34)); assert i.height <= 1.25 * W, i.height; i.save(f'{ROOT}/{n}', optimize=True); print(n, i.size)
def card1():
    c = Card(); y = c.title(75, ['Equality has fine print,', 'and men are in it'], 250)
    c.t(L, y, 'What the law says in five countries', 96, INK2); y += 165
    xc, xm, xw = L, 1000, 1985; f, g = font('i', 102, 700), font('i', 102, 400)
    c.t(xm, y, 'A MAN', 84, ACCT, 700); c.t(xw, y, 'A WOMAN', 84, MUTE, 700); y += 125
    for co, m, w, _ in FIVE:
        a, b = c.wrap(m, f, xw - xm - 90), c.wrap(w, g, R - xw); n = max(len(a), len(b)); h = n * 124 + 66
        c.d.rectangle([xm - 45, y, xw - 45, y + h], fill=MARK); c.d.rectangle([L, y, R, y + 3], fill=LINE)
        c.t(xc, y + 30, co, 110, INK, 700)
        for j, l in enumerate(a): c.t(xm, y + 32 + 124 * j, l, 102, ACCT, 700)
        for j, l in enumerate(b): c.t(xw, y + 32 + 124 * j, l, 102, INK2, 400)
        y += h
    c.foot(y, ['Law as it stood on January 2, 2027. Russia: men under 65, adults at the crime. Japan: no', 'young children; new law from April 2028. Germany: federal offices.', 'Sources: the five laws, each with its article, and the Swiss government portal.'], 'CARD.png')
def card2():
    c = Card(); y = c.title(75, ['The 1930 ban on forced labor', 'got to able-bodied men last'], 236)
    c.t(L, y, 'Forced Labour Convention, Article 11', 96, INK, 650); y += 165
    top = y; f, g = font('n', 168, 500), font('n', 168, 700); hot = {'adult', 'able-bodied', 'males'}; txt = '"' + words('treaty_who') + '"'
    lines, cur, x = [], [], L + 75; sp = c.d.textlength(' ', font=f)
    for w in txt.split(' '):
        n = c.d.textlength(w, font=g if w in hot or w in ('18', '45') else f)
        if x + n > R: lines.append(cur); cur = []; x = L + 75
        cur.append((x, w, n)); x += n + sp
    lines.append(cur)
    for l in lines:
        for x, w, n in l:
            if w in hot or w in ('18', '45'): c.d.rectangle([x - 10, y, x + n + (sp + 2 if w in ('adult', 'able-bodied') and (x, w, n) != l[-1] else 10), y + 182], fill=MARK)
        for x, w, n in l: h = w in hot or w in ('18', '45'); c.d.text((x, y), w, font=g if h else f, fill=ACCT if h else INK)
        y += 212
    c.d.rectangle([L, top + 8, L + 16, y - 15], fill=ACC); y += 55
    for a, b, x in (('60 days', 'a year at most', L), ("25%", "of a place's able-bodied men at most", 1330)): c.t(x, y, a, 250, ACCT, 700); c.t(x + 8, y + 295, b, 84, INK2)
    y += 470
    c.t(L, y, 'The article as the United Nations prints it', 76, INK, 650); y += 115
    im = Image.open(f'{ROOT}/sources/article_11_1930.png').convert('RGB'); im = im.crop((0, 0, im.width, 336)); im = im.resize((R - L - 40, round(336 * (R - L - 40) / im.width)), Image.LANCZOS)
    c.d.rectangle([L, y, R, y + im.height + 40], fill='#ffffff', outline=LINE, width=3); c.i.paste(im, (L + 20, y + 20)); y += im.height + 85
    c.foot(y, ['The treaty wanted to end forced labor. This was the limit for the transition, which', 'has expired. A protocol of 2014 deletes the line. Sources: UN International Law', 'Handbook, Book Four; International Labour Conference, June 11, 2014.'], 'CARD_2.png')
card1(); card2()
