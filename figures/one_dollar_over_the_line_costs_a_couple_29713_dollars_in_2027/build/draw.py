#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, FIVE, CHECKS, V, usd, r
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, SOFT, PALE, GREY = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#f1dcd2', '#e9b9a5', '#bdb7aa'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s, h): s.i = Image.new('RGB', (W, h), PAPER); s.d = ImageDraw.Draw(s.i); s.h = h
    def t(s, x, y, txt, size, col=INK, wt=400, a='la', k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col, anchor=a); b = s.d.textbbox((x, y), txt, font=f, anchor=a); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= s.h, ('runs out', txt, b); return b
    def head(s, kick, title, sub):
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
    def save(s, n): assert s.h <= 1.25 * W, s.h; s.i.save(f'{ROOT}/{n}', optimize=True)
def card1():
    c = Card(3750); y = c.head('United States, 2027', ['One extra dollar can cost', 'a couple $29,713 in 2027'], ['What is lost in a year by going one dollar over the limit'])
    labels = [('Health insurance help', 'couple aged 60, income over $86,560'), ('Disability check (SSI)', 'one person, savings over $2,000, all year'), ('Earned income tax credit', 'couple, 3 kids, over $12,600 from savings and stocks'),
              ('Medicare premium paid by the State', 'one person, income over $1,816 a month'), ('Medicare surcharge', 'retired couple, income over $224,000 two years before')]
    top = FIVE[0][3]; y += 75; full = R - L
    for i, ((a, b), f) in enumerate(zip(labels, FIVE)):
        col = ACCT if i == 0 else ACC; w = float(f[3] / top) * full; h = 180
        x = c.t(L, y, a, 92, INK, 700)[2]; c.t(L, y + 112, b, 72, INK2)
        c.d.rectangle([L, y + 222, L + w, y + 222 + h], fill=col); v = usd(r(f[3]))
        if i == 0: c.t(L + w - 45, y + 222 + h / 2, v, 170, PAPER, 700, 'rm')
        else: c.t(L + w + 35, y + 222 + h / 2, v, 140, ACCT, 700, 'lm')
        y += 222 + h + 70
    c.foot(y, ['First bar: the middle one of 1,984 counties. Fourth bar: income limit of 2026.', 'Own count. Sources: IRS, CMS, HealthCare.gov prices, Social Security, HHS.']); c.save('CARD.png')
def card2():
    c = Card(3750); c.head('United States, 1989 to 2027', ['The SSI savings limit: 5 checks', 'in 1989, under 2 in 2027'], ['How many monthly checks of Supplemental Security Income a disabled', 'person may have saved: always $2,000, while the check grew'])
    x0, x1, y0, y1 = 250, 2865, 2960, 1180; n = len(CHECKS); st = (x1 - x0) / n; Y = lambda v: y0 - float(v) * (y0 - y1) / 6
    for v in range(0, 7, 2): c.d.rectangle([x0, Y(v) - 2, x1, Y(v) + 1], fill=LINE); c.t(x0 - 35, Y(v), str(v), 78, MUTE, 400, 'rm')
    for i, (y, m) in enumerate(CHECKS):
        v = V['ssi_savings_limit'] / m; x = x0 + i * st; end = i in (0, n - 1)
        c.d.rectangle([x + 6, Y(v), x + st - 6, y0], fill=ACCT if end else PALE)
        if y in (1989, 2000, 2010, 2020, 2027): c.t(x + st / 2 + (20 if i == 0 else -25 if y == 2027 else 0), y0 + 35, str(y), 84, INK if end else MUTE, 700 if end else 400, 'ma')
    a, z = V['ssi_savings_limit'] / CHECKS[0][1], V['ssi_savings_limit'] / CHECKS[-1][1]
    b = c.t(x0 + 6, Y(a) - 30, str(r(a, '0.1')), 230, ACCT, 700, 'ls'); c.t(b[2] + 35, Y(a) - 30, f'checks of {usd(CHECKS[0][1])}', 92, INK2, 600, 'ls')
    c.t(x1 - 6, Y(3.3) - 20, str(r(z, '0.1')), 230, ACCT, 700, 'rs'); c.t(x1 - 6, Y(2.95), f'checks of {usd(CHECKS[-1][1])}', 92, INK2, 600, 'rs')
    c.foot(3135, ['Largest federal check for one person, January of each year. The home is not counted.', 'Own count. Sources: 42 U.S.C. 1382, Social Security Administration.']); c.save('CARD_2.png')
card1(); card2()
