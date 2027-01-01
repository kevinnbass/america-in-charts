#!/usr/bin/env python3
"""Draws CARD__v2.png, the Senate's vote of August 19, 1954, from tables/senate_vote_of_august_19_1954.tsv (Python 3 and Pillow).
  python3 -IB build/draw_v2.py OUT.png"""
import csv, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parents[1]
PAPER, INK, INK2, MUTED, LINE, ACC, ACCT = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20'
W, M, CW = 2000, 90, 1820
TOP = '79 to 0 to outlaw the Communist Party. Still on the books.'
BELOW = 'The Senate’s final vote on the Communist Control Act, August 19, 1954'
FOOT = ('16 of the 17 not voting were announced as yes. The House passed it the same day, 265 to 2. Still on the books: sections 841 to 844 of title 50, U.S. Code, 2024 edition. '
        'Source: Congressional Record, August 19, 1954, pages 15121 and 15236; parties: Senate Historical Office and congress-legislators.')
def font(name, size, *axes): f = ImageFont.truetype(str(ROOT / 'build/fonts' / name), size); f.set_variation_by_axes(list(axes)); return f
def inter(size, weight=400): return font('inter.woff2', size, min(32, max(14, size)), weight)
def serif(size, weight=650): return font('newsreader.woff2', size, weight, 72)
def wrap(text, f, width):
    out, cur = [], ''
    for w in text.split():
        t = (cur + ' ' + w).strip()
        if f.getlength(t) <= width: cur = t
        else: out.append(cur); cur = w
    out.append(cur); return out if max(f.getlength(l) for l in out) <= width else None
def lines(text, f, width):
    """as few lines as fit, and those as even as they get"""
    L = wrap(text, f, width); lo, hi = width * .5, width
    if len(L) > 1:
        for _ in range(10):
            mid = (lo + hi) / 2; q = wrap(text, f, mid)
            if q and len(q) <= len(L): hi = mid; L = q
            else: lo = mid
    return L
def main(out):
    with open(ROOT / 'tables/senate_vote_of_august_19_1954.tsv', encoding='utf-8') as t: rows = [(r['group'], int(r['senators'])) for r in csv.DictReader(t, delimiter='\t')]
    im = Image.new('RGB', (W, 4000), PAPER); d = ImageDraw.Draw(im); y = 78; top = max(n for _, n in rows)
    def text(y, t, f, fill, lh):
        for l in lines(t, f, CW): d.text((M, y), l, font=f, fill=fill); y += round(f.size * lh)
        return y
    def rule(y): d.rectangle([M, y, W - M, y + 3], fill=LINE); return y + 4
    y = text(y, TOP, serif(104), INK, 1.08) + 16; y = text(y, BELOW, inter(50), INK2, 1.3) + 24; y = rule(y) + 28
    fv = inter(58, 700); room = max(fv.getlength(str(n)) for _, n in rows) + 30
    for label, n in rows:
        yes = label.endswith('voting yes'); y = text(y, label, inter(54, 600 if yes else 500), ACCT if yes else INK, 1.25) + 4; w = max(4, (CW - room) * n / top)
        d.rectangle([M, y, M + w, y + 74], fill=ACC if yes else INK2); d.text((M + w + 22, y + 37), str(n), font=fv, fill=INK, anchor='lm'); y += 108
    y = rule(y) + 22; y = text(y, FOOT, inter(48), MUTED, 1.32); im.crop((0, 0, W, y + 66)).save(out)
if __name__ == '__main__': main(sys.argv[1])
