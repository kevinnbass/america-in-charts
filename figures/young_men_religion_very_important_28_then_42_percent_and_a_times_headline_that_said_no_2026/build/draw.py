#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, VI, AT, QUO, line
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, GREY = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#a39e92'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s): s.i = Image.new('RGB', (W, 4200), PAPER); s.d = ImageDraw.Draw(s.i)
    def t(s, x, y, txt, size, col=INK, wt=400, a='la', k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col, anchor=a); b = s.d.textbbox((x, y), txt, font=f, anchor=a); assert b[0] >= 40 and b[2] <= W - 40, ('runs out', txt, b); return b
    def head(s, kick, title, sub):
        s.t(L, 95, kick.upper(), 72, MUTE, 600); s.d.rectangle([L, 205, R, 208], fill=LINE); y = 250; z = 236
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in title) > R - L: z -= 2
        for l in title: s.t(L, y, l, z, INK, 650, k='n'); y += int(z * 1.05)
        y += 30
        for l in sub: s.t(L, y, l, 84, INK2); y += 108
        return y
    def foot(s, y, src, name):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 36
        for l in src: s.t(L, y, l, 66, MUTE); y += 86
        h = y + 30; print(name, W, h, round(h / W, 3)); assert h <= 1.25 * W, h; s.i.crop((0, 0, W, h)).save(f'{ROOT}/{name}', optimize=True)
def chart(c, men, women, top, bot, labels):
    """Each period stands at its middle: 2000-2001 at 2001.0. Scale from zero to 60."""
    x0, x1 = 300, 2810; X = lambda y: x0 + (y - 2000.6) * (x1 - x0) / (2026.45 - 2000.6); Y = lambda p: bot - p * (bot - top) / 60
    for p in range(0, 61, 20): c.d.rectangle([x0, Y(p) - 2, x1, Y(p) + 1], fill=LINE); c.t(x0 - 30, Y(p), f'{p}%', 76, MUTE, 400, 'rm')
    for s, col, wd, r in ((women, GREY, 16, 15), (men, ACC, 26, 19)):
        pts = [(X(int(k[:4]) + 1), Y(v)) for k, v in s.items()]; c.d.line(pts, fill=col, width=wd, joint='curve')
        for x, y in pts: c.d.ellipse([x - r, y - r, x + r, y + r], fill=col)
    x, y = X(2025), Y(men['2024-2025']); c.d.ellipse([x - 36, y - 36, x + 36, y + 36], fill=ACCT)
    for a, b in ((2001, '2000-01'), (2011, '2010-11'), (2023, '2022-23'), (2025, '2024-25')): c.t(X(a) + (50 if a == 2025 else -75 if a == 2023 else 0), bot + 35, b, 70, INK if a > 2020 else MUTE, 700 if a > 2020 else 400, 'ma')
    for a, p, txt, size, col, wt, an in labels: c.t(X(a), Y(p), txt, size, col, wt, an)
    return X, Y
def card1():
    m, w = line(VI, 'men_18_29'), line(VI, 'women_18_29'); c = Card()
    c.head('United States, ages 18 to 29', ['Young men turned to religion.', 'A Times headline said no.'], ['Share who say religion is "very important" in their life'])
    y23, y25 = m['2022-2023'], m['2024-2025']
    X, Y = chart(c, m, w, 1040, 3130, [(2025.8, 45.5, f'{y25}%', 230, ACCT, 700, 'rs'), (2020.4, 45.5, 'Young men', 100, ACCT, 700, 'rs'), (2001.2, 61, f'Young women {w["2000-2001"]}%', 88, MUTE, 600, 'ls'), (2001.0, 32.5, f'Young men {m["2000-2001"]}%', 88, ACCT, 600, 'ls'), (2022.2, 23.6, f'{y23}%', 130, INK, 700, 'ms'), (2025.9, 25, f'{w["2024-2025"]}%', 88, MUTE, 600, 'rs')])
    def note(when, top, a, b, lines):
        x = X(when); yy = Y(top); c.d.rectangle([x - 3, Y(57), x + 3, yy + 5], fill=INK2); c.d.rectangle([X(2001.0), yy, x + 3, yy + 5], fill=INK2); yy += 22
        bb = c.t(X(2001.0), yy, a, 68, INK, 700); c.t(bb[2] + 22, yy, b, 68, MUTE); yy += 88
        for l in lines: c.t(X(2001.0), yy, l, 96, INK, 600, k='n'); yy += 106
    q = [r['exact_words'] for r in QUO]; cut = q[1].index(' to Them')
    note(2026.06, 20, 'The New York Times, January 22, 2026', 'Opinion, an interview', [f'"{q[0]}"'])
    note(2026.29, 11, 'The New York Times, April 16, 2026', 'news', ['"' + q[1][:cut], q[1][cut + 1:] + '"'])
    c.foot(3270, ['Two years of polls put together for each dot. 2024-25: 295 young men, margin 7 points;', '145 young women, margin 10. Pew Research Center calls its own signals "mixed".', 'Source: Gallup, April 16, 2026.'], 'CARD_2.png')
def card2():
    m, w = line(AT, 'men_18_29'), line(AT, 'women_18_29'); c = Card()
    c.head('United States, ages 18 to 29', ['Young men at services every', 'month: from 33% to 40%'], ['Share who say they go to religious services at least once a month'])
    chart(c, m, w, 1040, 3080, [(2026.35, 43.5, f'{m["2024-2025"]}%', 230, ACCT, 700, 'rs'), (2022.4, 25.8, f'{m["2022-2023"]}%', 190, INK, 700, 'ms'), (2001.2, 61, f'Young women {w["2000-2001"]}%', 88, MUTE, 600, 'ls'), (2001.2, 39.5, f'Young men {m["2000-2001"]}%', 88, ACCT, 600, 'ls')])
    c.foot(3225, ['What people say about themselves, every faith. Two years of polls put together for each dot.', '2024-25: 1,905 young men, margin 3 points; 832 young women (39%), margin 4.', 'Source: Gallup, April 16, 2026.'], 'CARD.png')
if __name__ == '__main__': card1(); card2()
