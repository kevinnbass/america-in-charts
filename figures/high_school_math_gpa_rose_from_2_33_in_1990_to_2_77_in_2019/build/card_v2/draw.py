#!/usr/bin/env python3
"""Draws CARD__v2.png from tables/1_math_gpa_every_year.tsv and tables/5_math_scores_2009_and_2019_by_grades.tsv (Python 3 and Pillow).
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
G = {r['class_of']: r['math_gpa_report_of_2022'] for r in table('1_math_gpa_every_year.tsv')}
S = table('5_math_scores_2009_and_2019_by_grades.tsv')
assert [r['graduates'] for r in S if r['differs_significantly_from_2019'] == 'no'] == ['Top quarter by math grades']      # what the foot says
im = Image.new('RGB', (W, 9000), PAPER); d = ImageDraw.Draw(im); y = 78
def text(t, f, fill, lh):
    global y
    for l in lines(t, f): d.text((M, y), l, font=f, fill=fill); y += round(f.size * lh)
def rule():
    global y
    d.rectangle([M, y, W - M, y + 3], fill=LINE); y += 4
text('Math grades went up. Math scores went down.', font('newsreader.woff2', 104, 650, 72), INK, 1.08); y += 16
text(f'The average math grade of American high school graduates rose from {G["2009"]} in 2009 to {G["2019"]} in 2019, on a scale of 4.\nThe bars: their average score on the national 12th grade math test.', inter(50), INK2, 1.3); y += 24
rule(); y += 28
V = [int(r['average_math_score']) for r in S]; fv = inter(54, 700); room = max(fv.getlength(str(v)) for v in V) + 30
for r, v in zip(S, V):
    on = r['class_of'] == '2019'; text(f'{r["graduates"]}, {r["class_of"]}', inter(50, 600 if on else 500), ACCT if on else INK, 1.25); y += 4
    w = (CW - room) * v / max(V); d.rectangle([M, y, M + w, y + 56], fill=ACC if on else INK2); d.text((M + w + 22, y + 28), str(v), font=fv, fill=INK, anchor='lm'); y += 80
rule(); y += 22
text("Scores: graduates who took the test, scale 0 to 300. The top quarter's change is not statistically significant. Against 2005, no quarter differs significantly. The numbers don't say why. Source: National Center for Education Statistics, High School Transcript Study, March 16, 2022.", inter(48), MUTED, 1.32)
im = im.crop((0, 0, W, y + 66)); im.save(sys.argv[1])
c = Image.open(ROOT/'CARD__v2.png').convert('RGB'); same = c.size == im.size and ImageChops.difference(c, im).getbbox() is None
print('card v2: PASS, the same pixels' if same else 'card v2: FAIL, other pixels'); sys.exit(not same)
