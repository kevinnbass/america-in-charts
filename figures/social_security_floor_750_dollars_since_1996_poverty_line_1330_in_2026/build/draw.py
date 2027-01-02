#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, YEARS, DIS, RET, month
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, SOFT, GREY = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#f1dcd2', '#bdb7aa'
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
    def save(s, n): assert s.h <= 1.25 * W, s.h; s.i.save(f'{ROOT}/{n}', optimize=True); print(n, s.i.size)
def card1():
    a, z = YEARS[0], YEARS[-1]; c = Card(3750)
    c.head('When Washington collects on a student loan', ['Congress set your Social Security', 'floor in 1996 and never raised it'], ['The part of a monthly Social Security check that Washington can\'t cut', 'over a student loan, against the poverty line for one person'])
    x0, x1, y0, y1 = 330, 2800, 2960, 1180; X = lambda y: x0 + (y - a) * (x1 - x0) / (z - a); Y = lambda v: y0 - v * (y0 - y1) / 1500
    for v in (0, 500, 1000, 1500): c.d.rectangle([x0, Y(v) - 2, x1, Y(v) + 1], fill=LINE); c.t(x0 - 30, Y(v), f'${v:,}', 78, MUTE, 400, 'rm')
    top = [(X(y), Y(month(y))) for y in YEARS]; low = [y for y in YEARS if month(y) > 750]; s = low[0] - (month(low[0]) - 750) / (month(low[0]) - month(low[0] - 1))
    c.d.polygon([(X(s), Y(750))] + [(X(y), Y(month(y))) for y in low] + [(X(z), Y(750))], fill=SOFT)
    c.d.line(top, fill=INK2, width=20, joint='curve'); c.d.line([(X(a), Y(750)), (X(z), Y(750))], fill=ACCT, width=30)
    for v, col in ((month(z), INK2), (750, ACCT)): c.d.ellipse([X(z) - 34, Y(v) - 34, X(z) + 34, Y(v) + 34], fill=col)
    c.d.ellipse([X(a) - 28, Y(month(a)) - 28, X(a) + 28, Y(month(a)) + 28], fill=INK2)
    for y in (a, 2006, 2016, z): b = y in (a, z); c.t(X(y), y0 + 35, str(y), 84, INK if b else MUTE, 700 if b else 400, 'ma')
    c.t(X(z) - 420, Y(1210), f'${month(z):,.0f}', 230, INK, 700, 'rs'); c.t(X(z) - 420, Y(1210) + 140, 'poverty line in 2026', 88, INK2, 600, 'rs')
    c.t(X(a) + 45, Y(month(a)) + 120, f'${month(a):,.0f} poverty line in 1996', 84, INK2, 600, 'ls')
    c.d.rectangle([X(z) - 1150, Y(500) - 4, X(z) - 40, Y(500) + 4], fill=PAPER)
    c.t(X(z) - 60, Y(480), '$750', 250, ACCT, 700, 'rs'); c.t(X(z) - 60, Y(480) + 110, 'the floor, 1996 to 2026', 92, ACCT, 600, 'rs')
    c.foot(3135, ['Dollars a month, each year in its own dollars. The cut is also capped at 15% of the check.', 'Cuts for student loans have been on hold since January 16, 2026. Poverty line: 48 states.', 'Sources: Public Law 104-134; Department of Health and Human Services.']); c.save('CARD.png')
def card2():
    c = Card(3750); c.head('Social Security checks cut over student loans', ['Checks cut in 2013: 105,000', 'people were on disability'], ['People whose Social Security check was cut for a federal', 'student loan in default, 2013, by the kind of benefit'])
    base, tall = 2760, 1420; b = 800
    for mid, v, col, l in ((L + 690, DIS, ACCT, ('Disability', 'benefits')), (R - 690, RET, GREY, ('Retirement or', "survivors' benefits"))):
        h = v / 105400 * tall; c.d.rectangle([mid - b / 2, base - h, mid + b / 2, base], fill=col); c.t(mid, base - h - 70, f'{round(v, -3):,}', 210, ACCT if col == ACCT else INK2, 700, 'ms')
        for j, t in enumerate(l): c.t(mid, base + 40 + 100 * j, t, 92, INK, 600, 'ma')
    c.d.rectangle([L, base, R, base + 4], fill=GREY)
    c.foot(3060, ['About 155,000 people in all, all in default. Under 5% of the payments could not be sorted', 'and are left out. Such cuts have been on hold since January 16, 2026.', 'Source: Government Accountability Office, September 10, 2014 (GAO-14-866T).']); c.save('CARD_2.png')
card1(); card2()
