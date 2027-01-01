#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, N, CENTERS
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
        for l in title: s.t(L, y, l, z, INK, 650, k='n'); y += int(z * 1.08)
        y += 34
        for l in sub: s.t(L, y, l, 84, INK2); y += 108
        return y
    def foot(s, y, src):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 40
        for l in src: s.t(L, y, l, 66, MUTE); y += 86
        s.i = s.i.crop((0, 0, W, y + 40)); s.h = y + 40
    def save(s, n): assert s.h <= 1.25 * W, s.h; s.i.save(f'{ROOT}/{n}', optimize=True)
def card1():
    c = Card(3750); c.head('United States, 1950 to 2023', ['America emptied its mental hospitals,', 'then repealed the law to replace them'], ['Patients in state and county mental hospitals'])
    ys = sorted(N); x0, x1, y0, y1 = 330, 2790, 2960, 1290; X = lambda y: x0 + (y - 1950) * (x1 - x0) / 73; Y = lambda n: y0 - n * (y0 - y1) / 600000
    for n in range(0, 600001, 200000): c.d.rectangle([x0, Y(n) - 2, x1, Y(n) + 1], fill=LINE); c.t(x0 - 30, Y(n), f'{n // 1000}k' if n else '0', 78, MUTE, 400, 'rm')
    pts = [(X(y), Y(N[y])) for y in ys]; c.d.polygon([(x0, y0)] + pts + [(x1, y0)], fill=SOFT)
    for y, top, n in ((1963, 850, N[1963]), (1981, 1900, 128000)): c.d.rectangle([X(y) - 4, top, X(y) + 4, Y(n)], fill=INK2)
    c.d.line(pts, fill=ACC, width=26, joint='curve')
    for y in ys[:-1]: c.d.ellipse([X(y) - 15, Y(N[y]) - 15, X(y) + 15, Y(N[y]) + 15], fill=ACC)
    for y in (1955, 2023): c.d.ellipse([X(y) - 38, Y(N[y]) - 38, X(y) + 38, Y(N[y]) + 38], fill=ACCT)
    c.t(X(1963) + 40, 835, '1963', 130, INK, 700); c.t(X(1963) + 40, 985, 'Kennedy signs the law for', 84, INK2); c.t(X(1963) + 40, 1088, 'local mental health centers', 84, INK2)
    c.t(X(1981) + 40, 1885, '1981', 130, INK, 700); c.t(X(1981) + 40, 2035, 'Congress repeals it', 84, INK2)
    c.t(X(1950) + 40, 2560, '559,000', 190, INK, 700, 'ls'); c.t(X(1950) + 48, 2670, 'in 1955', 92, INK2, 600, 'ls')
    c.t(x1 + 40, 2560, 'under 40,000', 190, ACCT, 700, 'rs'); c.t(x1 + 36, 2670, 'in 2023', 92, INK2, 600, 'rs')
    for y in (1950, 1970, 1990, 2010): c.t(X(y), y0 + 35, str(y), 84, MUTE, 400, 'ma')
    c.t(x1 + 20, y0 + 35, '2023', 84, INK, 700, 'ma')
    c.foot(3135, ['The fall began in the 1950s. The states ran the hospitals. Each dot is a printed count;', 'the last one stands at the upper limit of "less than 40,000". Sources: Census Bureau, NIMH,', 'GAO, and NRI, the research institute of the state mental health directors.']); c.save('CARD.png')
def card2():
    c = Card(3750); y = c.head('United States, local mental health centers', ['By 1980 only about half the mental', 'health centers had been funded'], ['Centers under the law that John F. Kennedy signed in 1963', 'and Congress repealed in 1981'])
    y += 60; full = 2480; lab = {'needed to cover the country': ('about 1,500', 'needed to cover the country', GREY, INK), 'running in July 1975': ('507', 'running in July 1975', PALE, INK), 'funded by 1980': ('more than 700', 'funded by 1980', ACCT, ACCT)}
    for what, n, _, _ in CENTERS:
        big, small, col, ink = lab[what]; b = c.t(L, y + 150, big, 190, ink, 700, 'ls'); c.t(b[2] + 45, y + 150, small, 96, INK2, 400, 'ls'); c.d.rectangle([L, y + 205, L + full * n / 1500, y + 425], fill=col); y += 560
    c.foot(y + 10, ['"Needed" is the estimate of the National Institute of Mental Health. The bar for 1980 is', 'drawn at 700. Sources: GAO, January 1977; Mechanic and Rochefort, 1990.']); c.save('CARD_2.png')
card1(); card2()
