#!/usr/bin/env python3
"""python3 -IB build/draw_v2.py OUT.png   draws CARD__v2.png from sources/ and compares the two, pixel for pixel (needs Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, NEVER, FOURTH, nyu
from PIL import Image, ImageChops, ImageDraw, ImageFont
PAPER, INK, INK2, MUTED, LINE, ACC, ACCT = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20'
W, M, CW = 2000, 90, 1820        # width, margin, width of the text
BAR, STEP, LAB = 44, 16, 48      # height of a bar, space under it, letters of a label

def font(name, size, *axes):
    f = ImageFont.truetype(f'{ROOT}/build/fonts/{name}', size); f.set_variation_by_axes(list(axes)); return f
def inter(size, weight=400): return font('inter.woff2', size, min(32, max(14, size)), weight)
def wrap(text, f, width):
    out = []
    for part in text.split('\n'):
        cur = ''
        for w in part.split():
            t = (cur + ' ' + w).strip()
            if f.getlength(t) <= width: cur = t
            else: out.append(cur); cur = w
        out.append(cur)
    return out
def lines(text, f):
    """as few lines as fit, and those as even as they get"""
    L = wrap(text, f, CW); lo, hi = CW * .5, CW
    if len(L) > 1 and '\n' not in text:
        for _ in range(10):
            mid = (lo + hi) / 2; q = wrap(text, f, mid)
            if len(q) <= len(L) and max(map(f.getlength, q)) <= mid: hi = mid; L = q
            else: lo = mid
    return L

def main(out):
    b, g = nyu(NEVER), nyu(NEVER, 'girls'); p = lambda v: f'{v:.0f}%'; top = max(b, key=b.get); first, last = FOURTH[0], FOURTH[-1]
    assert b[last] > 50        # the title
    im = Image.new('RGB', (W, 9000), PAPER); d = ImageDraw.Draw(im); y = 78
    def text(t, f, fill, lh):
        nonlocal y
        for l in lines(t, f): d.text((M, y), l, font=f, fill=fill); y += round(f.size * lh)
    def rule():
        nonlocal y; d.rectangle([M, y, W - M, y + 3], fill=LINE); y += 4
    text('More than half of twelfth-grade boys never go out on a date', font('newsreader.woff2', 104, 650, 72), INK, 1.08); y += 16
    text(f'Share who say so in a national U.S. school survey, every fourth year: {p(b[first])} in {first}, {p(b[last])} in {last}', inter(50), INK2, 1.3); y += 24; rule(); y += 28
    fv = inter(LAB + 4, 700); room = max(fv.getlength(p(b[t])) for t in FOURTH) + 30; most = max(b[t] for t in FOURTH)
    for t in FOURTH:
        on = t == last; text(str(t), inter(LAB, 600 if on else 500), ACCT if on else INK, 1.25); y += 4; w = (CW - room) * b[t] / most
        d.rectangle([M, y, M + w, y + BAR], fill=ACC if on else INK2)
        d.text((M + w + 22, y + BAR / 2), p(b[t]), font=fv, fill=INK, anchor='lm'); y += BAR + STEP
    rule(); y += 22
    text(f'They answer "Never" to "how often do you go out with a date". Girls: {p(g[first])} in {first}, {p(g[last])} in {last}. Highest year for boys: {p(b[top])} in {top}. The 2020 survey stopped in March.\nSource: Monitoring the Future, University of Michigan; yearly numbers by Vishal Singh, New York University, September 15, 2026.', inter(48), MUTED, 1.32)
    im = im.crop((0, 0, W, y + 66)); im.save(out); c = Image.open(f'{ROOT}/CARD__v2.png').convert('RGB')
    same = c.size == im.size and ImageChops.difference(c, im).getbbox() is None; print('card v2:', 'PASS' if same else 'FAIL, other pixels than CARD__v2.png'); return not same

if __name__ == '__main__':
    if len(sys.argv) != 2 or sys.argv[1].startswith('-'): sys.exit(__doc__)
    sys.exit(main(sys.argv[1]))
