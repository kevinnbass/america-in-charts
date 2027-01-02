#!/usr/bin/env python3
"""Draws CARD__v2.png out of the count: python3 -IB build/card_v2/draw.py OUT.png (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from draw import ACC, ACCT, BOTH, INK, INK2, L, MARK, MUTE, PALE, PAPER, R, ROOT, T, W, Card, font
from PIL import Image, ImageFont

def spaced(c, y, text, file, size, axes, gap, col):
    """One line on the baseline y, letter by letter, with a small even gap between the letters."""
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', file), size); f.set_variation_by_axes(axes)
    for i, ch in enumerate(text): c.d.text((L + f.getlength(text[:i + 1]) - f.getlength(ch) + gap * i, y), ch, font=f, fill=col, anchor='ls')

def whole(x): return str(int(float(x) + 0.5))
def card(out):
    rows = T['1_who_brings_the_money.tsv']; problem, risk = rows[1][1], rows[2][1]; c = Card()
    title = ('Connecticut asked adults', 'how much they gamble.', f'{whole(BOTH[1])} in 100 spend {whole(BOTH[2])}% of the total')
    for i, l in enumerate(title): spaced(c, 204 + 180 * i, l, 'newsreader.woff2', 172, [620, 72], -0.2, INK)
    spaced(c, 735, f'{whole(problem)} of the {whole(BOTH[1])} have a gambling problem, {whole(risk)} are at risk', 'inter.woff2', 83, [32, 400], 1.24, INK2)
    y = 823
    for v, head in ((BOTH[1], 'of the adults'), (BOTH[2], 'of the gambling money')):
        b = c.t(L, y + 200, v + '%', 250, ACCT, 750, 'ls'); c.t(b[2] + 45, y + 200, head, 110, INK, 650, 'ls'); y += 255
        c.d.rectangle([L, y, R, y + 230], fill=PALE); c.d.rectangle([L, y, L + (R - L) * float(v) / 100, y + 230], fill=ACC); y += 320
    y += 5; c.rule(y); y += 170
    spaced(c, 2110, f'The researchers the state had hired, on the {BOTH[2]}%:', 'inter.woff2', 83, [32, 450], 0.82, INK2)
    q = '"much too high"'; f = font('n', 190, 700); n = c.d.textlength(q, font=f)
    c.d.rectangle([L - 10, y - 8, L + n + 14, y + 205], fill=MARK); c.d.text((L, y), q, font=f, fill=INK); y += 275
    c.rule(y); y += 32
    for l in ('Money: what adults living in Connecticut said they spend, in a survey for the state, 2023.', f'People with a problem are {problem}% of the adults, those at risk {risk}%. Visitors are not counted.', 'Source: Gemini Research for the Connecticut Department of Mental Health and Addiction', 'Services, January 31, 2024, pages 20 and 118.'): c.t(L, y, l, 62, MUTE); y += 80
    c.i.crop((0, 0, W, y + 30)).save(out)

if __name__ == '__main__': card(sys.argv[1])
