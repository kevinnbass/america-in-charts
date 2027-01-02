#!/usr/bin/env python3
"""python3 -IB build/draw_v2.py OUT.png   draws CARD__v2.png from tables/5_income_tax_by_size_of_income_2023.tsv and compares the two, pixel for pixel (needs Pillow)."""
import csv, os, sys
from PIL import Image, ImageChops, ImageDraw, ImageFont
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PAPER, INK, INK2, MUTED, LINE, ACC, ACCT = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20'
W, M, CW = 2000, 90, 1820        # width, margin, width of the text
BAR, STEP, LAB = 74, 34, 54      # height of a bar, space under it, letters of a label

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
    with open(f'{ROOT}/tables/5_income_tax_by_size_of_income_2023.tsv', encoding='utf-8') as f: T = {r['income']: {k: float(v) for k, v in r.items() if k.startswith('percent')} for r in csv.DictReader(f, delimiter='\t')}
    T.pop('All returns'); high = T.pop('$200,000 and more'); orange = ('$200,000 to $500,000', '$500,000 and more'); p = lambda r, k: f"{r['percent_of_' + k]:.1f}%"
    im = Image.new('RGB', (W, 9000), PAPER); d = ImageDraw.Draw(im); y = 78
    def text(t, f, fill, lh):
        nonlocal y
        for l in lines(t, f): d.text((M, y), l, font=f, fill=fill); y += round(f.size * lh)
    def rule():
        nonlocal y; d.rectangle([M, y, W - M, y + 3], fill=LINE); y += 4
    text(f"{p(high, 'returns')} of tax returns carried {p(high, 'tax')} of the federal income tax", font('newsreader.woff2', 104, 650, 72), INK, 1.08); y += 16
    text('All individual income tax returns for 2023, by size of income. Orange: incomes of $200,000 or more.', inter(50), INK2, 1.3); y += 24; rule(); y += 28
    shown = {k: p(r, 'tax') + ' of the tax' for k, r in T.items()}; fv = inter(LAB + 4, 700); room = max(map(fv.getlength, shown.values())) + 30; most = max(r['percent_of_tax'] for r in T.values())
    for k, r in T.items():
        on = k in orange; text(f"{k}: {p(r, 'returns')} of all returns", inter(LAB, 600 if on else 500), ACCT if on else INK, 1.25); y += 4; w = (CW - room) * r['percent_of_tax'] / most
        d.rectangle([M, y, M + w, y + BAR], fill=ACC if on else INK2)
        d.text((M + w + 22, y + BAR / 2), shown[k], font=fv, fill=INK, anchor='lm'); y += BAR + STEP
    rule(); y += 22
    text(f"The orange returns reported {p(high, 'income')} of all adjusted gross income. The tax is the income tax alone, without payroll taxes. IRS estimates from samples. Source: IRS, Statistics of Income, Table 1.1, March 2026.", inter(48), MUTED, 1.32)
    im = im.crop((0, 0, W, y + 66)); im.save(out); c = Image.open(f'{ROOT}/CARD__v2.png').convert('RGB')
    same = c.size == im.size and ImageChops.difference(c, im).getbbox() is None; print('card v2:', 'PASS' if same else 'FAIL, other pixels than CARD__v2.png'); return not same

if __name__ == '__main__':
    if len(sys.argv) != 2 or sys.argv[1].startswith('-'): sys.exit(__doc__)
    sys.exit(main(sys.argv[1]))
