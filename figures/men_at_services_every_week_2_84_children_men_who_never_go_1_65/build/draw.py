#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, SPAN, pair, people
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, SOFT, GREY = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#f1dcd2', '#a8a398'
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
    c = Card(3750); y = c.head('United States, people aged 40 to 59', ['Churchgoing men have', 'the bigger families'], ['Children per person, by how often he or she goes', 'to religious services of any faith']) + 75
    x0 = 870; unit = (R - 450 - x0) / 2.85
    for sex in ('men', 'women'):
        p = pair(people(sex)); big = sex == 'men'; h = 290 if big else 170; z = 190 if big else 120
        c.t(L, y, sex.capitalize(), 130 if big else 105, INK, 700); y += 190 if big else 155
        for who, v, col, tc in (('go every week', p[2], ACCT if big else ACC, ACCT), ('never go', p[3], GREY, INK2)):
            c.t(L, y + h / 2, who, 92, INK2, 600, 'lm'); c.d.rectangle([x0, y, x0 + v * unit, y + h], fill=col); c.t(x0 + v * unit + 35, y + h / 2, f'{v:.2f}', z if big else 120, tc, 700, 'lm'); y += h + 30
        y += 75 if big else 30
    m, w = pair(people('men')), pair(people('women'))
    c.foot(y + 20, ['Weekly and never are the two ends. Most people stand between them.', f'Asked, weekly and never: {m[0]} and {m[1]} men, {w[0]} and {w[1]} women.', 'Source: General Social Survey, 2021, 2022 and 2024.']); c.save('CARD.png')
def card2():
    Q = [pair(people('men', p)) for p in SPAN]; c = Card(3750)
    c.head('United States, men aged 40 to 59', ['Two groups of men: 0.2 children', 'apart in the 1970s, 1.2 now'], ['Children per man, by how often he goes to religious', 'services of any faith'])
    x0, x1, y0, y1 = 330, 2290, 2900, 950; X = lambda i: x0 + i * (x1 - x0) / 5; Y = lambda v: y0 - v * (y0 - y1) / 3.5
    for v in range(4): c.d.rectangle([250, Y(v) - 2, x1 + 60, Y(v) + 1], fill=LINE); c.t(220, Y(v), str(v), 84, MUTE, 400, 'rm')
    a, b = [(X(i), Y(q[2])) for i, q in enumerate(Q)], [(X(i), Y(q[3])) for i, q in enumerate(Q)]
    c.d.polygon(a + b[::-1], fill=SOFT)
    for pts, col in ((b, GREY), (a, ACCT)):
        c.d.line(pts, fill=col, width=26, joint='curve')
        for x, y in pts: c.d.ellipse([x - 28, y - 28, x + 28, y + 28], fill=col)
    for i, (p, q) in enumerate(zip(SPAN, Q)):
        end = i in (0, 5); lab = f'{p[:3]}0s' if i < 5 else '2021-24'; c.t(X(i), y0 + 40, lab, 84, INK if end else MUTE, 700 if end else 400, 'ma')
        if not end: c.t(X(i), (Y(q[2]) + Y(q[3])) / 2, f'{q[4]:.1f}', 84, INK2, 600, 'mm')
        else: c.t(X(i) + (-20 if i == 0 else 55), Y(q[2]) - 60 if i == 0 else Y(q[2]), f'{q[2]:.2f}', 120, ACCT, 700, 'ls' if i == 0 else 'lm'); c.t(X(i) + (-20 if i == 0 else 55), Y(q[3]) + 130 if i == 0 else Y(q[3]), f'{q[3]:.2f}', 120, INK2, 700, 'la' if i == 0 else 'lm')
    c.t(x1 + 55, Y(Q[5][2]) + 75, 'go every week', 74, ACCT, 600); c.t(x1 + 55, Y(Q[5][3]) + 75, 'never go', 74, INK2, 600); c.t(x1 + 55, (Y(Q[5][2]) + Y(Q[5][3])) / 2 + 45, f'{Q[5][4]:.1f} apart', 100, INK, 700, 'lm')
    n = [k for q in Q for k in q[:2]]
    c.foot(3070, ['Surveys of each decade together. Since 2021 many people answer online.', f'Between {min(n)} and {max(n)} men asked in each group and decade.', 'Source: General Social Survey, 1972 to 2024.']); c.save('CARD_2.png')
card1(); card2()
