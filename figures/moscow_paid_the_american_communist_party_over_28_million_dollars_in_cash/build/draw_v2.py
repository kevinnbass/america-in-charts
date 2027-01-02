#!/usr/bin/env python3
"""Draws CARD__v2.png, the running count as lying bars, from tables/1_running_count_of_soviet_cash.tsv (Python 3 and Pillow).
  python3 -IB build/draw_v2.py OUT.png    draws the card into OUT.png
  python3 -IB build/draw_v2.py --check    draws it in memory and compares it with CARD__v2.png, pixel for pixel; exit 1 on any difference"""
import csv, sys
from pathlib import Path
from PIL import Image, ImageChops, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parent.parent
PAPER, INK, INK2, MUTED, LINE, ACC, ACCT = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20'
W, M, CW = 2000, 90, 1820      # width of the card, margin, width of the text
TITLE = 'Moscow sent America’s Communist Party over $28 million in cash'
BELOW = 'One man picked it up: Jack Childs, an FBI informant. Each bar is the Soviet cash from September 1958 up to that date.'
FOOT = 'Dollars of the day. The article prints no sums between April 1968 and the total. Sums after 1960 may include $50,000 from China. Source: Klehr and Haynes, Studies in Intelligence, March 2022, pages 25 and 34; its notes cite FBI memos.'

def font(name, size, *axes):
    f = ImageFont.truetype(str(ROOT / 'build/fonts' / name), size); f.set_variation_by_axes(list(axes)); return f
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
    L = wrap(text, f, CW); n = len(L); lo, hi = CW * .5, CW
    for _ in range(10 if n > 1 else 0):
        mid = (lo + hi) / 2; q = wrap(text, f, mid)
        if len(q) <= n and max(map(f.getlength, q)) <= mid: hi = mid; L = q
        else: lo = mid
    return L
def rows():
    """label, words beside the bar, dollars, is it the total: all out of the table"""
    with open(ROOT / 'tables/1_running_count_of_soviet_cash.tsv', encoding='utf-8', newline='') as f: T = list(csv.DictReader(f, delimiter='\t'))
    for r in T:
        n, says, total = int(r['dollars_of_the_day']), r['the_article_says'], r['count_as_of'] == 'in all'
        shown = f'{n / 1e6:.2f}'.rstrip('0').rstrip('.') + ' million' if n % 10000 == 0 and n >= 1e6 else f'{n:,}'
        yield 'All that Childs took in' if total else 'By ' + r['count_as_of'], {'some': 'about ', 'more than': 'over '}.get(says, '') + '$' + shown, n, total
def card():
    im = Image.new('RGB', (W, 4000), PAPER); d = ImageDraw.Draw(im); y = 78; R = list(rows())
    def text(t, f, fill, lead):
        nonlocal y
        for l in lines(t, f): d.text((M, y), l, font=f, fill=fill); y += round(f.size * lead)
    def rule():
        nonlocal y
        d.rectangle([M, y, W - M, y + 3], fill=LINE); y += 4
    text(TITLE, serif(104), INK, 1.08); y += 16; text(BELOW, inter(50), INK2, 1.3); y += 24; rule(); y += 28
    value = inter(58, 700); room = max(value.getlength(s) for _, s, _, _ in R) + 30; most = max(n for _, _, n, _ in R)
    for label, shown, n, total in R:
        text(label, inter(54, 600 if total else 500), ACCT if total else INK, 1.25); y += 4; w = (CW - room) * n / most
        d.rectangle([M, y, M + w, y + 74], fill=ACC if total else INK2); d.text((M + w + 22, y + 37), shown, font=value, fill=INK, anchor='lm'); y += 108
    rule(); y += 22; text(FOOT, inter(48), MUTED, 1.32)
    return im.crop((0, 0, W, y + 66))
if __name__ == '__main__':
    if len(sys.argv) != 2: sys.exit(__doc__)
    im = card()
    if sys.argv[1] != '--check': im.save(sys.argv[1]); sys.exit()
    old = Image.open(ROOT / 'CARD__v2.png').convert('RGB'); same = old.size == im.size and ImageChops.difference(old, im).getbbox() is None
    print('card v2:', 'PASS' if same else 'FAIL'); sys.exit(not same)
