#!/usr/bin/env python3
"""Draws the two pictures of this page again, pixel for pixel (needs Pillow):
  python3 -IB build/draw.py OUT.png      the chart, CARD.png: bars from tables/transparency.tsv, words from build/card.json
  python3 -IB build/draw.py OUT.png 2    the tester's sentence, CARD_2.png: the cut build/passage.png, its yellow places and words from build/card_2.json"""
import csv, functools, json, sys
from pathlib import Path
from PIL import Image, ImageChops, ImageDraw, ImageFont
R = Path(__file__).resolve().parents[1]
PAPER, INK, INK2, MUTED, LINE, ACC, ACCT, YELLOW = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', (255, 226, 122)
W, M, CW = 2000, 90, 1820

@functools.lru_cache(64)
def font(name, size, *axes): f = ImageFont.truetype(str(R / 'build/fonts' / name), size); f.set_variation_by_axes(list(axes)); return f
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
    for _ in range(10 if len(L) > 1 else 0):
        mid = (lo + hi) / 2; q = wrap(text, f, mid)
        if max(f.getlength(l) for l in q) <= mid and len(q) <= len(L): hi = mid; L = q
        else: lo = mid
    return L
class Card:
    def __init__(s): s.im = Image.new('RGB', (W, 9000), PAPER); s.d = ImageDraw.Draw(s.im); s.y = 78
    def text(s, t, f, fill=INK, lh=1.25):
        for l in lines(t, f, CW): s.d.text((M, s.y), l, font=f, fill=fill); s.y += round(f.size * lh)
    def rule(s): s.d.rectangle([M, s.y, W - M, s.y + 3], fill=LINE); s.y += 4
    def panel(s, im, pad=30):
        w = CW - 2 * pad; im = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS); h = im.height + 2 * pad
        s.d.rectangle([M, s.y, W - M, s.y + h], fill=im.getpixel((2, 2)), outline=LINE, width=4); s.im.paste(im, (M + pad, s.y + pad)); s.y += h
    def done(s): return s.im.crop((0, 0, W, s.y + 66))
def chart():
    p = json.loads((R / 'build/card.json').read_text(encoding='utf-8')); T = {r['model']: float(r['transparency_percentile']) for r in csv.DictReader(open(R / 'tables/transparency.tsv', encoding='utf-8'), delimiter='\t')}
    V = [T[r['model']] for r in p['rows']]; bh, step, lab = p['bar_height'], p['bar_gap'], p['label_size']
    c = Card(); c.text(p['top'], serif(104), INK, 1.08); c.y += 16; c.text(p['below'], inter(50), INK2, 1.3); c.y += 24; c.rule(); c.y += 28; fv = inter(lab + 4, 700); room = max(fv.getlength(r['shown']) for r in p['rows']) + 30
    for r, v in zip(p['rows'], V):
        on = bool(r.get('point')); c.text(r['label'], inter(lab, 600 if on else 500), ACCT if on else INK, 1.25); w = max(4, (CW - room) * v / max(V)); c.y += 4
        c.d.rectangle([M, c.y, M + w, c.y + bh], fill=ACC if on else INK2); c.d.text((M + w + 22, c.y + bh / 2), r['shown'], font=fv, fill=INK, anchor='lm'); c.y += bh + step
    c.rule(); c.y += 22; c.text(p['foot'], inter(48), MUTED, 1.32); return c.done()
def sentence():
    p = json.loads((R / 'build/card_2.json').read_text(encoding='utf-8')); im = Image.open(R / 'build/passage.png').convert('RGB')
    lay = Image.new('RGB', im.size, 'white'); d = ImageDraw.Draw(lay)
    for b in p['yellow']: d.rectangle(b, fill=YELLOW)
    c = Card(); c.text(p['top'], inter(60, 600), INK2, 1.2); c.y += 14; c.rule(); c.y += 40; c.panel(ImageChops.multiply(im, lay)); c.y += 48
    c.text(p['below'], serif(84), INK, 1.1); c.y += 14; c.text(p['foot'], inter(48), MUTED, 1.35); return c.done()
if __name__ == '__main__':
    if len(sys.argv) not in (2, 3) or sys.argv[1].startswith('-') or sys.argv[2:] not in ([], ['2']): sys.exit(__doc__)
    (sentence if sys.argv[2:] else chart)().save(sys.argv[1])
