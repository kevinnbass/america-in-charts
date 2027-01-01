#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, YEARS, share, UNDER20, BIG
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, SOFT, GREY = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#f1dcd2', '#8f897b'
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
A, Z = YEARS[0], YEARS[-1]
def axes(c, top, step, y1):
    x0, x1, y0 = 280, 2750, 2990; X = lambda y: x0 + (y - A) * (x1 - x0) / (Z - A); Y = lambda p: y0 - p * (y0 - y1) / top
    for p in range(0, top + 1, step): c.d.rectangle([x0, Y(p) - 2, x1, Y(p) + 1], fill=LINE); c.t(x0 - 50, Y(p), f'{p}%', 78, MUTE, 400, 'rm')
    for y in (A, 1990, 2000, 2010, Z): b = y in (A, Z); c.t(X(y), y0 + 45, str(y), 84, INK if b else MUTE, 700 if b else 400, 'ma')
    return X, Y, y0
def line(c, X, Y, m, col, end):
    c.d.line([(X(y), Y(p)) for y, p in m.items()], fill=col, width=24, joint='curve')
    for y in YEARS: c.d.ellipse([X(y) - 15, Y(m[y]) - 15, X(y) + 15, Y(m[y]) + 15], fill=col)
    for y in (A, Z): c.d.ellipse([X(y) - 36, Y(m[y]) - 36, X(y) + 36, Y(m[y]) + 36], fill=end)
def card1():
    m = {y: share(y) for y in YEARS}; c = Card(3750)
    c.head("U.S. doctors' offices, 1978 to 2023", ['In 2023, big firms had nearly', "1 in 4 doctors' offices"], ['Share of offices with paid staff that belong to a firm with', '1,000 or more employees. That is the whole firm, not the office.'])
    X, Y, y0 = axes(c, 25, 5, 1180); c.d.polygon([(X(A), y0)] + [(X(y), Y(p)) for y, p in m.items()] + [(X(Z), y0)], fill=SOFT); line(c, X, Y, m, ACC, ACCT)
    c.d.rectangle([X(A) + 20, Y(5) - 10, X(A) + 580, Y(5) + 10], fill=PAPER)
    c.t(X(A) + 30, Y(3.6), f'{m[A]:.1f}%', 250, INK, 700, 'ls'); c.t(X(A) + 40, Y(3.6) + 110, f'in {A}', 92, INK2, 600, 'ls')
    c.d.rectangle([X(2007) - 40, Y(20) - 10, X(2018), Y(20) + 10], fill=PAPER)
    c.t(X(2018), Y(19.6), f'{m[Z]:.0f}%', 250, ACCT, 700, 'rs'); c.t(X(2018) - 10, Y(19.6) + 110, f'in {Z}', 92, INK2, 600, 'rs')
    c.foot(3175, ['The other three quarters belong to smaller firms. Owners without paid staff and most', 'government offices are not counted. Firm size is the average of two years.', 'Source: Census Bureau, Business Dynamics Statistics, September 25, 2025.']); c.save('CARD.png')
def card2():
    s, b = ({y: share(y, g, 'emp') for y in YEARS} for g in (UNDER20, BIG)); c = Card(3750)
    c.head("U.S. doctors' offices, 1978 to 2023", ["Jobs in doctors' offices: big", 'firms overtook the small ones'], ["Share of the jobs in doctors' offices, by size of the whole firm"])
    X, Y, y0 = axes(c, 80, 20, 1080); line(c, X, Y, s, GREY, INK2); line(c, X, Y, b, ACC, ACCT)
    c.t(X(1990), Y(69), 'Firms with fewer than', 92, INK2, 600, 'ls'); c.t(X(1990), Y(69) + 110, '20 employees', 92, INK2, 600, 'ls')
    c.t(X(A) + 30, Y(53), f'{s[A]:.0f}%', 210, INK2, 700, 'ls'); c.t(X(Z) + 30, Y(7.2), f'{s[Z]:.0f}%', 210, INK2, 700, 'rs')
    c.t(X(A) + 30, Y(9.5), f'{b[A]:.0f}%', 210, ACCT, 700, 'ls'); c.t(X(Z) + 30, Y(50), f'{b[Z]:.0f}%', 210, ACCT, 700, 'rs')
    c.t(X(1999), Y(4.2) - 110, 'Firms with 1,000', 92, ACCT, 600, 'ls'); c.t(X(1999), Y(4.2), 'or more employees', 92, ACCT, 600, 'ls')
    c.foot(3175, ['The rest worked at firms of 20 to 999. All jobs on the payroll, not only doctors.', 'Owners of unincorporated practices are not in the jobs.', 'Source: Census Bureau, Business Dynamics Statistics, September 25, 2025.']); c.save('CARD_2.png')
card1(); card2()
