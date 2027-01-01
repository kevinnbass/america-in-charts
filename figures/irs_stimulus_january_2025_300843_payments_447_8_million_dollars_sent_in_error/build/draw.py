#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, ROWS, EXACT, BACK_USD
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, SOFT = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#e9b9a5'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s, h=3750): s.i = Image.new('RGB', (W, h), PAPER); s.d = ImageDraw.Draw(s.i); s.h = h
    def t(s, x, y, txt, size, col=INK, wt=400, a='la', k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col, anchor=a); b = s.d.textbbox((x, y), txt, font=f, anchor=a); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= s.h, ('runs out', txt, b); return b
    def head(s, kick, title, sub=()):
        s.t(L, 95, kick.upper(), 72, MUTE, 600); s.d.rectangle([L, 205, R, 208], fill=LINE); y = 255; z = 236
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in title) > R - L: z -= 2
        for l in title: s.t(L, y, l, z, INK, 650, k='n'); y += int(z * 1.05)
        y += 30
        for l in sub: s.t(L, y, l, 84, INK2); y += 108
        return y
    def foot(s, y, src):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 40
        for l in src: s.t(L, y, l, 70, MUTE); y += 90
        s.i = s.i.crop((0, 0, W, y + 40)); s.h = y + 40
    def save(s, n): assert s.h <= 1.25 * W, s.h; s.i.save(f'{ROOT}/{n}', optimize=True); print(n, s.i.size)
def bar(c, y, h, v, scale, col): c.d.rectangle([L, y, L + v * scale, y + h], fill=col); return L + v * scale
def card():
    c = Card(); y = c.head('Internal Revenue Service, January 2025', ['The IRS sent $448 million in stimulus', "to people who weren't eligible"], ['One in four payments of this one batch was an error. The reasons:']) + 85
    why = ['a tax class that the law left out', 'and were sent money again', 'no dependent with a Social Security number', 'whom their territory pays, not the IRS', 'for the 2021 stimulus']
    who = ['Nonresident aliens,', 'People who already had their 2021 stimulus', 'Holders of a tax number (ITIN),', 'Residents of U.S. territories,', 'People with too much income']
    scale = 1770 / ROWS[0]['usd']
    for i, r in enumerate(ROWS):
        big = i < 2; z = 100 if big else 76; b = c.t(L, y, who[i], z, INK, 650); c.t(b[2] + 24, y, why[i], z if i == 0 else 76, INK2) if i != 1 else None
        y += 140 if big else 108; h = 235 if big else 82
        x = bar(c, y, h, r['usd'], scale, ACCT if i == 0 else ACC if i == 1 else SOFT)
        b = c.t(x + 40, y + h / 2 - (28 if big else 0), f'${r["usd"]} million', 150 if i == 0 else 130 if big else 80, ACCT if big else INK2, 700, 'lm')
        if big: c.t(x + 44, y + h / 2 + 84, f'{r["n"]:,} payments', 76, INK2, 400, 'lm')
        else: c.t(b[2] + 40, y + h / 2, f'{r["n"]:,} payments', 76, MUTE, 400, 'lm')
        y += h + (105 if big else 62)
    c.foot(y + 20, ['A tax class is not an immigration status. By May 2025, $42.2 million had been recovered.', "Counted by the Treasury's inspector general for taxes, report of February 23, 2026."]); c.save('CARD.png')
def card_2():
    c = Card(); y = c.head('Stimulus payments sent in error in January 2025', ['By May 2025, the IRS had recovered', '9 cents on the dollar'], ['All payments to taxpayers who were not eligible']) + 110
    scale = (R - L) / EXACT
    for v, words, col, txt in ((EXACT, 'sent in error', SOFT, INK), (BACK_USD, 'recovered by May 2025', ACCT, ACCT)):
        b = c.t(L, y, f'${v / 1e6:.1f} million', 200, txt, 700); c.t(b[2] + 45, y + c.d.textbbox((0, 0), 'm', font=font('i', 200, 700))[3], words, 100, INK2, 600, 'ls'); y += 260; bar(c, y, 400, v, scale, col); y += 400 + 130
    c.foot(y, ['Includes canceled checks and undeliverable mail. May 2025 is the last count in the', 'audit. The IRS generally has two years from the payment to get the money back.', "Source: Treasury's inspector general for taxes, February 23, 2026, pages 2, 3 and 6."]); c.save('CARD_2.png')
card(); card_2()
