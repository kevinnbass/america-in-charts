#!/usr/bin/env python3
"""Draws CARD__v2.png from tables/5_same_house_in_a_mans_pay_1975_2025.tsv: python3 -IB build/card_v2/draw.py OUT.png
Needs Python 3 and Pillow. No network."""
import csv, functools, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parents[2]; FONTS = ROOT / 'build/fonts'
PAPER, INK, INK2, MUTED, LINE, ACC, ACCT = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20'
W, M, CW = 2000, 90, 1820          # width, margin, width of the text
@functools.lru_cache(64)
def font(name, size, *axes): f = ImageFont.truetype(str(FONTS / name), size); f.set_variation_by_axes(list(axes)); return f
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
            if len(q) <= len(L): hi = mid; L = q
            else: lo = mid
    return L
T = {int(r['year']): r for r in csv.DictReader(open(ROOT / 'tables/5_same_house_in_a_mans_pay_1975_2025.tsv', encoding='utf-8'), delimiter='\t')}
V = {y: float(T[y]['same_house_in_pay_1975_is_1']) for y in range(1975, 2026, 5)}; last = T[2025]
shown = {y: f'{v:.1f}' + (' times' if y != 1975 else '') for y, v in V.items()}
TOP = 'Same house. Twice as much of a man’s pay as in 1975.'
BELOW = 'Price of the same houses, measured in a man’s full-time pay. 1975 counts as 1.'
FOOT = (f"Since 1975, adjusted for inflation: price times {float(last['price_times_1975_after_inflation']):.1f}, his pay times {float(last['pay_times_1975_after_inflation']):.1f}. "
        f"For new houses of one kind the Census index gives {float(last['new_house_of_one_kind_in_pay_1975_is_1']):.1f}, not {V[2025]:.1f}. "
        'Source: Federal Housing Finance Agency, houses sold or refinanced again; Census Bureau, Table P-38, median pay before tax.')
im = Image.new('RGB', (W, 4000), PAPER); d = ImageDraw.Draw(im); y = 78
def text(t, f, fill, lh):
    global y
    for l in lines(t, f): d.text((M, y), l, font=f, fill=fill); y += round(f.size * lh)
def rule():
    global y
    d.rectangle([M, y, W - M, y + 3], fill=LINE); y += 4
text(TOP, serif(104), INK, 1.08); y += 16; text(BELOW, inter(50), INK2, 1.3); y += 24; rule(); y += 28
bar, step, lab = 56, 24, 50; fv = inter(lab + 4, 700); room = max(fv.getlength(s) for s in shown.values()) + 30
for year, v in V.items():
    on = year == 2025; text(str(year), inter(lab, 600 if on else 500), ACCT if on else INK, 1.25); w = (CW - room) * v / max(V.values()); y += 4
    d.rectangle([M, y, M + w, y + bar], fill=ACC if on else INK2); d.text((M + w + 22, y + bar / 2), shown[year], font=fv, fill=INK, anchor='lm'); y += bar + step
rule(); y += 22; text(FOOT, inter(48), MUTED, 1.32)
im.crop((0, 0, W, y + 66)).save(sys.argv[1])
