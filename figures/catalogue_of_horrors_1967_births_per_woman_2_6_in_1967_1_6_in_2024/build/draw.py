#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, BIRTHS
from PIL import Image, ImageDraw, ImageFont, ImageChops
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, YEL = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#ffdf70'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s): s.i = Image.new('RGB', (W, 3750), PAPER); s.d = ImageDraw.Draw(s.i)
    def t(s, x, y, txt, size, col=INK, wt=400, a='la', k='i'):
        f = font(k, size, wt); b = s.d.textbbox((x, y), txt, font=f, anchor=a); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= 3750, ('runs out', txt, b); s.d.text((x, y), txt, font=f, fill=col, anchor=a); return b
    def head(s, title, sub):
        y = 75; z = 236
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in title) > R - L: z -= 2
        for l in title: s.t(L, y, l, z, INK, 650, k='n'); y += int(z * 1.04)
        y += 45
        for l in sub: s.t(L, y, l, 88, INK2); y += 112
        return y
    def foot(s, y, src, name):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 36
        for l in src: s.t(L, y, l, 70, MUTE); y += 88
        i = s.i.crop((0, 0, W, y + 30)); assert i.height <= 1.25 * W, i.height; i.save(f'{ROOT}/{name}', optimize=True); print(name, i.size)
# the printed lines of the scan (top of the line, in its own pixels) and the words marked in them (from x to x)
TOP = [7, 70, 132, 193, 256, 318, 381, 443, 504, 566, 628, 689, 753, 815, 878, 940, 1002, 1064, 1127, 1189, 1251]
MARK = {3: (687, 943), 4: [(27, 279), (313, 943)], 5: [(27, 572), (612, 943)], 6: (27, 942), 7: (26, 944), 8: (27, 943), 9: [(26, 382), (512, 943)], 10: (26, 353)}
def card():
    c = Card(); y0 = c.head(['In 1967, this was called', "'a catalogue of horrors'"], ['What it would take to lower the birth rate, by a professor at Berkeley']) + 40
    z = 1.86; p = Image.open(f'{ROOT}/sources/passage_1967_p739.png').convert('L'); w, h = int(p.width * z), int(p.height * z); p = p.resize((w, h), Image.LANCZOS)
    under = Image.new('RGB', (w, h), 'white'); d = ImageDraw.Draw(under)
    for n, m in MARK.items():
        for a, b in (m if isinstance(m, list) else [m]): d.rectangle([(a - 9) * z, (TOP[n] - 5) * z, (b + 9) * z, (TOP[n] + 54) * z], fill=YEL)
    c.i.paste(ImageChops.multiply(under, Image.merge('RGB', (p, p, p))), (L, y0)); c.d.rectangle([L, y0, L + w, y0 + h], outline=LINE, width=4)
    x = L + w + 75
    Y = lambda n: y0 + (TOP[n] + 24) * z
    spots = [(Y(4) - 60, ['Taxes and', 'inflation']), (Y(6) - 10, ['Scarce homes']), (Y(7) + 75, ['Mothers forced', 'to work']), (Y(10) + 10, ['Little child care'])]
    for yy, words in spots:
        c.d.rectangle([x, yy - 62, x + 14, yy + 124 * (len(words) - 1) + 58], fill=ACC)
        for k, l in enumerate(words): c.t(x + 45, yy + 124 * k, l, 108, ACCT, 700, 'lm')
    yy = Y(17); c.d.rectangle([x, yy - 62, x + 14, yy + 98 * 3 + 50], fill=MUTE)
    for k, l in enumerate(('He expected no', 'government to do', 'this just to hold', 'down births.')): c.t(x + 45, yy + 98 * k, l, 84, INK2, 500, 'lm')
    c.foot(y0 + h + 50, ["He didn't recommend the list, and it shows no plan. Marks added.", 'Source: Kingsley Davis, Science, November 10, 1967, page 739.'], 'CARD.png')
def card_2():
    c = Card(); c.head(['The alarm kept ringing after', 'births had already fallen'], ['Births per woman in America, every year from 1960 to 2024'])
    x0, x1, yb, yt, top = 300, 2760, 3130, 950, 4; X = lambda y: x0 + (y - 1960) * (x1 - x0) / 64; Y = lambda v: yb - v * (yb - yt) / top
    for v in range(5): c.d.rectangle([x0, Y(v) - 2, x1, Y(v) + 1], fill=LINE); c.t(x0 - 30, Y(v), str(v), 84, MUTE, 400, 'rm')
    for y in (1960, 1970, 1980, 1990, 2000, 2010, 2024): c.t(X(y), yb + 35, str(y), 84, INK if y in (1960, 2024) else MUTE, 700 if y in (1960, 2024) else 400, 'ma')
    for x in range(x0, x1, 48): c.d.rectangle([x, Y(2.1) - 4, x + 26, Y(2.1) + 3], fill=INK2)
    pts = [(X(y), Y(v)) for y, v in sorted(BIRTHS.items())]; c.d.line(pts, fill=ACC, width=24, joint='curve')
    def dot(y, r, col): c.d.ellipse([X(y) - r, Y(BIRTHS[y]) - r, X(y) + r, Y(BIRTHS[y]) + r], fill=col)
    for y in (1960, 2024): dot(y, 32, ACCT)
    c.t(X(1960) + 55, Y(3.78), f'{BIRTHS[1960]:.2f}', 150, INK, 700, 'lm'); c.t(X(2024) + 30, Y(BIRTHS[2024]) + 130, f'{BIRTHS[2024]:.2f}', 190, ACCT, 700, 'rm')
    c.t(x1, Y(2.1) - 95, '2.1 replaces the parents', 84, INK2, 600, 'rm')
    for y, yy, words in ((1967, Y(3.38), ['1967', 'The "catalogue', 'of horrors"']), (1972, Y(2.72), ['1972', 'A presidential commission:', 'plan for no more growth'])):
        c.d.rectangle([X(y) + 20, Y(3) - 10, X(y) + 700, Y(3) + 10], fill=PAPER) if y == 1967 else None
        c.d.rectangle([X(y) - 4, yy - 60, X(y) + 4, Y(BIRTHS[y])], fill=INK2); dot(y, 30, INK)
        for k, l in enumerate(words): c.t(X(y) + 35, yy + 104 * k, l, 96 if k == 0 else 88, INK, 700 if k == 0 else 500, 'lm')
    for y, yy, words in ((1983, Y(.95), ['1983', "The UN's first Population", 'Award to Indira Gandhi']),):
        c.d.rectangle([X(y) + 20, Y(1) - 10, X(y) + 300, Y(1) + 10], fill=PAPER); c.d.rectangle([X(y) - 4, Y(BIRTHS[y]), X(y) + 4, yy + 2 * 104 + 50], fill=INK2); dot(y, 30, INK)
        for k, l in enumerate(words): c.t(X(y) + 35, yy + 104 * k, l, 96 if k == 0 else 88, INK, 700 if k == 0 else 500, 'lm')
    c.foot(3300, ['The chart shows what came when, not what caused the fall.', 'Sources: World Bank; Science; the report of 1972; UN Population Fund.'], 'CARD_2.png')
card(); card_2()
