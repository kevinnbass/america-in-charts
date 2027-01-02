#!/usr/bin/env python3
"""Draws CARD__v2.png from tables/3_social_security_tax_line_in_2025_dollars.tsv (Python 3 and Pillow):
  python3 -IB build/card_v2/draw.py OUT.png     draws the card and compares it with CARD__v2.png, pixel for pixel"""
import csv, sys
from pathlib import Path
from PIL import Image, ImageChops, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parents[2]
PAPER, INK, INK2, MUTED, LINE, ACC, ACCT = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20'
W, M, CW = 2000, 90, 1820
YEARS = (1984, 1990, 1995, 2000, 2005, 2010, 2015, 2020, 2025)
LABEL = {1984: '1984, first year of the tax, line set at $25,000', 2025: '2025, line still at $25,000'}
TOP = 'Congress let inflation eat two thirds\nof the Social Security tax line'
BELOW = 'What the $25,000 income line for a single person was worth, in 2025 dollars. Above the line, part of the Social Security check can be taxed.'
FOOT = 'Income here means other income, tax-free interest and half of the Social Security. Source: U.S. Code, title 26, section 86; yearly consumer price index, Minneapolis Fed. Our arithmetic.'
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
def lines(text, f):
    """as few lines as fit, and those as even as they get"""
    L = wrap(text, f, CW); lo, hi = CW * .5, CW
    if len(L) > 1 and '\n' not in text:
        for _ in range(10):
            mid = (lo + hi) / 2; q = wrap(text, f, mid)
            if q and len(q) <= len(L): hi = mid; L = q
            else: lo = mid
    return L
def draw():
    with open(ROOT / 'tables/3_social_security_tax_line_in_2025_dollars.tsv', encoding='utf-8') as f: T = {int(r['year']): float(r['line_in_2025_dollars']) for r in csv.DictReader(f, delimiter='\t')}
    im = Image.new('RGB', (W, 9000), PAPER); d = ImageDraw.Draw(im); y = 78
    def text(t, f, fill, lh):
        nonlocal y
        for l in lines(t, f): d.text((M, y), l, font=f, fill=fill); y += round(f.size * lh)
    def rule():
        nonlocal y
        d.rectangle([M, y, W - M, y + 3], fill=LINE); y += 4
    text(TOP, serif(104), INK, 1.08); y += 16; text(BELOW, inter(50), INK2, 1.3); y += 24; rule(); y += 28
    bh, step, lab = 74, 34, 54; fv = inter(lab + 4, 700); shown = {k: f'${T[k]:,.0f}' for k in YEARS}; room = max(fv.getlength(s) for s in shown.values()) + 30; top = max(T[k] for k in YEARS)
    for k in YEARS:
        on = k == YEARS[-1]; text(LABEL.get(k, str(k)), inter(lab, 600 if on else 500), ACCT if on else INK, 1.25); w = (CW - room) * T[k] / top; y += 4
        d.rectangle([M, y, M + w, y + bh], fill=ACC if on else INK2); d.text((M + w + 22, y + bh / 2), shown[k], font=fv, fill=INK, anchor='lm'); y += bh + step
    rule(); y += 22; text(FOOT, inter(48), MUTED, 1.32)
    return im.crop((0, 0, W, y + 66))
if __name__ == '__main__':
    if len(sys.argv) != 2 or sys.argv[1].startswith('-'): sys.exit(__doc__)
    a = draw(); a.save(sys.argv[1]); b = Image.open(ROOT / 'CARD__v2.png').convert('RGB')
    same = a.size == b.size and ImageChops.difference(a, b).getbbox() is None; print('card v2: PASS' if same else 'card v2: FAIL, other pixels than CARD__v2.png'); sys.exit(not same)
