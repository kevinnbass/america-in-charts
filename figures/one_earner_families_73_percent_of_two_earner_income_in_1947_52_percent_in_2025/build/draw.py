#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, ROWS, at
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
# the official table shows 2013 and 2017 twice, before and after a change: the line is broken there, never joined across it
def runs():
    out = [[]]
    for d in ROWS:
        if out[-1] and out[-1][-1]['year'] == d['year']: out.append([])
        out[-1].append(d)
    return out
def card1():
    a, z, top = at(1947), at(2025), at(1960); c = Card(3750)
    c.head('United States, 1947 to 2025', ['One-earner families fell from 73%', 'to 52% of two-earner income'], ['Median income of families with one earner, as a share of the', 'median income of families with two earners, every year'])
    x0, x1, y0, y1 = 310, 2750, 2960, 1180; X = lambda y: x0 + (y - 1947) * (x1 - x0) / 78; Y = lambda p: y0 - p * (y0 - y1) / 100
    for p in (0, 20, 40, 60, 80, 100): c.d.rectangle([x0, Y(p) - 2, x1, Y(p) + 1], fill=LINE); c.t(x0 - 30, Y(p), f'{p}%', 78, MUTE, 400, 'rm')
    for run in runs():
        pts = [(X(d['year']), Y(d['ratio'])) for d in run]; c.d.polygon([(pts[0][0], y0)] + pts + [(pts[-1][0], y0)], fill=SOFT)
    for run in runs():
        pts = [(X(d['year']), Y(d['ratio'])) for d in run]; c.d.line(pts, fill=ACC, width=20, joint='curve')
        for x, y in pts: c.d.ellipse([x - 13, y - 13, x + 13, y + 13], fill=ACC)
    for d in (a, z): x, y = X(d['year']), Y(d['ratio']); c.d.ellipse([x - 36, y - 36, x + 36, y + 36], fill=ACCT)
    c.t(X(1960), Y(top['ratio']) - 45, f"{top['ratio']:.0f}% in 1960", 84, MUTE, 600, 'ms')
    for y in (1947, 1960, 1980, 2000, 2025): b = y in (1947, 2025); c.t(X(y), y0 + 35, str(y), 84, INK if b else MUTE, 700 if b else 400, 'ma')
    c.t(X(1947) + 60, Y(44), f"{a['ratio']:.0f}%", 250, INK, 700, 'ls'); c.t(X(1947) + 70, Y(44) + 110, 'in 1947', 92, INK2, 600, 'ls')
    c.t(X(2025) - 60, Y(27), f"{z['ratio']:.0f}%", 250, ACCT, 700, 'rs'); c.t(X(2025) - 70, Y(27) + 110, 'in 2025', 92, INK2, 600, 'rs')
    c.foot(3135, ['Before taxes. All families, not adjusted for age or family size. Both incomes rose', 'after inflation. Survey estimates, method changed in 2013 and 2017, among others.', 'Source: Census Bureau, Table F-12. Shares worked out from its medians.']); c.save('CARD.png')
def card2():
    a, z = at(1947), at(2025); c = Card(3750)
    c.head('United States, 1947 to 2025', ['Two-earner families pulled away:', 'gap up from $11,980 to $71,040'], ['Median yearly family income before taxes, every year,', 'in 2025 dollars, so inflation is taken out'])
    x0, x1, y0, y1 = 400, 2270, 2960, 1180; X = lambda y: x0 + (y - 1947) * (x1 - x0) / 78; Y = lambda v: y0 - v * (y0 - y1) / 150000
    for v in (0, 50000, 100000, 150000): c.d.rectangle([x0, Y(v) - 2, x1, Y(v) + 1], fill=LINE); c.t(x0 - 30, Y(v), f'${v:,}' if not v else f'${v // 1000}k', 78, MUTE, 400, 'rm')
    for run in runs():
        up = [(X(d['year']), Y(d['m_two'])) for d in run]; lo = [(X(d['year']), Y(d['m_one'])) for d in run]; c.d.polygon(up + lo[::-1], fill=SOFT)
    for run in runs():
        for k, col in (('m_two', ACCT), ('m_one', INK2)):
            pts = [(X(d['year']), Y(d[k])) for d in run]; c.d.line(pts, fill=col, width=22, joint='curve')
            for x, y in pts: c.d.ellipse([x - 11, y - 11, x + 11, y + 11], fill=col)
    for k, col, dy in (('m_two', ACCT, 64000), ('m_one', INK2, 21500)):
        for d in (a, z): x, y = X(d['year']), Y(d[k]); c.d.ellipse([x - 32, y - 32, x + 32, y + 32], fill=col)
        c.t(X(1947) - 20, Y(dy), f'${a[k]:,}', 100, col, 700, 'ls'); c.t(X(2025) + 60, Y(z[k]), f'${z[k]:,}', 130, col, 700, 'lm')
    m = (Y(z['m_one']) + Y(z['m_two'])) / 2; c.t(X(2025) + 60, m - 15, f"${z['gap']:,}", 100, INK, 700, 'ls'); c.t(X(2025) + 60, m + 20, 'apart', 84, INK2, 600, 'la')
    c.t(X(1979), Y(107000), 'Two earners', 110, ACCT, 700, 'ms'); c.t(X(1979), Y(38000), 'One earner', 110, INK2, 700, 'ms')
    for y in (1947, 1973, 2000, 2025): b = y in (1947, 2025); c.t(X(y), y0 + 35, str(y), 84, INK if b else MUTE, 700 if b else 400, 'ma')
    c.foot(3135, ['All families, not adjusted for age or family size. An earner can be any member', 'aged 15 or older. Survey estimates, method changed in 2013 and 2017, among others.', 'Source: Census Bureau, Table F-12.']); c.save('CARD_2.png')
if __name__ == '__main__': card1(); card2()
