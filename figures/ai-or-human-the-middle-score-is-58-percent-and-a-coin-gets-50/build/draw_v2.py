#!/usr/bin/env python3
"""Draws CARD__v2.png, how many of the tests ended at each share of right guesses, from tables/5_scores_by_ten_points.tsv
and the row "all tests" of tables/3_counts.tsv (Python 3 and Pillow).
  python3 -IB build/draw_v2.py OUT.png     draws it and says whether it has the same pixels as CARD__v2.png"""
import csv, sys
from pathlib import Path
from PIL import Image, ImageChops, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parents[1]
PAPER, INK, INK2, MUTED, LINE, ACC, ACCT = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20'
W, M, CW = 2000, 90, 1820


def table(name):
    with open(ROOT / 'tables' / name, encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))


ALL = next(r for r in table('3_counts.tsv') if r['group'] == 'all tests')
tests, below, mid = int(ALL['tests']), int(ALL['below_50']), int(float(ALL['middle_score']) + .5)
ROWS = []
for r in table('5_scores_by_ten_points.tsv'):
    lo, hi, n = int(r['share_right'].split()[0]), int(r['share_right'].split()[2].rstrip('%')), int(r['tests'])
    ROWS.append((f"{r['share_right']} right" + (' (the middle score is here)' if lo <= float(ALL['middle_score']) < hi + 1 else ''), n, lo < 50))
assert sum(n for _, n, _ in ROWS) == tests and sum(n for _, n, on in ROWS if on) == below and ALL['exactly_50'] == '3'
TOP = f'AI or human? Middle score: {mid}%.\nA coin gets 50%.'
BELOW = f'How many of {tests} blind tests ended at each share of right guesses. In {below} tests, in orange, the score was under 50%.'
FOOT = (f'50 to 59% includes three tests at exactly 50%. “Right” is as each paper counts it. In at least two of the {below}, an undecided answer '
        f'counted as wrong. Readers, texts and AI models differ. Source: our count of {tests} published tests, 2022 to 2026, each named in our public repository.')


def font(name, size, *axes):
    f = ImageFont.truetype(str(ROOT / 'build/fonts' / name), size); f.set_variation_by_axes(list(axes)); return f


def inter(size, weight=400): return font('inter.woff2', size, min(32, max(14, size)), weight)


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


def lines(text, f, width):
    """as few lines as fit, and those as even as they get"""
    L = wrap(text, f, width); lo, hi = width * .5, width
    if len(L) > 1 and '\n' not in text:
        for _ in range(10):
            m = (lo + hi) / 2; q = wrap(text, f, m)
            if q and len(q) <= len(L): hi = m; L = q
            else: lo = m
    return L


im = Image.new('RGB', (W, 9000), PAPER); d = ImageDraw.Draw(im); y = 78


def text(t, f, fill, lh):
    global y
    for l in lines(t, f, CW): d.text((M, y), l, font=f, fill=fill); y += round(f.size * lh)


def rule():
    global y
    d.rectangle([M, y, W - M, y + 3], fill=LINE); y += 4


text(TOP, font('newsreader.woff2', 104, 650, 72), INK, 1.08); y += 16; text(BELOW, inter(50), INK2, 1.3); y += 24; rule(); y += 28
said = lambda n: f'{n} test' + ('' if n == 1 else 's')
fv = inter(58, 700); room = max(fv.getlength(said(n)) for _, n, _ in ROWS) + 30; most = max(n for _, n, _ in ROWS)
for label, n, on in ROWS:
    text(label, inter(54, 600 if on else 500), ACCT if on else INK, 1.25); y += 4; w = (CW - room) * n / most
    d.rectangle([M, y, M + w, y + 74], fill=ACC if on else INK2); d.text((M + w + 22, y + 37), said(n), font=fv, fill=INK, anchor='lm'); y += 74 + 34
rule(); y += 22; text(FOOT, inter(48), MUTED, 1.32)
im = im.crop((0, 0, W, y + 66)); im.save(sys.argv[1])
card = Image.open(ROOT / 'CARD__v2.png').convert('RGB')
same = card.size == im.size and ImageChops.difference(card, im).getbbox() is None
print('card v2: PASS, the same pixels as CARD__v2.png' if same else 'card v2: FAIL, not the pixels of CARD__v2.png'); sys.exit(not same)
