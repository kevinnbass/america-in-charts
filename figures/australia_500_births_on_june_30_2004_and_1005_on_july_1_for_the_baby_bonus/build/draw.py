#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, DAYS, WOMAN, weekday
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, SOFT, GREY = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#e9b9a5', '#bdb7aa'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s, h): s.i = Image.new('RGB', (W, h), PAPER); s.d = ImageDraw.Draw(s.i); s.h = h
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
    def save(s, n): assert s.h <= 1.25 * W, s.h; s.i.save(f'{ROOT}/{n}', optimize=True)
def grid(c, x0, x1, Y, ticks, fmt):
    for v in ticks: c.d.rectangle([x0, Y(v) - 2, x1, Y(v) + 1], fill=LINE); c.t(x0 - 30, Y(v), fmt(v), 78, MUTE, 400, 'rm')
def card():
    c = Card(3750); y = c.head('Australia, June 3 to July 28, 2004', ['In Australia, the babies', 'waited for the money'], ['Births a day. Every baby born from July 1 on', 'brought 3,000 Australian dollars.'])
    x0, x1, y0, top = 330, 2865, 2960, 1520; Y = lambda v: y0 - v * (y0 - top) / 1000; n = len(DAYS); step = (x1 - x0) / n
    grid(c, x0, x1, Y, (0, 250, 500, 750, 1000), lambda v: f'{v:,}'); at = {}
    for i, (d, v) in enumerate(DAYS.items()):
        a = x0 + i * step; at[d] = a + step / 2; col = {'2004-06-30': INK, '2004-07-01': ACC}.get(d, '#d5cfc1')
        c.d.rectangle([a + 5, Y(v), a + step - 5, y0], fill=col)
    a, b = at['2004-06-30'], at['2004-07-01']
    c.t(b - 22, 1330, '1,005', 250, ACCT, 700, 'ls'); c.t(b - 14, 1445, 'on July 1', 92, INK2, 600, 'ls')
    c.t(a - 50, 1330, '500', 250, INK, 700, 'rs'); c.t(a - 50, 1445, 'on June 30', 92, INK2, 600, 'rs')
    c.d.line([(a, 1415), (a, Y(500) - 18)], fill=INK, width=7); c.d.line([(a - 34, 1415), (a + 3, 1415)], fill=INK, width=7)
    for d, t in (('2004-06-03', 'June 3'), ('2004-07-01', 'July 1'), ('2004-07-28', 'July 28')):
        m = d == '2004-07-01'; c.t(at[d] if m else (x0 if d < '2004-07' else x1), y0 + 35, t, 84, INK if m else MUTE, 700 if m else 400, 'ma' if m else ('la' if d < '2004-07' else 'ra'))
    c.foot(3135, ['Births that were moved, not extra ones. The regular dips are weekends.', "Days other than June 30 and July 1 and 2 are read off the study's chart.", 'Source: Gans and Leigh, Journal of Public Economics, 2009.']); c.save('CARD.png')
def card_2():
    c = Card(3750); c.head('Australia, 1995 to 2025', ['Births per woman peaked in 2008,', 'with the bonus still running'], ['Average number of children per woman at the birth', 'rates of each year'])
    x0, x1, y0, top = 330, 2865, 2960, 1330; Y = lambda v: y0 - v * (y0 - top) / 2; ys = sorted(WOMAN); step = (x1 - x0) / len(ys); X = lambda y: x0 + (y - ys[0]) * step
    c.d.rectangle([X(2004) + step / 2, 1050, X(2014) + step * 2 / 12, y0], fill='#f1dcd2'); c.t((X(2004) + X(2014)) / 2 + step / 3, 1075, 'Baby bonus', 84, ACCT, 700, 'ma')
    grid(c, x0, x1, Y, (0, .5, 1, 1.5, 2), lambda v: f'{v:g}')
    for y in ys:
        k = y in (2004, 2008, 2025); c.d.rectangle([X(y) + 8, Y(WOMAN[y]), X(y) + step - 8, y0], fill=ACC if k else '#cfc8b9')
    for y, x, a in ((2004, X(2004) + step - 8, 'rs'), (2008, X(2008) + step / 2, 'ms'), (2025, x1, 'rs')): c.t(x, Y(WOMAN[y]) - 22, f'{WOMAN[y]:.2f}', 104, ACCT, 700, a)
    for y in (1995, 2004, 2008, 2014, 2025): c.t({1995: x0, 2025: x1}.get(y, X(y) + step / 2), y0 + 35, str(y), 84, INK if y in (2004, 2008, 2025) else MUTE, 700 if y in (2004, 2008, 2025) else 400, {1995: 'la', 2025: 'ra'}.get(y, 'ma'))
    c.foot(3135, ['Bonus: July 2004 to February 2014, income limit from 2009. No cause is shown.', 'Sources: World Bank, December 2026 (to 2024); Australian Bureau of', 'Statistics through Informed Decisions (2025).']); c.save('CARD_2.png')
card(); card_2()
