#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, series, july
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, SOFT = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#f1dcd2'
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
        for l in sub: s.t(L, y, l, 90, INK2); y += 115
        return y
    def foot(s, y, src):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 40
        for l in src: s.t(L, y, l, 70, MUTE); y += 90
        s.i = s.i.crop((0, 0, W, y + 40)); s.h = y + 40
    def save(s, n): assert s.h <= 1.25 * W, s.h; s.i.save(f'{ROOT}/{n}', optimize=True)
def card1():
    s = {y: p for y, (p, _) in series().items()}; c = Card(3750); c.head('United States, 1950 to 2026', ['Half of teenage boys had a job.', "Now it's 3 in 10."], ['Share of boys aged 16 to 19 who have a job'])
    x0, x1, y0, y1 = 280, 2770, 3060, 1180; X = lambda y: x0 + (y - 1950) * (x1 - x0) / 76; Y = lambda p: y0 - p * (y0 - y1) / 70
    for p in (0, 20, 40, 60): c.d.rectangle([x0, Y(p) - 2, x1, Y(p) + 1], fill=LINE); c.t(x0 - 30, Y(p), f'{p}%', 78, MUTE, 400, 'rm')
    pts = [(X(y), Y(p)) for y, p in s.items()]; c.d.polygon([(x0, y0)] + pts + [(x1, y0)], fill=SOFT); c.d.line(pts, fill=ACC, width=24, joint='curve')
    for y in (1979, 2026): x, z = X(y), Y(s[y]); c.d.ellipse([x - 36, z - 36, x + 36, z + 36], fill=ACCT)
    for y in (1950, 1979, 2000, 2026): b = y in (1979, 2026); c.t(X(y), y0 + 35, str(y), 84, INK if b else MUTE, 700 if b else 400, 'ma')
    c.d.rectangle([X(1979) - 300, Y(60) - 10, X(1979) + 300, Y(60) + 10], fill=PAPER); c.t(X(1979), Y(s[1979]) - 185, f'{s[1979]:.0f}%', 250, INK, 700, 'ms'); c.t(X(1979), Y(s[1979]) - 85, 'in 1979', 92, INK2, 600, 'ms')
    c.t(X(2026), Y(s[2026]) - 275, f'{s[2026]:.0f}%', 250, ACCT, 700, 'rs'); c.t(X(2026), Y(s[2026]) - 175, 'in 2026', 92, INK2, 600, 'rs')
    c.foot(3235, ['Yearly averages, 2026: January to November. Some years before 1994 are estimates.', 'Source: Census Bureau and Bureau of Labor Statistics, Current Population Survey.']); c.save('CARD.png')
def card2():
    s = july(); c = Card(3750); c.head('United States, every July from 1994 to 2026', ['The summer job was cut in half'], ['Share of boys aged 16 and 17 who had a job in July'])
    x0, x1, y0, y1 = 280, 2850, 2930, 900; n = len(s); g = (x1 - x0) / n; Y = lambda p: y0 - p * (y0 - y1) / 60
    for p in (0, 20, 40): c.d.rectangle([x0, Y(p) - 2, x1, Y(p) + 1], fill=LINE); c.t(x0 - 30, Y(p), f'{p}%', 78, MUTE, 400, 'rm')
    for i, (y, p) in enumerate(s.items()):
        b = y in (1994, 2026); c.d.rectangle([x0 + i * g + 9, Y(p), x0 + (i + 1) * g - 9, y0], fill=ACCT if b else '#dc9a80')
    c.t(x0 + 5, Y(s[1995]) - 150, f'{s[1994]:.0f}%', 230, INK, 700, 'ls'); c.t(x0 + 5, Y(s[1995]) - 50, 'in July 1994', 92, INK2, 600, 'ls')
    c.t(x1 - 5, Y(s[2021]) - 150, f'{s[2026]:.0f}%', 230, ACCT, 700, 'rs'); c.t(x1 - 5, Y(s[2021]) - 50, 'in July 2026', 92, INK2, 600, 'rs')
    for y in (1994, 2000, 2010, 2020, 2026): i = y - 1994; b = y in (1994, 2026); c.t(min(max(x0 + (i + .5) * g, x0 + 60), x1 - 60), y0 + 35, str(y), 84, INK if b else MUTE, 700 if b else 400, 'ma')
    c.foot(3110, ['Our count from the public files of the monthly household survey.', 'Source: U.S. Census Bureau, Current Population Survey, each July.']); c.save('CARD_2.png')
card1(); card2()
