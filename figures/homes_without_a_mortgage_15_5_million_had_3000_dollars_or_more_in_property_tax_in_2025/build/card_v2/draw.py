#!/usr/bin/env python3
"""Draws CARD__v2.png from tables/1_property_tax_by_size_of_the_bill_2025.tsv (Python 3 and Pillow): python3 -IB build/card_v2/draw.py OUT.png"""
import csv, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
if len(sys.argv) != 2: sys.exit(__doc__)
ROOT = Path(__file__).resolve().parents[2]
PAPER, INK, INK2, MUTED, LINE, ACC, ACCT = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20'
W, M, CW = 2000, 90, 1820
with open(ROOT / 'tables/1_property_tax_by_size_of_the_bill_2025.tsv', encoding='utf-8') as f:
    HOMES = {r[0]: int(r[1]) for r in list(csv.reader(f, delimiter='\t'))[1:]}
ROWS = ['$3,000 or more', '$2,000 to $2,999', '$1,500 to $1,999', '$800 to $1,499', 'Less than $800', 'No property tax']
assert set(ROWS) == set(HOMES)
def million(n): return f'{n / 1e6:.1f} million'
def font(name, size, *axes):
    f = ImageFont.truetype(str(ROOT / 'build/fonts' / name), size); f.set_variation_by_axes(list(axes)); return f
def inter(size, weight=400): return font('inter.woff2', size, min(32, max(14, size)), weight)
im = Image.new('RGB', (W, 9000), PAPER); d = ImageDraw.Draw(im); y = 78
def text(t, f, fill, lh):
    global y
    for l in t.split('\n'):
        assert f.getlength(l) <= CW, l
        d.text((M, y), l, font=f, fill=fill); y += round(f.size * lh)
def rule():
    global y
    d.rectangle([M, y, W - M, y + 3], fill=LINE); y += 4
text(f"{million(HOMES['$3,000 or more'])} homes, no mortgage,\nstill taxed $3,000 or more", font('newsreader.woff2', 104, 650, 72), INK, 1.08); y += 16
text(f'All {million(sum(HOMES.values()))} American homes that had no mortgage and\nwere lived in by their owners, by property tax bill for 2025', inter(50), INK2, 1.3); y += 24
rule(); y += 28
bold = inter(58, 700); room = max(bold.getlength(million(HOMES[r])) for r in ROWS) + 30
for r in ROWS:
    on = r == '$3,000 or more'; w = (CW - room) * HOMES[r] / max(HOMES.values())
    text(r, inter(54, 600 if on else 500), ACCT if on else INK, 1.25); y += 4
    d.rectangle([M, y, M + w, y + 74], fill=ACC if on else INK2); d.text((M + w + 22, y + 37), million(HOMES[r]), font=bold, fill=INK, anchor='lm'); y += 108
rule(); y += 22
text('Estimates from a survey. These homes are "owned free and clear of debt."\nThe table doesn\'t say whether a loan was ever paid off.\nSource: Census Bureau, American Community Survey 2025,\ntable B25102, October 29, 2026.', inter(48), MUTED, 1.32)
im.crop((0, 0, W, y + 66)).save(sys.argv[1])
