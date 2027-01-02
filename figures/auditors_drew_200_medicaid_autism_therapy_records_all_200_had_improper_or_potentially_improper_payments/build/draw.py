#!/usr/bin/env python3
"""python3 -IB build/draw.py OUT.png   draws CARD.png from tables/1_findings.tsv and compares the two, pixel for pixel (needs Pillow)."""
import csv, sys
from pathlib import Path
from PIL import Image, ImageChops, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parent.parent
PAPER, INK, INK2, MUTED, LINE, ACC, ACCT = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20'
W, M, CW = 2000, 90, 1820        # width, margin, width of the text
BAR, STEP, LAB = 56, 24, 50      # height of a bar, space under it, letters of a label
TOP = 'Auditors pulled 200 Medicaid autism therapy records. None came back clean.'
BELOW = 'Records with each finding, out of 100 from Indiana and 100 from Colorado'
FOOT = 'Source: HHS inspector general, audits of Indiana (December 2024) and Colorado (February 2026). A record is one child’s therapy for one month and can have several findings. Most, not all, children who get this therapy in Colorado have an autism diagnosis. Providers the inspector general was investigating were left out.'
def font(name, size, *axes):
    f = ImageFont.truetype(str(ROOT / 'build/fonts' / name), size); f.set_variation_by_axes(list(axes)); return f
def inter(size, weight=400): return font('inter.woff2', size, min(32, max(14, size)), weight)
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
    if len(L) > 1:
        for _ in range(10):
            mid = (lo + hi) / 2; q = wrap(text, f, mid)
            if len(q) <= len(L) and max(map(f.getlength, q)) <= mid: hi = mid; L = q
            else: lo = mid
    return L
def main(out):
    with open(ROOT / 'tables/1_findings.tsv', encoding='utf-8') as f: T = [(r['finding'], int(r['both_of_200'])) for r in csv.DictReader(f, delimiter='\t')]
    im = Image.new('RGB', (W, 9000), PAPER); d = ImageDraw.Draw(im); y = 78
    def text(t, f, fill, lh):
        nonlocal y
        for l in lines(t, f): d.text((M, y), l, font=f, fill=fill); y += round(f.size * lh)
    def rule():
        nonlocal y; d.rectangle([M, y, W - M, y + 3], fill=LINE); y += 4
    text(TOP, font('newsreader.woff2', 104, 650, 72), INK, 1.08); y += 16; text(BELOW, inter(50), INK2, 1.3); y += 24; rule(); y += 28
    whole = max(v for _, v in T); shown = [f'{v} of 200' if i == 0 else str(v) for i, (_, v) in enumerate(T)]; fv = inter(LAB + 4, 700); room = max(map(fv.getlength, shown)) + 30
    for i, (name, v) in enumerate(T):
        text(name, inter(LAB, 500 if i else 600), INK if i else ACCT, 1.25); y += 4; w = (CW - room) * v / whole
        d.rectangle([M, y, M + w, y + BAR], fill=INK2 if i else ACC); d.text((M + w + 22, y + BAR / 2), shown[i], font=fv, fill=INK, anchor='lm'); y += BAR + STEP
    rule(); y += 22; text(FOOT, inter(48), MUTED, 1.32)
    im = im.crop((0, 0, W, y + 66)); im.save(out); c = Image.open(ROOT / 'CARD.png').convert('RGB')
    same = c.size == im.size and ImageChops.difference(c, im).getbbox() is None; print('card:', 'PASS' if same else 'FAIL, other pixels than CARD.png'); return not same
if __name__ == '__main__':
    if len(sys.argv) != 2 or sys.argv[1].startswith('-'): sys.exit(__doc__)
    sys.exit(main(sys.argv[1]))
