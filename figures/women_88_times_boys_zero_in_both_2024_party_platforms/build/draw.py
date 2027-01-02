#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, WORDS, PARTY, PAGES, counts
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, BAR, RED = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#5f5b53', '#c8201c'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s): s.i = Image.new('RGB', (W, 3750), PAPER); s.d = ImageDraw.Draw(s.i)
    def t(s, x, y, txt, size, col=INK, wt=400, k='i', anchor='la'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col, anchor=anchor); b = s.d.textbbox((x, y), txt, font=f, anchor=anchor)
        assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= 3750, ('runs out', txt, b); return b
    def title(s, y, txt, z):
        while s.d.textlength(txt, font=font('n', z, 650)) > R - L: z -= 2
        s.t(L, y, txt, z, INK, 650, 'n'); return y + int(z * 1.2)
    def crop(s, x, y, name, width=None, zoom=1):
        im = Image.open(f'{ROOT}/sources/crops/{name}.png').convert('RGB'); z = width / im.width if width else zoom
        im = im.resize((round(im.width * z), round(im.height * z)), Image.LANCZOS); px, py = (0, 0) if name == 'r02' else (26, 16)
        s.d.rectangle([x, y, x + im.width + 2 * px, y + im.height + 2 * py], fill='#ffffff', outline=LINE, width=4); s.i.paste(im, (x + px, y + py)); return y + im.height + 2 * py
    def foot(s, y, lines, name):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 32
        for l in lines: s.t(L, y, l, 72, MUTE); y += 90
        i = s.i.crop((0, 0, W, y + 30)); assert i.height <= 1.25 * W, i.height; i.save(f'{ROOT}/{name}', optimize=True); print(name, i.size)
def one():
    n = counts(); c = Card(); both = n['Democrats', 'women'] + n['Republicans', 'women']
    y = c.title(70, f'Women: {both} times. Boys: zero.', 260)
    c.t(L, y, 'Every mention in the 2024 platforms of both parties', 104, INK2); y += 190
    X = {'Democrats': 760, 'Republicans': 2090}; unit = 1070 / 82
    for p in PARTY: c.t(X[p], y, p, 112, INK, 700); c.t(X[p], y + 132, f'{PAGES[p]} pages', 84, MUTE)
    y += 262; h = 214
    for w in WORDS:
        c.d.rectangle([L, y, R, y + 2], fill=LINE); mid = y + h // 2; c.t(L, mid, w.capitalize(), 116, INK, 600, anchor='lm')
        for p in PARTY:
            v = n[p, w]
            if v: c.d.rectangle([X[p], mid - 62, X[p] + v * unit, mid + 62], fill=BAR); c.t(X[p] + v * unit + 30, mid, str(v), 128, INK, 700, anchor='lm')
            else: c.t(X[p] - 6, mid, '0', 204, RED, 800, anchor='lm')
        y += h
    c.d.rectangle([L, y, R, y + 2], fill=LINE); y += 50
    c.t(L, y, 'The one time the Democrats counted men (page 46):', 92, INK, 650); y += 138
    y = c.crop(L, y, 'd47', width=R - L - 52) + 50
    c.foot(y, ["These words counted on every page, with headings, contents and \"women's\".", 'Children and students mean boys, too. A word count isn\'t a budget.', 'Sources: Democratic and Republican National Committees, 2024 platforms.'], 'CARD.png')
def two():
    n = counts(); c = Card(); men = n['Democrats', 'men'] + n['Republicans', 'men']; assert men == 9
    y = c.title(70, f'Men: nine times in {sum(PAGES.values())} pages', 260)
    c.t(L, y, 'Every place with the word "men" in both 2024 platforms', 100, INK2); y += 185
    for p, rows in (('Democrats', (('46', 'd47'), ('56', 'd57'), ('75', 'd76'), ('77', 'd78'))), ('Republicans', (('2', 'r02'), ('4', 'r04'), ('7', 'r07'), ('20', 'r20'), ('21', 'r21')))):
        b = c.t(L, y, p, 112, INK, 700); c.t(b[2] + 36, y + 24, f'{PAGES[p]} pages, "men" {n[p, "men"]} times', 84, MUTE); y += 168
        for pg, name in rows:
            z = .86 if p == 'Democrats' else (.62 if name == 'r02' else 1.05); im = Image.open(f'{ROOT}/sources/crops/{name}.png')
            hh = im.height * z + (0 if name == 'r02' else 32); c.t(L, y + hh / 2, f'page {pg}', 84, INK2, 500, anchor='lm'); y = c.crop(L + 370, y, name, zoom=z) + 34
        y += 42
    c.foot(y, ['Cut out of the two PDFs, the word marked here. Pages as printed.', 'Page 56: the ban on blood donation by these men was ended.', 'Sources: Democratic and Republican National Committees, 2024 platforms.'], 'CARD_2.png')
one(); two()
