#!/usr/bin/env python3
"""python3 -IB build/draw_v2.py OUT.png   draws CARD__v2.png from tables/7_five_years_a_bar.tsv and compares the two, pixel for pixel (needs Pillow)."""
import csv, os, sys
from PIL import Image, ImageChops, ImageDraw, ImageFont
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PAPER, INK, INK2, MUTED, LINE = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0'
W, M, CW = 2000, 90, 1820        # width, margin, width of the text
BAR, STEP, LAB = 44, 16, 48      # height of a bar, space under it, letters of a label

def font(name, size, *axes):
    f = ImageFont.truetype(f'{ROOT}/build/fonts/{name}', size); f.set_variation_by_axes(list(axes)); return f
def inter(size, weight=400): return font('inter.woff2', size, min(32, max(14, size)), weight)
def wrap(text, f, width):
    out = []; cur = ''
    for w in text.split():
        t = (cur + ' ' + w).strip()
        if f.getlength(t) <= width: cur = t
        else: out.append(cur); cur = w
    return out + [cur]
def lines(text, f):
    """as few lines as fit, and those as even as they get"""
    L = wrap(text, f, CW); lo, hi = CW * .5, CW
    if len(L) > 1:
        for _ in range(10):
            mid = (lo + hi) / 2; q = wrap(text, f, mid)
            if len(q) <= len(L) and max(map(f.getlength, q)) <= mid: hi = mid; L = q
            else: lo = mid
    return L

def main(out):
    with open(f'{ROOT}/tables/7_five_years_a_bar.tsv', encoding='utf-8') as f: T = [(r['years'], int(r['murders_minus_estimated_clearances'])) for r in csv.DictReader(f, delimiter='\t')]
    bars, total = T[:-1], T[-1][1]; assert sum(v for _, v in bars) == total
    im = Image.new('RGB', (W, 9000), PAPER); d = ImageDraw.Draw(im); y = 78
    def text(t, f, fill, lh):
        nonlocal y
        for l in lines(t, f): d.text((M, y), l, font=f, fill=fill); y += round(f.size * lh)
    def rule():
        nonlocal y; d.rectangle([M, y, W - M, y + 3], fill=LINE); y += 4
    text(f'Police never cleared an estimated {round(total, -3):,} American murders since 1965', font('newsreader.woff2', 104, 650, 72), INK, 1.08); y += 16
    text('Estimated murders minus police clearances, five years a bar.', inter(50), INK2, 1.3); y += 24; rule(); y += 28
    fv = inter(LAB + 4, 700); room = max(fv.getlength(f'{v:,}') for _, v in bars) + 30; most = max(v for _, v in bars)
    for years, v in bars:
        text(years, inter(LAB, 500), INK, 1.25); y += 4; w = (CW - room) * v / most
        d.rectangle([M, y, M + w, y + BAR], fill=INK2)
        d.text((M + w + 22, y + BAR / 2), f'{v:,}', font=fv, fill=INK, anchor='lm'); y += BAR + STEP
    rule(); y += 22
    text(f'The bars add up to {total:,}. Clearances of older murders are subtracted, except those made in 2021: the FBI made no table for that year. Cleared doesn’t mean convicted. Source: Murder Accountability Project, from FBI data, August 2026.', inter(48), MUTED, 1.32)
    im = im.crop((0, 0, W, y + 66)); im.save(out); c = Image.open(f'{ROOT}/CARD__v2.png').convert('RGB')
    same = c.size == im.size and ImageChops.difference(c, im).getbbox() is None; print('card v2:', 'PASS' if same else 'FAIL, other pixels than CARD__v2.png'); return not same

if __name__ == '__main__':
    if len(sys.argv) != 2 or sys.argv[1].startswith('-'): sys.exit(__doc__)
    sys.exit(main(sys.argv[1]))
