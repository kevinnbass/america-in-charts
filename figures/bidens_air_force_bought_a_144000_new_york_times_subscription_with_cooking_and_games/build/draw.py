#!/usr/bin/env python3
"""python3 -IB build/draw.py OUT.png : draws CARD.png again from tables/contracts_budget_year_2022.tsv (needs Pillow)."""
import csv, functools, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parents[1]
PAPER, INK, INK2, MUTED, LINE, ACC, ACCT = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20'
W, M, CW = 2000, 90, 1820

@functools.lru_cache(64)
def font(name, size, *axes): f = ImageFont.truetype(str(ROOT / 'build/fonts' / name), size); f.set_variation_by_axes(list(axes)); return f
def inter(size, weight=400): return font('inter.woff2', size, min(32, max(14, size)), weight)
def serif(size, weight=650): return font('newsreader.woff2', size, weight, 72)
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
            if len(q) <= len(L) and max(f.getlength(l) for l in q) <= mid: hi = mid; L = q
            else: lo = mid
    return L

im = Image.new('RGB', (W, 9000), PAPER); d = ImageDraw.Draw(im); y = 78
def text(t, f, fill, lh):
    global y
    for l in lines(t, f): d.text((M, y), l, font=f, fill=fill); y += round(f.size * lh)
def rule():
    global y
    d.rectangle([M, y, W - M, y + 3], fill=LINE); y += 4

TOP = 'New York Times’ top federal agency customer in 2022: Biden’s Air Force'
FOOT = 'Money committed, after cancellations. Congress buys separately and isn’t counted. The Air Force signed; the Pentagon’s Military Community & Family Policy office funded it. Source: USAspending.gov.'
LABEL = {'Department of the Air Force': 'Air Force: “NYT DIGITAL NEWSPAPER, COOKING, AND GAMES SUBSCRIPTION”', 'Securities and Exchange Commission': 'Securities and Exchange Commission, for legal notices',
         'Executive Office of the President': 'White House (Executive Office of the President)', 'Department of the Army': 'Army, for West Point', 'Departmental Offices': 'Treasury Department', 'Department of State': 'State Department',
         'Bureau of the Fiscal Service': 'Consumer Financial Protection Bureau, through Treasury', 'Offices, Boards and Divisions': 'Justice Department'}
cents = {}
for r in csv.DictReader(open(ROOT / 'tables/contracts_budget_year_2022.tsv', encoding='utf-8'), delimiter='\t'): cents[r['signed by']] = cents.get(r['signed by'], 0) + round(float(r['dollars']) * 100)
ROWS = [(LABEL.get(k, k), f'${v / 100:,.0f}', v / 100) for k, v in sorted(cents.items(), key=lambda t: -t[1])]
BELOW = f'Agency contracts signed or renewed with the Times in budget year 2022 (October 2021 to September 2022): ${sum(cents.values()) / 100:,.0f} in all'
POINT, LAB, BAR, STEP = 0, 50, 56, 24

text(TOP, serif(104), INK, 1.08); y += 16; text(BELOW, inter(50), INK2, 1.3); y += 24; rule(); y += 28
fv = inter(LAB + 4, 700); room = max(fv.getlength(s) for _, s, _ in ROWS) + 30; big = max(v for _, _, v in ROWS)
for i, (label, shown, v) in enumerate(ROWS):
    on = i == POINT; text(label, inter(LAB, 600 if on else 500), ACCT if on else INK, 1.25); y += 4
    w = max(4, (CW - room) * v / big); d.rectangle([M, y, M + w, y + BAR], fill=ACC if on else INK2)
    d.text((M + w + 22, y + BAR / 2), shown, font=fv, fill=INK, anchor='lm'); y += BAR + STEP
rule(); y += 22; text(FOOT, inter(48), MUTED, 1.32)
im.crop((0, 0, W, y + 66)).save(sys.argv[1])
