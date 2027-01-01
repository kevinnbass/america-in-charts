#!/usr/bin/env python3
"""Draws CARD__v2.png from tables/3_the_country_in_2025_and_every_state_in_1970.tsv and words.json (needs Pillow): python3 -IB build/card_v2/draw.py OUT.png"""
import csv, json, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parents[2]
PAPER, INK, INK2, MUTED, LINE, ACC, ACCT = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20'
W, M, CW = 2000, 90, 1820
def font(name, size, *axes): f = ImageFont.truetype(str(ROOT / 'build/fonts' / name), size); f.set_variation_by_axes(list(axes)); return f
def inter(size, weight): return font('inter.woff2', size, min(32, max(14, size)), weight)
def wrap(text, f, width):
    out, cur = [], ''
    for w in text.split():
        t = (cur + ' ' + w).strip()
        if f.getlength(t) <= width: cur = t
        else: out.append(cur); cur = w
    return out + [cur]
def lines(text, f):
    """as few lines as fit, and those as even as they get"""
    L = wrap(text, f, CW); lo, hi = CW * .5, CW
    for _ in range(10 if len(L) > 1 else 0):
        mid = (lo + hi) / 2; q = wrap(text, f, mid)
        if len(q) <= len(L) and max(map(f.getlength, q)) <= mid: hi = mid; L = q
        else: lo = mid
    return L
with open(ROOT / 'tables/3_the_country_in_2025_and_every_state_in_1970.tsv', encoding='utf-8') as h: T = {(r['place'], r['year']): 100 * int(r['born_in_another_country']) / int(r['people']) for r in csv.DictReader(h, delimiter='\t')}
S = json.loads((Path(__file__).parent / 'words.json').read_text(encoding='utf-8')); V = [round(T[b['place'], b['year']], 3) for b in S['bars']]
im = Image.new('RGB', (W, 9000), PAPER); d = ImageDraw.Draw(im); y = 78
def text(t, f, fill, lh):
    global y
    for l in lines(t, f): d.text((M, y), l, font=f, fill=fill); y += round(f.size * lh)
def rule():
    global y
    d.rectangle([M, y, W - M, y + 3], fill=LINE); y += 4
bh, step, lab = 56, 24, 50; fv = inter(lab + 4, 700); shown = [f'{v:.1f}%' for v in V]; room = max(map(fv.getlength, shown)) + 30
text(S['top'], font('newsreader.woff2', 104, 650, 72), INK, 1.08); y += 16; text(S['below'], inter(50, 400), INK2, 1.3); y += 24; rule(); y += 28
for i, (b, v, s) in enumerate(zip(S['bars'], V, shown)):
    text(b['label'], inter(lab, 500 if i else 600), INK if i else ACCT, 1.25); y += 4; w = (CW - room) * v / max(V)
    d.rectangle([M, y, M + w, y + bh], fill=INK2 if i else ACC); d.text((M + w + 22, y + bh / 2), s, font=fv, fill=INK, anchor='lm'); y += bh + step
rule(); y += 22; text(S['foot'], inter(48, 400), MUTED, 1.32); im.crop((0, 0, W, y + 66)).save(sys.argv[1])
