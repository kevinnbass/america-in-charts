#!/usr/bin/env python3
"""python3 -IB build/draw_v2.py OUT.png   draws CARD__v2.png from tables/6_14_states.tsv and compares the two, pixel for pixel (needs Pillow)."""
import csv, os, sys
from PIL import Image, ImageChops, ImageDraw, ImageFont
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PAPER, INK, INK2, MUTED, LINE, ACC, ACCT = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20'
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
    with open(f'{ROOT}/tables/6_14_states.tsv', encoding='utf-8') as f: T = list(csv.DictReader(f, delimiter='\t'))
    total = T.pop(); V = [int(r['dollars']) for r in T]; million = lambda r: f"${int(r['dollars']) / 1e6:.1f} million"
    assert sum(V) == int(total['dollars']), 'the rows do not add up to the printed total'
    back = int(total['federal_dollars_collected']); guess = sum(r['estimate'] == 'yes' for r in T)
    im = Image.new('RGB', (W, 9000), PAPER); d = ImageDraw.Draw(im); y = 78
    def text(t, f, fill, lh):
        nonlocal y
        for l in lines(t, f): d.text((M, y), l, font=f, fill=fill); y += round(f.size * lh)
    def rule():
        nonlocal y; d.rectangle([M, y, W - M, y + 3], fill=LINE); y += 4
    text(f'{len(T)} states paid to insure dead people', font('newsreader.woff2', 104, 650, 72), INK, 1.08); y += 16
    text(f'Medicaid money to health plans for members who had already died, by state and years audited. {guess} of the {len(T)} sums are estimates.', inter(50), INK2, 1.3); y += 24; rule(); y += 28
    fv = inter(LAB + 4, 700); room = max(fv.getlength(million(r)) for r in T) + 30
    for r, v in zip(T, V):
        text(f"{r['state']}, {r['first_year']} to {r['last_year']}", inter(LAB, 600), ACCT, 1.25); y += 4; w = (CW - room) * v / max(V)
        d.rectangle([M, y, M + w, y + BAR], fill=ACC)
        d.text((M + w + 22, y + BAR / 2), million(r), font=fv, fill=INK, anchor='lm'); y += BAR + STEP
    rule(); y += 22
    text(f'Together {million(total)}. The federal government had ${back / 1e6:.0f} million of it back by November 2022. The years differ, so this is no ranking. Not in it: four newer audits, and the national estimate of $207.5 million for the year to June 2022. Source: HHS Office of Inspector General, A-04-21-09005, November 2023, page 5.', inter(48), MUTED, 1.32)
    im = im.crop((0, 0, W, y + 66)); im.save(out); c = Image.open(f'{ROOT}/CARD__v2.png').convert('RGB')
    same = c.size == im.size and ImageChops.difference(c, im).getbbox() is None; print('card v2:', 'PASS' if same else 'FAIL, other pixels than CARD__v2.png'); return not same

if __name__ == '__main__':
    if len(sys.argv) != 2 or sys.argv[1].startswith('-'): sys.exit(__doc__)
    sys.exit(main(sys.argv[1]))
