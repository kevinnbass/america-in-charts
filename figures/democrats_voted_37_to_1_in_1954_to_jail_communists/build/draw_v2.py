#!/usr/bin/env python3
"""Draws CARD__v2.png, the House vote of August 19, 1954, from tables/count_by_party_aug_19_1954.tsv (Python 3 and Pillow).
  python3 -IB build/draw_v2.py OUT.png"""
import csv, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parents[1]
PAPER, INK, INK2, MUTED, LINE, ACC, ACCT = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20'
W, M, CW = 2000, 90, 1820
N = {(r['party'], r['vote']): int(r['members']) for r in csv.DictReader(open(ROOT / 'tables/count_by_party_aug_19_1954.tsv', encoding='utf-8'), delimiter='\t')}
TOP = 'Only one Democrat and one Republican voted against outlawing the Communist Party'
BELOW = f"The House, August 19, 1954: {N['All', 'yes']} to {N['All', 'no']} for the final text of the Communist Control Act"
FOOT = (f"{N['All', 'not voting']} members didn't vote: {N['Democrat', 'not voting']} Democrats and {N['Republican', 'not voting']} Republicans.\n"
        'Source: Congressional Record, August 19, 1954, pages 15236 and 15237.\nParties: Voteview.')
ROWS = [('Democrats, yes', N['Democrat', 'yes'], False), ('Republicans, yes', N['Republican', 'yes'], False), ('Independent, yes', N['Independent', 'yes'], False),
        ('Democrat, no: Abraham Multer of New York', N['Democrat', 'no'], True), ('Republican, no: Usher Burdick of North Dakota', N['Republican', 'no'], True)]
assert sum(v for _, v, _ in ROWS) == N['All', 'yes or no']
def font(name, size, *axes): f = ImageFont.truetype(str(ROOT / 'build/fonts' / name), size); f.set_variation_by_axes(list(axes)); return f
def inter(size, weight=400): return font('inter.woff2', size, min(32, max(14, size)), weight)
def serif(size, weight=650): return font('newsreader.woff2', size, weight, 72)
def wrap(text, f, width):
    out = []
    for para in text.split('\n'):
        cur = ''
        for w in para.split():
            t = (cur + ' ' + w).strip()
            if f.getlength(t) <= width: cur = t
            else: out.append(cur); cur = w
        out.append(cur)
    return out if max(f.getlength(l) for l in out) <= width else None
def lines(text, f, width):
    """as few lines as fit, and those as even as they get"""
    L = wrap(text, f, width); lo, hi = width * .5, width
    if len(L) > 1 and '\n' not in text:
        for _ in range(10):
            mid = (lo + hi) / 2; q = wrap(text, f, mid)
            if q and len(q) <= len(L): hi = mid; L = q
            else: lo = mid
    return L
im = Image.new('RGB', (W, 9000), PAPER); d = ImageDraw.Draw(im); y = 78
def text(t, f, fill, lh):
    global y
    for l in lines(t, f, CW): d.text((M, y), l, font=f, fill=fill); y += round(f.size * lh)
def rule():
    global y
    d.rectangle([M, y, W - M, y + 3], fill=LINE); y += 4
text(TOP, serif(104), INK, 1.08); y += 16; text(BELOW, inter(50), INK2, 1.3); y += 24; rule(); y += 28
fv = inter(58, 700); room = max(fv.getlength(str(v)) for _, v, _ in ROWS) + 30; most = max(v for _, v, _ in ROWS)
for label, v, on in ROWS:
    text(label, inter(54, 600 if on else 500), ACCT if on else INK, 1.25); y += 4; w = (CW - room) * v / most
    d.rectangle([M, y, M + w, y + 74], fill=ACC if on else INK2); d.text((M + w + 22, y + 37), str(v), font=fv, fill=INK, anchor='lm'); y += 74 + 34
rule(); y += 22; text(FOOT, inter(48), MUTED, 1.32)
im.crop((0, 0, W, y + 66)).save(sys.argv[1])
