#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, rows, series, split
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, SOFT, MID = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#f1dcd2', '#e9b9a5'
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
    s = series(); c = Card(3900)
    c.head('United States, people in poverty, 1975 to 2025', ["Nearly half of America’s poor now", 'live below half the poverty line'], ['Share of people in official poverty whose cash income before tax', 'is under half the poverty line: 29.9% in 1975, 48.0% in 2025'])
    x0, x1, y0, y1 = 280, 2750, 3010, 1190; X = lambda y: x0 + (y - 1975) * (x1 - x0) / 50; Y = lambda p: y0 - p * (y0 - y1) / 60
    for p in (0, 20, 40, 60): c.d.rectangle([x0, Y(p) - 2, x1, Y(p) + 1], fill=LINE); c.t(x0 - 30, Y(p), f'{p}%', 78, MUTE, 400, 'rm')
    parts = [[]]                                     # a new piece of line where Census gives one year by two methods
    for r in rows():
        if r['note'].startswith('new'): parts.append([])
        parts[-1].append((X(r['year']), Y(r['share'])))
    for p in parts: c.d.polygon([(p[0][0], y0)] + p + [(p[-1][0], y0)], fill=SOFT)
    for p in parts: c.d.line(p, fill=ACC, width=24, joint='curve')
    dot = lambda x, y, r=22: c.d.ellipse([x - r, y - r, x + r, y + r], fill=PAPER, outline=ACC, width=9)
    for y in (1979, 1981, 1993, 2013, 2017): dot(X(y), Y(s[y]['share']))
    for y in (1975, 2025): x, z = X(y), Y(s[y]['share']); c.d.ellipse([x - 36, z - 36, x + 36, z + 36], fill=ACCT)
    for y in (1975, 1990, 2005, 2025): b = y in (1975, 2025); c.t(X(y), y0 + 35, str(y), 84, INK if b else MUTE, 700 if b else 400, 'ma')
    c.t(X(1975) + 60, Y(17), f"{s[1975]['share']:.1f}%", 250, INK, 700, 'ls'); c.t(X(1975) + 70, Y(17) + 110, 'in 1975', 92, INK2, 600, 'ls')
    c.t(X(2025) + 50, Y(53), f"{s[2025]['share']:.1f}%", 250, ACCT, 700, 'rs'); c.t(X(2025) + 40, Y(53) + 110, 'in 2025', 92, INK2, 600, 'rs')
    dot(X(1994), Y(5.5)); c.t(X(1994) + 50, Y(5.5), 'questions or method changed', 78, INK2, 400, 'lm')
    c.foot(3185, ['Food stamps, housing aid and tax credits are not counted as income.', 'A household survey; homeless people outside shelters are not in it.', 'Source: Census Bureau, historical poverty tables 3 and 6.']); c.save('CARD.png')
def card2():
    c = Card(3900); y = c.head('United States, everyone, 1975 and 2025', ['The poverty rate fell. The share', 'below half the line rose.'], ['Share of everyone in the United States, by cash income before tax'])
    base, k = 3010, 155; b = 800
    for x, yr in ((L, 1975), (1000, 2025)):
        low, mid, tot = split(yr); m = base - low * k; top = base - tot * k; c.d.rectangle([x, m, x + b, base], fill=ACCT); c.d.rectangle([x, top, x + b, m - 8], fill=MID)
        c.t(x + b / 2, (m + base) / 2, f'{low:.1f}%', 210, PAPER, 700, 'mm'); c.t(x + b / 2, (top + m) / 2, f'{mid:.1f}%', 150, INK, 600, 'mm')
        c.t(x + b / 2, top - 35, f'{tot:.1f}% poor', 120, INK, 700, 'ms'); c.t(x + b / 2, base + 35, str(yr), 110, INK, 700, 'ma')
    c.d.rectangle([L, base, 1800, base + 4], fill=MUTE); low, mid, tot = split(2025); x = 1860
    for i, t in enumerate(('Income from half', 'the poverty line', 'up to the line')): c.t(x, base - (low + mid / 2) * k - 105 + 105 * i, t, 92, INK2, 600, 'lm')
    for i, t in enumerate(('Income below half', 'the poverty line')): c.t(x, base - low / 2 * k - 52 + 105 * i, t, 92, ACCT, 700, 'lm')
    c.foot(3215, ['Below half the line: 6.7% of everyone in 2010, the highest since 1975.', 'Food stamps, housing aid and tax credits are not counted as income.', 'Source: Census Bureau, historical poverty tables 3 and 6.']); c.save('CARD_2.png')
card1(); card2()
