#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, VI, AT, FIRST, LAST, line
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, WOM, WOMT, MEN = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#1f5650'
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
        s.t(L, y + 30, sub, 88, INK2)
    def foot(s, y, src, name):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 36
        for l in src: s.t(L, y, l, 66, MUTE); y += 86
        h = y + 30; print(name, W, h, round(h / W, 3)); assert h <= 1.25 * W, h; s.i.crop((0, 0, W, h)).save(f'{ROOT}/{name}', optimize=True)
def chart(c, rows, top, bot, ends, names):
    """Each dot stands at the middle of its two years. Scale from zero to 60."""
    w, m = line(rows, 'women_18_29'), line(rows, 'men_18_29'); x0, x1 = 590, 2350
    X = lambda k: x0 + (int(k[:4]) - 2000) * (x1 - x0) / 24; Y = lambda p: bot - p * (bot - top) / 60
    for p in (0, 20, 40, 60): c.d.rectangle([x0, Y(p) - 2, x1, Y(p) + 1], fill=LINE)
    for p in (0, 20, 60): c.t(x0 - 70, Y(p), f'{p}%', 76, MUTE, 400, 'rm')
    for s, col in ((m, MEN), (w, WOM)):
        pts = [(X(k), Y(v)) for k, v in s.items()]; c.d.line(pts, fill=col, width=26, joint='curve')
        for i, (x, y) in enumerate(pts): r = 36 if i in (0, len(pts) - 1) else 19; c.d.ellipse([x - r, y - r, x + r, y + r], fill=col)
    for k, lab in ((FIRST, '2000-2001'), ('2012-2013', '2012-2013'), (LAST, '2024-2025')): c.t(X(k), bot + 35, lab, 78, MUTE if k == '2012-2013' else INK, 400 if k == '2012-2013' else 700, 'ma')
    for s, col, key in ((w, WOMT, 'w'), (m, MEN, 'm')):
        c.t(x0 - 70, Y(s[FIRST]) + ends[key][0], f'{s[FIRST]}%', 185, col, 700, 'rm'); c.t(x1 + 65, Y(s[LAST]) + ends[key][1], f'{s[LAST]}%', 230, col, 700, 'lm')
    for txt, k, p, col in names: c.t(X(k), Y(p), txt, 120, col, 700, 'ms')
def card1():
    c = Card(); c.head('United States, ages 18 to 29', ["Young America's faith changed sides:", 'women left, men came back'], 'Share who say religion is "very important" in their life')
    chart(c, VI, 1020, 2990, {'w': (0, 0), 'm': (0, 0)}, [('Young women', '2012-2013', 54.5, WOMT), ('Young men', '2006-2007', 29.5, MEN)])
    c.foot(3165, ['Each dot is two years of polls put together; the scale starts at zero. 2024-2025: 145 young', 'women, margin 10 points; 295 young men, margin 7. Pew Research Center, 2025-2026: about', 'even on this question. Source: Gallup, April 16, 2026.'], 'CARD.png')
def card2():
    c = Card(); c.head('United States, ages 18 to 29', ["At services, the young", "women's lead is gone"], 'Share who say they go to religious services at least once a month')
    chart(c, AT, 1080, 2990, {'w': (-30, 110), 'm': (40, -110)}, [('Young women', '2008-2009', 56, WOMT), ('Young men', '2006-2007', 33, MEN)])
    c.foot(3165, ['What people say about themselves, every faith. Each dot is two years of polls put together;', 'the scale starts at zero. 2024-2025: 832 young women, margin 4 points; 1,905 young men,', 'margin 3. Source: Gallup, April 16, 2026.'], 'CARD_2.png')
if __name__ == '__main__': card1(); card2()
