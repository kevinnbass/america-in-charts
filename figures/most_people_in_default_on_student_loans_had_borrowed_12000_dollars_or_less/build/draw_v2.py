#!/usr/bin/env python3
"""python3 -IB build/draw_v2.py OUT.png   draws CARD__v2.png from tables/ and compares the two, pixel for pixel (needs Pillow)."""
import csv, os, sys
from PIL import Image, ImageChops, ImageDraw, ImageFont
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PAPER, INK, INK2, MUTED, LINE, ACC, ACCT = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20'
W, M, CW = 2000, 90, 1820        # width, margin, width of the text
BAR, STEP, LAB = 74, 34, 54      # height of a bar, space under it, letters of a label

def font(name, size, *axes):
    f = ImageFont.truetype(f'{ROOT}/build/fonts/{name}', size); f.set_variation_by_axes(list(axes)); return f
def inter(size, weight=400): return font('inter.woff2', size, min(32, max(14, size)), weight)
def table(name):
    with open(f'{ROOT}/tables/{name}', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t'))
def wrap(text, f, width):
    out = []; cur = ''
    for w in text.split():
        t = (cur + ' ' + w).strip()
        if f.getlength(t) <= width: cur = t
        else: out.append(cur); cur = w
    return out + [cur]
def lines(text, f):
    """as few lines as fit, and those as even as they get; a text with its own line breaks keeps them"""
    if '\n' in text: return [l for part in text.split('\n') for l in wrap(part, f, CW)]
    L = wrap(text, f, CW); lo, hi = CW * .5, CW
    if len(L) > 1:
        for _ in range(10):
            mid = (lo + hi) / 2; q = wrap(text, f, mid)
            if len(q) <= len(L) and max(map(f.getlength, q)) <= mid: hi = mid; L = q
            else: lo = mid
    return L

def main(out):
    T = [(r['debt_when_repayment_began'], int(r['percent_of_all_defaults_within_3_years'])) for r in table('9_defaults_by_debt_when_repayment_began.tsv')]
    of_2019 = table('1_in_default_2019_by_sum_borrowed.tsv')[0]
    im = Image.new('RGB', (W, 9000), PAPER); d = ImageDraw.Draw(im); y = 78
    def text(t, f, fill, lh):
        nonlocal y
        for l in lines(t, f): d.text((M, y), l, font=f, fill=fill); y += round(f.size * lh)
    def rule():
        nonlocal y; d.rectangle([M, y, W - M, y + 3], fill=LINE); y += 4
    text('Nearly two-thirds of student loan defaults were on debts under $10,000', font('newsreader.woff2', 104, 650, 72), INK, 1.08); y += 16
    text('Share of all defaults on federal loans within three years, by debt when repayment began. Borrowers who entered repayment in fiscal year 2011.', inter(50), INK2, 1.3); y += 24; rule(); y += 28
    fv = inter(LAB + 4, 700); room = max(fv.getlength(f'{v}%') for _, v in T) + 30; most = max(v for _, v in T)
    for k, (label, v) in enumerate(T):
        on = k < 2; text(label[0].upper() + label[1:], inter(LAB, 600 if on else 500), ACCT if on else INK, 1.25); y += 4; w = (CW - room) * v / most      # the two sizes under $10,000 in colour
        d.rectangle([M, y, M + w, y + BAR], fill=ACC if on else INK2)
        d.text((M + w + 22, y + BAR / 2), f'{v}%', font=fv, fill=INK, anchor='lm'); y += BAR + STEP
    rule(); y += 22
    text(f'Shares rounded, as printed. Another count, of the borrowers in default at the end of 2019: {of_2019["percent_of_people_in_default"]}% had originally borrowed {of_2019["originally_borrowed"]}.\n'
         'Sources: White House Council of Economic Advisers, July 2016, page 42; Education Department, Federal Register, January 11, 2023, page 1910.', inter(48), MUTED, 1.32)
    im = im.crop((0, 0, W, y + 66)); im.save(out); c = Image.open(f'{ROOT}/CARD__v2.png').convert('RGB')
    same = c.size == im.size and ImageChops.difference(c, im).getbbox() is None; print('card v2:', 'PASS' if same else 'FAIL, other pixels than CARD__v2.png'); return not same

if __name__ == '__main__':
    if len(sys.argv) != 2 or sys.argv[1].startswith('-'): sys.exit(__doc__)
    sys.exit(main(sys.argv[1]))
