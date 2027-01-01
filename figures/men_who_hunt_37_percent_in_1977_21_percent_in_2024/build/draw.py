#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, YEARS, YOUNG, OLD, share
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
        for l in sub: s.t(L, y, l, 84, INK2); y += 108
        return y
    def foot(s, y, src):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 40
        for l in src: s.t(L, y, l, 70, MUTE); y += 90
        s.i = s.i.crop((0, 0, W, y + 40)); s.h = y + 40
    def save(s, n): assert s.h <= 1.25 * W, s.h; s.i.save(f'{ROOT}/{n}', optimize=True)
def chart(name, title, sub, m, f, top, labels, foot):
    c = Card(3750); c.head('United States, 1977 to 2024', title, sub)
    x0, x1, y0, y1 = 280, 2760, 3070, 1130; X = lambda y: x0 + (y - 1977) * (x1 - x0) / 47; Y = lambda p: y0 - p * (y0 - y1) / top
    for p in range(0, top + 1, 10): c.d.rectangle([x0, Y(p) - 2, x1, Y(p) + 1], fill=LINE); c.t(x0 - 30, Y(p), f'{p}%', 78, MUTE, 400, 'rm')
    pts = [(X(y), Y(p)) for y, p in m.items()]; c.d.polygon([(x0, y0)] + pts + [(x1, y0)], fill=SOFT); c.d.line([(X(y), Y(p)) for y, p in f.items()], fill='#a39e92', width=14, joint='curve'); c.d.line(pts, fill=ACC, width=24, joint='curve')
    for y in YEARS: c.d.ellipse([X(y) - 15, Y(m[y]) - 15, X(y) + 15, Y(m[y]) + 15], fill=ACC)
    for y in (1977, 2024): x, z = X(y), Y(m[y]); c.d.ellipse([x - 36, z - 36, x + 36, z + 36], fill=ACCT); z = Y(f[y]); c.d.ellipse([x - 24, z - 24, x + 24, z + 24], fill=MUTE)
    for y in (1977, 1990, 2010, 2024): b = y in (1977, 2024); c.t(X(y), y0 + 35, str(y), 84, INK if b else MUTE, 700 if b else 400, 'ma')
    boxes = []
    for y, p, txt, size, col, wt, a in labels: boxes.append((txt, c.t(X(y), Y(p), txt, size, col, wt, a)))
    for i, (ta, p) in enumerate(boxes):
        for tb, q in boxes[i + 1:]: assert p[2] < q[0] or q[2] < p[0] or p[3] < q[1] or q[3] < p[1], ('labels overlap', ta, tb)
        for v in range(0, top + 1, 10): assert not p[1] - 4 < Y(v) < p[3] + 4, ('grid line in label', ta, v)
    for n, s in (('first line', m), ('grey line', f)):
        q = [(X(y), Y(p)) for y, p in s.items()]
        for (xa, ya), (xb, yb) in zip(q, q[1:]):
            for i in range(41):
                x, z = xa + (xb - xa) * i / 40, ya + (yb - ya) * i / 40
                for txt, b in boxes: assert not (b[0] - 20 < x < b[2] + 20 and b[1] - 20 < z < b[3] + 20), ('label on the ' + n, txt, round(x), round(z))
    c.foot(3245, foot); c.save(name)
S = lambda **k: {y: share([y], **k) for y in YEARS}
m, w, a, o = S(), S(sex='women'), S(age=YOUNG), S(age=OLD)
SRC = 'Source: General Social Survey, NORC at the University of Chicago. Our count.'
chart('CARD.png', ['37% of men said they hunt', 'in 1977. In 2024, 21%.'], ['Share of men and women who say they go hunting'], m, w, 50, [
    (1978.6, 41.5, f'{m[1977]:.0f}%', 250, INK, 700, 'ls'), (1989, 41.5, 'of men in 1977', 92, INK2, 600, 'ls'),
    (2024.4, 30.5, f'{m[2024]:.0f}%', 250, ACCT, 700, 'rs'), (2024.4, 27.3, 'of men in 2024', 92, INK2, 600, 'rs'),
    (1978, 10.7, f'Women {w[1977]:.0f}%', 92, MUTE, 600, 'ls'), (2024, 10.7, f'Women {w[2024]:.0f}%', 92, MUTE, 600, 'rs')], ['Every survey with the question. Adults 18 and older.', SRC])
chart('CARD_2.png', ['45% of young men said they', 'hunt in 1977. In 2024, 20%.'], ['Share of men who say they go hunting, by age'], a, o, 60, [
    (1978.6, 51.3, f'{a[1977]:.0f}%', 250, INK, 700, 'ls'), (1990.2, 51.3, 'of men under 35 in 1977', 92, INK2, 600, 'ls'),
    (2024.4, 41.3, f'{a[2024]:.0f}%', 250, ACCT, 700, 'rs'), (2024.4, 36.3, 'of men under 35 in 2024', 92, INK2, 600, 'rs'),
    (1978, 4.5, f'Men 55 and older {o[1977]:.0f}%', 92, MUTE, 600, 'ls'), (2024, 4.5, f'Men 55 and older {o[2024]:.0f}%', 92, MUTE, 600, 'rs')], [f'Every survey with the question. 2024: 244 men under 35.', SRC])
