#!/usr/bin/env python3
"""python3 -IB build/draw_v2.py OUT.png   draws CARD__v2.png from tables/by_year.tsv and compares the two, pixel for pixel (needs Pillow)."""
import csv, os, sys
from PIL import Image, ImageChops, ImageDraw, ImageFont
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PAPER, INK, INK2, MUTED, LINE, ACC, ACCT = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20'
W, M, CW = 2000, 90, 1820        # width, margin, width of the text
BAR, STEP, LAB = 56, 24, 50      # height of a bar, space under it, letters of a label
YEARS = [*range(1980, 2026, 5), 2026]
MORE = {2010: ', after the raise to $7.25 in 2009', 2026: ', January to November'}


def font(name, size, *axes):
    f = ImageFont.truetype(f'{ROOT}/build/fonts/{name}', size)
    f.set_variation_by_axes(list(axes))
    return f


def inter(size, weight=400):
    return font('inter.woff2', size, min(32, max(14, size)), weight)


def wrap(text, f, width):
    out = []
    for para in text.split('\n'):
        cur = ''
        for w in para.split():
            t = (cur + ' ' + w).strip()
            if f.getlength(t) <= width:
                cur = t
            else:
                out.append(cur)
                cur = w
        out.append(cur)
    return out


def lines(text, f):
    """as few lines as fit, and those as even as they get"""
    L = wrap(text, f, CW)
    lo, hi = CW * .5, CW
    if len(L) > 1 and '\n' not in text:
        for _ in range(10):
            mid = (lo + hi) / 2
            q = wrap(text, f, mid)
            if len(q) <= len(L) and max(map(f.getlength, q)) <= mid:
                hi, L = mid, q
            else:
                lo = mid
    return L


def main(out):
    with open(f'{ROOT}/tables/by_year.tsv', encoding='utf-8', newline='') as f:
        V = {int(r['year']): r['of_100_hourly_workers'] for r in csv.DictReader(f, delimiter='\t')}
    im = Image.new('RGB', (W, 9000), PAPER)
    d = ImageDraw.Draw(im)
    y = 78

    def text(t, f, fill, lh):
        nonlocal y
        for l in lines(t, f):
            d.text((M, y), l, font=f, fill=fill)
            y += round(f.size * lh)

    def rule():
        nonlocal y
        d.rectangle([M, y, W - M, y + 3], fill=LINE)
        y += 4

    text('Only 1 in 100 hourly workers is paid $7.25 or less', font('newsreader.woff2', 104, 650, 72), INK, 1.08)
    y += 16
    text('Of 100 hourly workers, how many were paid the federal minimum wage of the time or less', inter(50), INK2, 1.3)
    y += 24
    rule()
    y += 28
    fv = inter(LAB + 4, 700)
    room = max(fv.getlength(V[t]) for t in YEARS) + 30
    most = max(float(V[t]) for t in YEARS)
    for t in YEARS:
        on = t in (1980, 2026)
        text(f'{t}{MORE.get(t, "")}', inter(LAB, 600 if on else 500), ACCT if on else INK, 1.25)
        y += 4
        w = (CW - room) * float(V[t]) / most
        d.rectangle([M, y, M + w, y + BAR], fill=ACC if on else INK2)
        d.text((M + w + 22, y + BAR / 2), V[t], font=fv, fill=INK, anchor='lm')
        y += BAR + STEP
    rule()
    y += 22
    text('Every fifth year and 2026. Tips not counted. 30 States and D.C. set a higher minimum.\nSource: Congressional Research Service, RL33401, Table 4 (to 2005); Census Bureau, Current Population Survey, our count (from 2010).', inter(48), MUTED, 1.32)
    im = im.crop((0, 0, W, y + 66))
    im.save(out)
    c = Image.open(f'{ROOT}/CARD__v2.png').convert('RGB')
    same = c.size == im.size and ImageChops.difference(c, im).getbbox() is None
    print('card v2:', 'PASS' if same else 'FAIL, other pixels than CARD__v2.png')
    return not same


if __name__ == '__main__':
    if len(sys.argv) != 2 or sys.argv[1].startswith('-'):
        sys.exit(__doc__)
    sys.exit(main(sys.argv[1]))
