"""draw.py OUT.png : draws CARD.png from tables/filed_abroad_2025.tsv. Needs Pillow."""
import csv
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parents[1]
TOP = 'America still files the most patents abroad. China is third.'
BELOW = 'Patent applications filed at foreign patent offices in 2025, by where the applicant is based: the top 10 countries'
FOOT = 'Applications, not granted patents. WIPO gives the U.S. number as “at least.” Source: World Intellectual Property Organization (WIPO), World Intellectual Property Indicators 2026, page 12.'
PAPER, INK, INK2, MUTED, LINE, ACC, ACCT = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20'
W, M, CW = 2000, 90, 1820                       # width of the card, its margin, the width of the text
BAR, STEP, LABEL = 56, 24, 50                   # height of a bar, space under it, size of its label


def font(name, size, *axes):
    f = ImageFont.truetype(str(ROOT/'build/fonts'/name), size)
    f.set_variation_by_axes(list(axes))
    return f


def inter(size, weight=400):
    return font('inter.woff2', size, min(32, max(14, size)), weight)


def serif(size):
    return font('newsreader.woff2', size, 650, 72)


def wrap(text, f, width):
    out, cur = [], ''
    for w in text.split():
        t = (cur+' '+w).strip()
        if f.getlength(t) <= width:
            cur = t
        else:
            out.append(cur)
            cur = w
    return out+[cur]


def lines(text, f):
    """as few lines as fit, and those as even as they get"""
    best = wrap(text, f, CW)
    lo, hi = CW*.5, CW
    if len(best) > 1:
        for _ in range(10):
            mid = (lo+hi)/2
            q = wrap(text, f, mid)
            if len(q) <= len(best) and max(f.getlength(x) for x in q) <= mid:
                hi, best = mid, q
            else:
                lo = mid
    return best


def draw(table=ROOT/'tables/filed_abroad_2025.tsv'):
    with open(table, encoding='utf-8', newline='') as h:
        rows = [(r['country'], int(r['filed_abroad'])) for r in csv.DictReader(h, delimiter='\t')]
    im = Image.new('RGB', (W, 4000), PAPER)
    d = ImageDraw.Draw(im)
    y = 78

    def text(t, f, fill, step):
        nonlocal y
        for x in lines(t, f):
            d.text((M, y), x, font=f, fill=fill)
            y += round(f.size*step)

    def rule():
        nonlocal y
        d.rectangle([M, y, W-M, y+3], fill=LINE)
        y += 4

    text(TOP, serif(104), INK, 1.08)
    y += 16
    text(BELOW, inter(50), INK2, 1.3)
    y += 24
    rule()
    y += 28
    number = inter(LABEL+4, 700)
    room = max(number.getlength(f'{v:,}') for _, v in rows)+30
    most = max(v for _, v in rows)
    for name, v in rows:
        us = name == 'United States'
        text(name, inter(LABEL, 600 if us else 500), ACCT if us else INK, 1.25)
        w = (CW-room)*v/most
        y += 4
        d.rectangle([M, y, M+w, y+BAR], fill=ACC if us else INK2)
        d.text((M+w+22, y+BAR/2), f'{v:,}', font=number, fill=INK, anchor='lm')
        y += BAR+STEP
    rule()
    y += 22
    text(FOOT, inter(48), MUTED, 1.32)
    return im.crop((0, 0, W, y+66))


if __name__ == '__main__':
    if len(sys.argv) != 2 or sys.argv[1].startswith('-'):
        sys.exit(__doc__)
    draw().save(sys.argv[1])
