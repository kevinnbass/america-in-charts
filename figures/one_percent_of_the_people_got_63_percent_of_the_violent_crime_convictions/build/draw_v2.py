#!/usr/bin/env python3
"""python3 -IB build/draw_v2.py OUT.png   draws CARD__v2.png from tables/7_four_groups.tsv and compares the two, pixel for pixel (needs Pillow)."""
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

LABELS = {'3 or more': 'three or more convictions each', '2': 'two each', '1': 'one each', '0': 'none'}      # from the top bar down

def main(out):
    with open(f'{ROOT}/tables/7_four_groups.tsv', encoding='utf-8') as f: T = {r['violent_convictions_a_person']: (float(r['percent_of_the_people']), float(r['percent_of_the_convictions']), int(r['people'])) for r in csv.DictReader(f, delimiter='\t')}
    with open(f'{ROOT}/tables/4_if_everybody_stopped_after.tsv', encoding='utf-8') as f: stop = next(float(r['percent_of_all_convictions']) for r in csv.DictReader(f, delimiter='\t') if r['stopped_after_conviction_number'] == '3')
    im = Image.new('RGB', (W, 9000), PAPER); d = ImageDraw.Draw(im); y = 78
    def text(t, f, fill, lh):
        nonlocal y
        for l in lines(t, f): d.text((M, y), l, font=f, fill=fill); y += round(f.size * lh)
    def rule():
        nonlocal y; d.rectangle([M, y, W - M, y + 3], fill=LINE); y += 4
    top = T['3 or more']
    text(f'{top[0]:.0f}% of people had {top[1]:.0f}% of violent convictions. {T["0"][0]:.0f}% had none.', font('newsreader.woff2', 104, 650, 72), INK, 1.08); y += 16
    text(f"Each bar: the group's share of all violent convictions from 1973 to 2004. Counted: {T['all'][2] / 1e6:.1f} million people born in Sweden from 1958 to 1980 and living there at 15", inter(50), INK2, 1.3); y += 24; rule(); y += 28
    show = {k: f'{T[k][1]:.1f}%' if T[k][1] else '0%' for k in LABELS}
    fv = inter(LAB + 4, 700); room = max(map(fv.getlength, show.values())) + 30; most = max(T[k][1] for k in LABELS)
    for k, words in LABELS.items():
        on = k == '3 or more'; text(f'{T[k][0]:.1f}% of the people: {words}', inter(LAB, 600 if on else 500), ACCT if on else INK, 1.25); y += 4; w = max(4, (CW - room) * T[k][1] / most)
        d.rectangle([M, y, M + w, y + BAR], fill=ACC if on else INK2)
        d.text((M + w + 22, y + BAR / 2), show[k], font=fv, fill=INK, anchor='lm'); y += BAR + STEP
    rule(); y += 22
    text(f'Convictions, not crimes. Sexual crimes are not counted. A stop after the third conviction could prevent at most {stop:.0f}% of the convictions, by our count from the same table. Source: Falk and others, 2014, table 2.', inter(48), MUTED, 1.32)
    im = im.crop((0, 0, W, y + 66)); im.save(out); c = Image.open(f'{ROOT}/CARD__v2.png').convert('RGB')
    same = c.size == im.size and ImageChops.difference(c, im).getbbox() is None; print('card v2:', 'PASS' if same else 'FAIL, other pixels than CARD__v2.png'); return not same

if __name__ == '__main__':
    if len(sys.argv) != 2 or sys.argv[1].startswith('-'): sys.exit(__doc__)
    sys.exit(main(sys.argv[1]))
