#!/usr/bin/env python3
"""Draws CARD__v2.png from tables/3_who_lives_longer_193_countries_2023.tsv and tables/4_countries_by_gap.tsv (Python 3 and Pillow).
  python3 -IB build/card_v2/draw.py OUT.png           draws the card and says whether it has the same pixels as CARD__v2.png; exit 1 if not"""
import csv, sys
from pathlib import Path
from PIL import Image, ImageChops, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parents[2]
PAPER, INK, INK2, MUTED, LINE, ACC, ACCT = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20'
W, M, CW = 2000, 90, 1820          # width of the card, margin, width of the text
def font(name, size, *axes): f = ImageFont.truetype(str(ROOT/'build/fonts'/name), size); f.set_variation_by_axes(list(axes)); return f
def inter(size, weight=400): return font('inter.woff2', size, min(32, max(14, size)), weight)
def table(n): return list(csv.DictReader(open(ROOT/'tables'/n, encoding='utf-8', newline=''), delimiter='\t'))
def wrap(text, f, width):
    out = []
    for para in text.split('\n'):
        cur = ''
        for w in para.split():
            t = (cur + ' ' + w).strip()
            if f.getlength(t) <= width: cur = t
            else: out.append(cur); cur = w
        out.append(cur)
    return out if max(f.getlength(l) for l in out) <= width else None
def lines(text, f):
    """as few lines as fit, and those as even as they get"""
    L = wrap(text, f, CW); lo, hi = CW * .5, CW
    if len(L) > 1 and '\n' not in text:
        for _ in range(10):
            mid = (lo + hi) / 2; q = wrap(text, f, mid)
            if q and len(q) <= len(L): hi = mid; L = q
            else: lo = mid
    return L
T = table('3_who_lives_longer_193_countries_2023.tsv'); G = table('4_countries_by_gap.tsv')
def who(g): return {r['country'] for r in T if r['who_lives_longer'] == g}
BARS = [('men live longer', 'Men live longer'), ('women, less than 2 years', 'Women live up to 2 years longer (Togo, Nigeria, Niger, Qatar, Bahrain)'),
        ('women, 2 to 4 years', 'Women live 2 to 4 years longer'), ('women, 4 to 6 years', 'Women live 4 to 6 years longer (the United States is here)'),
        ('women, 6 to 8 years', 'Women live 6 to 8 years longer'), ('women, 8 to 10 years', 'Women live 8 to 10 years longer'),
        ('women, more than 10 years', 'Women live more than 10 years longer (Russia, Ukraine, Palestine)')]
V = [len(who(g)) for g, _ in BARS]
# what the words of the card say
assert sum(V) == len(T) == 193 and V[0] == 0 and {'Hong Kong, China (SAR)', 'Palestine, State of'} <= {r['country'] for r in T}
assert who(BARS[1][0]) == {'Togo', 'Nigeria', 'Niger', 'Qatar', 'Bahrain'} and 'United States' in who(BARS[3][0]) and who(BARS[6][0]) == {'Russian Federation', 'Ukraine', 'Palestine, State of'}
late = {r['who_lives_longer']: int(r['countries_report_2026_figures_2025']) for r in G}; assert late['men live longer'] == 0 and sum(late.values()) == 193
im = Image.new('RGB', (W, 9000), PAPER); d = ImageDraw.Draw(im); y = 78
def text(t, f, fill, lh):
    global y
    for l in lines(t, f): d.text((M, y), l, font=f, fill=fill); y += round(f.size * lh)
def rule():
    global y
    d.rectangle([M, y, W - M, y + 3], fill=LINE); y += 4
text(f'Men outlive women in {V[0]} of {len(T)} countries', font('newsreader.woff2', 104, 650, 72), INK, 1.08); y += 16
text('Life expectancy at birth in 2023: who lives longer, and by how many years', inter(50), INK2, 1.3); y += 24
rule(); y += 28
fv = inter(58, 700); room = max(fv.getlength(f'{v} countries') for v in V) + 30
for (g, label), v in zip(BARS, V):
    on = g == 'men live longer'; text(label, inter(54, 600 if on else 500), ACCT if on else INK, 1.25); y += 4
    w = max(4, (CW - room) * v / max(V)); d.rectangle([M, y, M + w, y + 74], fill=ACC if on else INK2); d.text((M + w + 22, y + 37), f'{v} countries', font=fv, fill=INK, anchor='lm'); y += 108
rule(); y += 22
text('All 193 countries ranked in the UN’s table, Hong Kong and the State of Palestine among them. The 2026 report has women ahead in all 193, too.\nSource: UN Development Programme, Human Development Report 2025, table 4.', inter(48), MUTED, 1.32)
im = im.crop((0, 0, W, y + 66)); im.save(sys.argv[1])
c = Image.open(ROOT/'CARD__v2.png').convert('RGB'); same = c.size == im.size and ImageChops.difference(c, im).getbbox() is None
print('card v2: PASS, the same pixels' if same else 'card v2: FAIL, other pixels'); sys.exit(not same)
