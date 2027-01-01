#!/usr/bin/env python3
"""python3 -IB build/draw_v2.py OUT.png   draws CARD__v2.png from tables/ (needs Pillow)."""
import csv, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parents[1]
rows = lambda n: list(csv.DictReader(open(ROOT / 'tables' / n, encoding='utf-8'), delimiter='\t'))
PAPER, INK, INK2, MUTED, LINE, ACC, ACCT = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20'
W, M, CW = 2000, 90, 1820        # width, margin, width of the text
BAR, STEP, LAB = 56, 24, 50      # height of a bar, space under it, letters of a label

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
    R = rows('4_every_fourth_year_2024_to_2004.tsv'); new = R[0]
    hours = next(r for r in rows('3_hours_and_jobs_2024.tsv') if r['what'] == 'hours of all of them together')
    ratio, share = round(int(new['men']) / int(new['women'])), round(float(hours['men_percent']))
    bars = [(f"{r['year']}, {k}", int(r[k]), k == 'men') for r in R for k in ('men', 'women')]
    im = Image.new('RGB', (W, 9000), PAPER); d = ImageDraw.Draw(im); y = 78
    def text(t, f, fill, lh):
        nonlocal y
        for l in lines(t, f): d.text((M, y), l, font=f, fill=fill); y += round(f.size * lh)
    def rule():
        nonlocal y; d.rectangle([M, y, W - M, y + 3], fill=LINE); y += 4
    text(f'Work kills {ratio} men for every woman in America', font('newsreader.woff2', 104, 650, 72), INK, 1.08); y += 16
    text(f"People killed on the job, every fourth year from {new['year']} back to {R[-1]['year']}", inter(50), INK2, 1.3); y += 24; rule(); y += 28
    fv = inter(LAB + 4, 700); room = max(fv.getlength(f'{v:,}') for _, v, _ in bars) + 30; top = max(v for _, v, _ in bars)
    for label, v, men in bars:
        text(label, inter(LAB, 600 if men else 500), ACCT if men else INK, 1.25); y += 4; w = (CW - room) * v / top
        d.rectangle([M, y, M + w, y + BAR], fill=ACC if men else INK2)
        d.text((M + w + 22, y + BAR / 2), f'{v:,}', font=fv, fill=INK, anchor='lm'); y += BAR + STEP
    rule(); y += 22
    text(f'Men work {share}% of the hours (Census Bureau, 2024). Murders and suicides at work count, too. Source: Bureau of Labor Statistics, Census of Fatal Occupational Injuries; 2024 as printed by the AFL-CIO, April 2026.', inter(48), MUTED, 1.32)
    im.crop((0, 0, W, y + 66)).save(out)

if __name__ == '__main__':
    if len(sys.argv) != 2 or sys.argv[1].startswith('-'): sys.exit(__doc__)
    main(sys.argv[1])
