#!/usr/bin/env python3
"""python3 -IB build/draw_v2.py OUT.png   draws CARD__v2.png from tables/5_payments_by_month_of_the_meals.tsv and compares the two, pixel for pixel (needs Pillow)."""
import csv, os, sys
from PIL import Image, ImageChops, ImageDraw, ImageFont
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PAPER, INK, INK2, MUTED, LINE, ACC, ACCT = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20'
W, M, CW = 2000, 90, 1820        # width, margin, width of the text
BAR, STEP, LAB = 44, 16, 48      # height of a bar, space under it, letters of a label
TITLE = 'Minnesota told the FBI it suspected fraud, then paid the suspect again'
UNDER = 'What Minnesota paid the nonprofit Feeding Our Future for the meals it claimed to have served in each month of 2021. Red: April, when the state told the FBI, and after.'
EVENT = {'April': 'April: the state tells the FBI that it suspects fraud', 'August': 'August: the state sends complaints about the nonprofit to the nonprofit'}
FOOT = ('Months are those of the meals. Payment came later. July to December add up to about $70 million. The state paid $98.4 million, some of it for earlier meals, from July 2021 until it stopped in January 2022. '
        'It had stopped once before, on March 31, 2021, and began again on April 30, after a judge called that "a real problem." Payments, not losses. '
        'Source: Minnesota Office of the Legislative Auditor, June 13, 2024, pages 14, 15, 88, 89, 93 and 94. Months read off the line in its chart.')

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
    with open(f'{ROOT}/tables/5_payments_by_month_of_the_meals.tsv', encoding='utf-8') as f: T = [(r['month'], float(r['dollars']), r['on_the_card']) for r in csv.DictReader(f, delimiter='\t') if r['year'] == '2021']
    im = Image.new('RGB', (W, 9000), PAPER); d = ImageDraw.Draw(im); y = 78
    def text(t, f, fill, lh):
        nonlocal y
        for l in lines(t, f): d.text((M, y), l, font=f, fill=fill); y += round(f.size * lh)
    def rule():
        nonlocal y; d.rectangle([M, y, W - M, y + 3], fill=LINE); y += 4
    text(TITLE, font('newsreader.woff2', 104, 650, 72), INK, 1.08); y += 16
    text(UNDER, inter(50), INK2, 1.3); y += 24; rule(); y += 28
    fv = inter(LAB + 4, 700); room = max(fv.getlength(s) for _, _, s in T) + 30; most = max(v for _, v, _ in T)
    for i, (month, v, shown) in enumerate(T):
        red = i >= 3; text(EVENT.get(month, month), inter(LAB, 600 if red else 500), ACCT if red else INK, 1.25); y += 4      # red from April on
        w = (CW - room) * v / most; d.rectangle([M, y, M + w, y + BAR], fill=ACC if red else INK2)
        d.text((M + w + 22, y + BAR / 2), shown, font=fv, fill=INK, anchor='lm'); y += BAR + STEP
    rule(); y += 22; text(FOOT, inter(48), MUTED, 1.32)
    im = im.crop((0, 0, W, y + 66)); im.save(out); c = Image.open(f'{ROOT}/CARD__v2.png').convert('RGB')
    same = c.size == im.size and ImageChops.difference(c, im).getbbox() is None; print('card v2:', 'PASS' if same else 'FAIL, other pixels than CARD__v2.png'); return not same

if __name__ == '__main__':
    if len(sys.argv) != 2 or sys.argv[1].startswith('-'): sys.exit(__doc__)
    sys.exit(main(sys.argv[1]))
