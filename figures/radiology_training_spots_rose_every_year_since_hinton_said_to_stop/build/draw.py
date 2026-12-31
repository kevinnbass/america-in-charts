"""Draws CARD.png: radiology training spots offered in America's residency match, one bar a year, from tables/spots.tsv.
python3 -IB build/draw.py OUT.png      (needs pillow; the fonts lie in build/fonts)"""
import csv
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parents[1]
PAPER, INK, INK2, MUTED, LINE, ACC, ACCT = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20'
W, M, CW = 2000, 90, 1820
TOP = '2016: \u201cPeople should stop training radiologists now.\u201d They never stopped.'
BELOW = 'Geoffrey Hinton, the \u201cgodfather of AI,\u201d said it. The number of radiology training spots offered in America\u2019s residency match has gone up every year since.'
FOOT = 'Diagnostic and interventional radiology together. Diagnostic alone: {a:,} in 2016, {b:,} in 2017, {c:,} in 2026. Hinton has said since that he meant reading images, not the whole job. Sources: National Resident Matching Program, Results and Data 2020, 2021 and 2026; Chicago Booth Review.'


def font(name, size, *axes):
    f = ImageFont.truetype(str(ROOT/'build/fonts'/name), size)
    f.set_variation_by_axes(list(axes))
    return f


def inter(size, weight=400):
    return font('inter.woff2', size, min(32, max(14, size)), weight)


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


def even(text, f):
    """as few lines as fit, and those as even as they get"""
    best = wrap(text, f, CW)
    lo, hi = CW*.5, CW
    for _ in range(10):
        mid = (lo+hi)/2
        q = wrap(text, f, mid)
        if len(q) <= len(best) and max(f.getlength(x) for x in q) <= mid:
            hi, best = mid, q
        else:
            lo = mid
    return best


rows = list(csv.DictReader((ROOT/'tables/spots.tsv').open(encoding='utf-8'), delimiter='\t'))
diag = {r['year']: int(r['diagnostic']) for r in rows}
im = Image.new('RGB', (W, 9000), PAPER)
d = ImageDraw.Draw(im)
y = 78


def text(t, f, fill, lh):
    global y
    for x in even(t, f):
        d.text((M, y), x, font=f, fill=fill)
        y += round(f.size*lh)


def rule():
    global y
    d.rectangle([M, y, W-M, y+3], fill=LINE)
    y += 4


text(TOP, font('newsreader.woff2', 104, 650, 72), INK, 1.08)
y += 16
text(BELOW, inter(50), INK2, 1.3)
y += 24
rule()
y += 28
fv = inter(52, 700)
room = max(fv.getlength(f"{int(r['spots']):,}") for r in rows)+30
most = max(int(r['spots']) for r in rows)
for r in rows:
    v, first = int(r['spots']), r['year'] == '2016'
    label = {'2016': '2016, the year he said it', '2026': '2026, ten years later'}.get(r['year'], r['year'])
    text(label, inter(48, 500 if first else 600), INK if first else ACCT, 1.25)
    y += 4
    w = (CW-room)*v/most
    d.rectangle([M, y, M+w, y+44], fill=INK2 if first else ACC)
    d.text((M+w+22, y+22), f'{v:,}', font=fv, fill=INK, anchor='lm')
    y += 60
rule()
y += 22
text(FOOT.format(a=diag['2016'], b=diag['2017'], c=diag['2026']), inter(48), MUTED, 1.32)
im.crop((0, 0, W, y+66)).save(sys.argv[1])
