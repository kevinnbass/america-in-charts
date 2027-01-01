#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, series, alone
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
    s = series(); c = Card(3750); c.head('United States, 1890 to 2025', ['Almost 1 in 3 men around 40', 'has never married'], ['Share of men aged 35 to 44 who have never been married'])
    x0, x1, y0, y1 = 280, 2770, 3060, 1130; X = lambda y: x0 + (y - 1890) * (x1 - x0) / 135; Y = lambda p: y0 - p * (y0 - y1) / 33
    for p in (0, 10, 20, 30): c.d.rectangle([x0, Y(p) - 2, x1, Y(p) + 1], fill=LINE); c.t(x0 - 30, Y(p), f'{p}%', 78, MUTE, 400, 'rm')
    pts = [(X(y), Y(p)) for y, p in s.items()]
    c.d.polygon([(x0, y0)] + pts + [(x1, y0)], fill=SOFT)
    c.d.line(pts, fill=ACC, width=22, joint='curve')
    for (x, y), yr in zip(pts, s): r = 34 if yr in (1970, 2025) else 17; c.d.ellipse([x - r, y - r, x + r, y + r], fill=ACCT if r == 34 else ACC)
    for y in (1890, 1930, 1970, 2000, 2025): b = y in (1970, 2025); c.t(X(y), y0 + 35, str(y), 84, INK if b else MUTE, 700 if b else 400, 'ma')
    c.t(X(1900), Y(s[1900]) - 60, f'{s[1900]:.0f}% in 1900', 84, INK2, 600, 'ls')
    c.t(X(1970), Y(s[1970]) + 235, '1 in 13', 190, INK, 700, 'ms'); c.t(X(1970), Y(s[1970]) + 345, f'{s[1970]:.1f}% in 1970', 84, INK2, 600, 'ms')
    c.t(X(2025) - 150, Y(30) - 135, 'Almost 1 in 3', 190, ACCT, 700, 'rs'); c.t(X(2025) - 150, Y(30) - 30, f'{s[2025]:.1f}% in 2025', 84, INK2, 600, 'rs')
    c.foot(3235, ['Dots: each census 1890 to 2000, then each yearly survey 2010 to 2025 (none in 2020).', 'Source: U.S. Census Bureau, censuses and American Community Survey.']); c.save('CARD.png')
def card2():
    a = alone(); c = Card(3750); c.head('United States, 1967 to 2023', ['Middle-aged men now live alone', 'more often than women'], ['Share of people aged 35 to 64 who live by themselves'])
    x0, x1, y0, y1 = 280, 2330, 3060, 1130; X = lambda y: x0 + (y - 1967) * (x1 - x0) / 56; Y = lambda p: y0 - p * (y0 - y1) / 15
    for p in (0, 5, 10, 15): c.d.rectangle([x0, Y(p) - 2, x1, Y(p) + 1], fill=LINE); c.t(x0 - 30, Y(p), f'{p}%', 78, MUTE, 400, 'rm')
    last = {q[0]: q for q in a if not q[1].endswith('r')}; v = [last[y] for y in sorted(last)]
    for k, col, wd in ((3, MUTE, 15), (2, ACC, 24)): c.d.line([(X(q[0]), Y(q[k])) for q in v], fill=col, width=wd, joint='curve')
    for k, col in ((3, MUTE), (2, ACCT)):
        for y in (1970, 2023): x, z = X(y), Y(last[y][k]); c.d.ellipse([x - 30, z - 30, x + 30, z + 30], fill=col)
    c.t(X(1970) + 25, Y(last[1970][2]) + 145, f'1970: men {last[1970][2]:.1f}%', 104, ACCT, 700, 'ls'); c.t(X(1970) - 30, Y(11.5), f'1970: women {last[1970][3]:.1f}%', 104, INK2, 700, 'ls')
    c.t(x1 + 60, Y(last[2023][2]) - 25, f'Men', 100, ACCT, 700, 'ls'); c.t(x1 + 60, Y(last[2023][2]) + 95, f'{last[2023][2]:.1f}%', 130, ACCT, 700, 'ls')
    c.t(x1 + 60, Y(last[2023][3]) + 110, 'Women', 100, INK2, 700, 'ls'); c.t(x1 + 60, Y(last[2023][3]) + 230, f'{last[2023][3]:.1f}%', 130, INK2, 700, 'ls')
    for y in (1970, 1995, 2023): c.t(X(y), y0 + 35, str(y), 84, INK, 700, 'ma')
    c.d.rectangle([X(1995) - 2, Y(10.2), X(1995) + 1, y0], fill=MUTE); c.t(X(1995) + 35, Y(4.2), 'Men ahead', 88, INK2, 600, 'ls'); c.t(X(1995) + 35, Y(4.2) + 105, 'since 1995', 88, INK2, 600, 'ls')
    c.foot(3235, ['Source: U.S. Census Bureau, Current Population Survey, table AD-3,', 'released November 2024. 2023 is the newest year in the table.']); c.save('CARD_2.png')
card1(); card2()
