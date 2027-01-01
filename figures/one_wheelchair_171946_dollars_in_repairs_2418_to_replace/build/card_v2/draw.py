#!/usr/bin/env python3
"""Draws CARD__v2.png from sources/audit_2023_table_2.tsv and sources/audit_2023_case.tsv: python3 -IB build/card_v2/draw.py OUT.png (needs Pillow)."""
import csv, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parents[2]
PAPER, INK, INK2, MUTED, LINE, ACC, ACCT = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20'
W, M, CW = 2000, 90, 1820
def tsv(n):
    with open(ROOT / 'sources' / n, encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
def font(name, size, *axes): f = ImageFont.truetype(str(ROOT / 'build/fonts' / name), size); f.set_variation_by_axes(list(axes)); return f
def inter(size, weight=400): return font('inter.woff2', size, min(32, max(14, size)), weight)
def serif(size, weight=650): return font('newsreader.woff2', size, weight, 72)
def wrap(text, f, width):
    out, cur = [], ''
    for w in text.split():
        t = (cur + ' ' + w).strip()
        if f.getlength(t) <= width: cur = t
        else: out.append(cur); cur = w
    out.append(cur); return out if max(map(f.getlength, out)) <= width else None
def lines(text, f, width):
    """as few lines as fit, and those as even as they get"""
    L = wrap(text, f, width); lo, hi = width * .5, width
    if len(L) > 1:
        for _ in range(10):
            mid = (lo + hi) / 2; q = wrap(text, f, mid)
            if q and len(q) <= len(L): hi = mid; L = q
            else: lo = mid
    return L
CASE = {r['what']: r['value'] for r in tsv('audit_2023_case.tsv')}; PAID, PRICE = int(CASE['paid by Medicare']), int(CASE['cost to replace the wheelchair'])
KINDS = [(r['type_of_repair'], int(r['repairs_billed']), int(r['paid_by_medicare'])) for r in tsv('audit_2023_table_2.tsv')]
NAMED = [k for k in KINDS if k[0] != 'Other']
assert sum(p for *_, p in KINDS) == PAID and len(NAMED) == 9 and all(p > PRICE for *_, p in NAMED) and min(NAMED, key=lambda k: k[2])[0] == 'Tire'      # the title and the line under it
MORE = {'Expandable controller': ' (power unit)', 'Nonexpandable controller': ' (power unit)', 'Other': ' (arm pads, footplates, labor and more)'}
ROWS = [(f'{k}{MORE.get(k, "")}: {n} billed', p, False) for k, n, p in KINDS] + [('Replacing the chair, auditors say', PRICE, True)]
im = Image.new('RGB', (W, 9000), PAPER); d = ImageDraw.Draw(im); y = 78
def text(t, f, fill, lh):
    global y
    for l in lines(t, f, CW): d.text((M, y), l, font=f, fill=fill); y += round(f.size * lh)
def rule():
    global y
    d.rectangle([M, y, W - M, y + 3], fill=LINE); y += 4
text(f'Medicare paid ${PAID:,} to repair one wheelchair. Replacing it: ${PRICE:,}.', serif(104), INK, 1.08); y += 16
text(f'Nine kinds of repair each cost more than ${PRICE:,}, even the tires. Paid to one company, {CASE["first month of the repairs"]} through {CASE["last month of the repairs"]}.', inter(50), INK2, 1.3); y += 24; rule(); y += 28
BAR, STEP, LAB = 44, 16, 48; fv = inter(LAB + 4, 700); room = max(fv.getlength(f'${v:,}') for _, v, _ in ROWS) + 30; top = max(v for _, v, _ in ROWS)
for label, v, on in ROWS:
    text(label, inter(LAB, 600 if on else 500), ACCT if on else INK, 1.25); w = max(4, (CW - room) * v / top); y += 4
    d.rectangle([M, y, M + w, y + BAR], fill=ACC if on else INK2); d.text((M + w + 22, y + BAR / 2), f'${v:,}', font=fv, fill=INK, anchor='lm'); y += BAR + STEP
rule(); y += 22
text(f'The auditors didn’t judge whether the repairs were needed. They took ${PRICE:,} from Medicare’s price list of October 2021, which prices tilt-and-recline seats separately. Source: HHS inspector general, audit A-09-22-03003, July 2023, pages 6, 8 and 9; Medicare price list.', inter(48), MUTED, 1.32)
if len(sys.argv) != 2: sys.exit(__doc__)
im.crop((0, 0, W, y + 66)).save(sys.argv[1])
