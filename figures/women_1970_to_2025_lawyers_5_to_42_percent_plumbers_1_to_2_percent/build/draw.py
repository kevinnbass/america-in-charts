#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, OFFICE, TRADES, women, heads
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, GREY = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#bdb7aa'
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
    c = Card(3750); c.head('United States, 1970 and 2025', ['Women: 5% to 42% of lawyers,', '1% to 2% of plumbers'], ['Women among every 100 people who work in the job'])
    x0, x1, y0, y1 = 240, 1740, 3080, 1010; Y = lambda p: y0 - p * (y0 - y1) / 70
    for p in (0, 20, 40, 60): c.d.rectangle([x0, Y(p) - 2, x1, Y(p) + 1], fill=LINE); c.t(x0 - 40, Y(p), str(p), 78, MUTE, 400, 'rm')
    for names, col, w in ((OFFICE, INK2, 16), (TRADES, ACC, 20)):
        for j in names: c.d.line([(x0, Y(women(j, 1970))), (x1, Y(women(j, 2025)))], fill=col, width=w)
        for j in names:
            for x, y in ((x0, 1970), (x1, 2025)): z = Y(women(j, y)); r = 24; c.d.ellipse([x - r, z - r, x + r, z + r], fill=INK if names is OFFICE else ACCT)
    def labels(names, top, col, step):
        for i, j in enumerate(names):
            y = top[i] if isinstance(top, list) else top + i * step; a, b = round(women(j, 1970)), round(women(j, 2025)); z = Y(women(j, 2025))
            c.d.line([(x1 + 34, z), (x1 + 120, y)], fill=GREY, width=5)
            e = c.t(x1 + 140, y, j, 88, col, 600, 'lm'); c.t(R, y, f'{a} → {b}', 104, col, 700, 'rm')
    labels(OFFICE, [Y(66.3) - 15, Y(60.6) + 15, Y(42.1) - 95, Y(41.2) + 25, Y(39) + 65], INK, 0); labels(TRADES, Y(1.9) - 500, ACCT, 125)
    for x, y in ((x0, '1970'), (x1, '2025')): c.t(x, y0 + 50, y, 92, INK, 700, 'ma')
    c.foot(3255, ['Two counts, joined by straight lines. 1970 also counts people out of work.', 'Plumbers include pipe fitters. 2025 is a survey.', 'Source: Census Bureau, 1970 Census and American Community Survey 2025.']); c.save('CARD.png')
def card2():
    c = Card(3750); k = lambda v: f'{round(v, -3):,}' if v >= 10000 else f'{round(v, -2):,}'
    m, w = heads('Plumbers', 2025); y = c.head('United States, 2025', [f'Plumbers: {k(m)} men,', f'{k(w)} women'], ['People at work in five trades, rounded']) + 70
    for j in TRADES:
        m, w = heads(j, 2025); f = (R - L) / 1120000; c.t(L, y, j, 104, INK, 700); y += 140
        a, b = L + m * f, L + (m + w) * f; c.d.rectangle([L, y, a, y + 150], fill=GREY); c.d.rectangle([a, y, max(b, a + 4), y + 150], fill=ACCT)
        t = c.t(L, y + 180, f'{k(m)} men', 84, INK2); c.t(t[2] + 50, y + 180, f'{k(w)} women', 84, ACCT, 700); y += 345
    c.foot(y + 5, ['Plumbers include pipe fitters, bricklayers include stonemasons.', 'A survey: the 90% margin is about 2,600 for the women plumbers, 800 for the', 'women bricklayers. Source: Census Bureau, American Community Survey 2025.']); c.save('CARD_2.png')
card1(); card2()
