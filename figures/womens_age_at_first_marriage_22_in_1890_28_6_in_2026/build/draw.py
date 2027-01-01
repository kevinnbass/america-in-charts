#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, YEARS, WOMEN, MEN
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, PALE = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#e8b9a6'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s, h): s.i = Image.new('RGB', (W, h), PAPER); s.d = ImageDraw.Draw(s.i); s.h = h
    def t(s, x, y, txt, size, col=INK, wt=400, a='la', k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col, anchor=a); b = s.d.textbbox((x, y), txt, font=f, anchor=a); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= s.h, ('runs out', txt, b); return b
    def big(s, x, y, txt, size, col, wt, a):
        """a number or word on paper, so that no line of the scale runs through it"""
        b = s.d.textbbox((x, y), txt, font=font('i', size, wt), anchor=a); s.d.rectangle([b[0] - 14, b[1] - 14, b[2] + 14, b[3] + 14], fill=PAPER); s.t(x, y, txt, size, col, wt, a)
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
X0, X1, Y0, Y1, LOW, HIGH = 280, 2750, 3030, 1150, 18, 32
X = lambda y: X0 + (y - 1890) * (X1 - X0) / 136
Y = lambda a: Y0 - (a - LOW) * (Y0 - Y1) / (HIGH - LOW)
def frame(c):
    for a in range(LOW, HIGH + 1, 2): c.d.rectangle([X0, Y(a) - 2, X1, Y(a) + 1], fill=LINE); c.t(X0 - 55, Y(a), str(a), 78, MUTE, 400, 'rm')
    for y in (1890, 1947, 1980, 2026): b = y in (1890, 2026); c.t(X(y), Y0 + 35, str(y), 84, INK if b else MUTE, 700 if b else 400, 'ma')
    x = X(1943.5)  # where the census ends and the yearly survey begins
    for z in range(int(Y(20)) + 30, Y0, 36): c.d.rectangle([x - 2, z, x + 2, z + 18], fill=MUTE)
    c.t(x - 35, Y(18.55), 'Census every ten years', 72, MUTE, 400, 'rs'); c.t(x + 35, Y(18.55), 'Survey every year', 72, MUTE, 400, 'ls')
def dots_and_line(c, v, col, end=None):
    for y in YEARS:
        if y <= 1940: x, z = X(y), Y(v[y]); c.d.ellipse([x - 24, z - 24, x + 24, z + 24], fill=col)
    p = [(X(y), Y(v[y])) for y in YEARS if y >= 1947]; c.d.line(p, fill=col, width=24, joint='curve')
    for x, z in (p[0], p[-1]): c.d.ellipse([x - 12, z - 12, x + 12, z + 12], fill=col)
    if end:
        for y in (1890, 2026): x, z = X(y), Y(v[y]); c.d.ellipse([x - 36, z - 36, x + 36, z + 36], fill=end)
def mark2019(c, v, top):
    """from 2019 on same-sex couples are in the estimate"""
    x = X(2019)
    for z in range(int(Y(v[2019])) + 45, int(Y(top)) - 10, 36): c.d.rectangle([x - 2, z, x + 2, z + 18], fill=MUTE)
def card1():
    c = Card(3750); v = WOMEN
    c.head('United States, 1890 to 2026', ['Women now first marry at 28.6.', 'In 1890 it was 22.'], ['Estimated median age: half of the women expected ever to', 'marry have done so by that age'])
    frame(c); mark2019(c, v, 22.35); dots_and_line(c, v, ACC, ACCT)
    c.big(X(2026) + 36, Y(21.8), 'From 2019 with', 72, MUTE, 400, 'rs'); c.big(X(2026) + 36, Y(21.15), 'same-sex couples', 72, MUTE, 400, 'rs')
    c.big(X(1890) - 10, Y(23.9), f'{v[1890]:.0f}', 250, INK, 700, 'ls'); c.big(X(1890), Y(23.9) + 110, 'in 1890', 92, INK2, 600, 'ls')
    c.big(X(2015) - 30, Y(29.5), f'{v[2026]:.1f}', 250, ACCT, 700, 'rs'); c.big(X(2015) - 38, Y(29.5) + 110, 'in 2026', 92, INK2, 600, 'rs')
    c.foot(3200, ['The scale starts at 18 years. No numbers between the dots or for 1941 to 1946.', 'Estimated from age and marital status, not from wedding records.', 'Source: Census Bureau, table MS-2, November 2026.']); c.save('CARD.png')
def card2():
    c = Card(3750); v = MEN
    c.head('United States, 1890 to 2026', ['Men marry later now, too:', '26.1 in 1890, 30.5 in 2026'], ['Estimated median age: half of the men expected ever to', 'marry have done so by that age'])
    frame(c); dots_and_line(c, WOMEN, PALE); dots_and_line(c, v, ACC, ACCT)
    c.big(X(1890) - 10, Y(28), f'{v[1890]:.1f}', 250, INK, 700, 'ls'); c.big(X(1890), Y(28) + 110, 'in 1890', 92, INK2, 600, 'ls')
    c.big(X(2010) - 30, Y(30.1), f'{v[2026]:.1f}', 250, ACCT, 700, 'rs'); c.big(X(2010) - 38, Y(30.1) + 110, 'in 2026', 92, INK2, 600, 'rs')
    c.big(X(1975), Y(24.9), 'Men', 92, ACCT, 700, 'rs'); c.big(X(2004), Y(23.9), 'Women', 92, '#b9775f', 700, 'ls')
    c.foot(3200, ['The scale starts at 18 years. No numbers between the dots or for 1941 to 1946.', 'The space between the lines is not the age gap in couples. From 2019 with', 'same-sex couples. Source: Census Bureau, table MS-2, November 2026.']); c.save('CARD_2.png')
card1(); card2()
