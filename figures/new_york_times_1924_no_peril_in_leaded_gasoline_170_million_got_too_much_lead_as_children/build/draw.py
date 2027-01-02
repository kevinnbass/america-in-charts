#!/usr/bin/env python3
"""Draws CARD.png from tables/share_by_birth_years.tsv: python3 -IB build/draw.py OUT.png (Python 3 and Pillow)."""
import csv, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parents[1]
PAPER, INK, INK2, MUTED, LINE, ACC, ACCT = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20'
W, M, CW = 2000, 90, 1820
TOP = 'The Times: “No Peril to Public.” A generation got too much lead'
BELOW = 'Estimated share of Americans alive in 2015 who had too much lead in their blood as small children'
ROWS = list(csv.DictReader(open(ROOT / 'tables/share_by_birth_years.tsv', encoding='utf-8', newline=''), delimiter='\t'))
BARS = [r for r in ROWS if r['on_the_card'] == 'a bar']; REST = [float(r['percent_as_the_study_prints_it']) for r in ROWS if r['on_the_card'] != 'a bar']
FOOT = ('The New York Times headline, November 1924: “No Peril to Public Seen in Ethyl Gas.” It reported a finding of the federal Bureau of Mines. Ethyl gas was leaded gasoline. '
        'Too much: above 5 micrograms per deciliter, the level of concern in 2015. Born before 1976: worked out from leaded gasoline use. '
        f'Born 2001 to 2015: {min(REST)}% to {max(REST)}%. Source: PNAS study, March 7, 2022, table 2; headline as quoted in The Nation, 2000.')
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
def lines(text, f, width):
    """as few lines as fit, and those as even as they get"""
    L = wrap(text, f, width); lo, hi = width * .5, width
    if len(L) > 1:
        for _ in range(10):
            mid = (lo + hi) / 2; q = wrap(text, f, mid)
            if len(q) <= len(L): hi = mid; L = q
            else: lo = mid
    return L
im = Image.new('RGB', (W, 9000), PAPER); d = ImageDraw.Draw(im); y = 78
def text(t, f, fill, lh):
    global y
    for l in lines(t, f, CW): d.text((M, y), l, font=f, fill=fill); y += round(f.size * lh)
def rule():
    global y
    d.rectangle([M, y, W - M, y + 3], fill=LINE); y += 4
text(TOP, serif(104), INK, 1.08); y += 16; text(BELOW, inter(50), INK2, 1.3); y += 24; rule(); y += 28
bold = inter(52, 700); room = max(bold.getlength(r['percent_as_the_study_prints_it'] + '%') for r in BARS) + 30; most = max(float(r['percent_as_the_study_prints_it']) for r in BARS)
for r in BARS:
    v = r['percent_as_the_study_prints_it']; on = 1951 <= int(r['born'][:4]) <= 1976      # in red: born 1951 to 1980
    text('Born ' + r['born'], inter(48, 600 if on else 500), ACCT if on else INK, 1.25); y += 4; w = (CW - room) * float(v) / most
    d.rectangle([M, y, M + w, y + 44], fill=ACC if on else INK2); d.text((M + w + 22, y + 22), v + '%', font=bold, fill=INK, anchor='lm'); y += 60
rule(); y += 22; text(FOOT, inter(48), MUTED, 1.32)
im.crop((0, 0, W, y + 66)).save(sys.argv[1])
