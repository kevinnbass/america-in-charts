#!/usr/bin/env python3
"""Draws the card from the tables (needs Pillow).
  python3 build/draw.py               writes CARD.png and the three previews
  python3 build/draw.py --ages FILE   writes the second picture, every age in 2002 and 2025"""
import csv, os, sys
sys.dont_write_bytecode = True
from PIL import Image, ImageDraw, ImageFont
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
tab = lambda n: list(csv.reader(open(f'{ROOT}/tables/{n}', encoding='utf-8'), delimiter='\t'))[1:]
PAPER, INK, INK2, MUTE, LINE, ACC, BLUE = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#275a82'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(f'{ROOT}/build/fonts/' + ('newsreader' if kind == 'n' else 'inter') + '.woff2', size)
    f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s, kicker, title, sub):
        s.H = 3700; s.im = Image.new('RGB', (W, s.H), PAPER); s.d = ImageDraw.Draw(s.im); x = L
        for ch in kicker: s.d.text((x, 105), ch, font=font('i', 72, 600), fill=MUTE); x += s.d.textlength(ch, font=font('i', 72, 600)) + 8
        assert x < R; s.d.rectangle([L, 218, R, 221], fill=LINE); z = 236
        while max(s.d.textlength(q, font=font('n', z, 650)) for q in title) > R - L: z -= 2
        for k, q in enumerate(title):
            s.t(L, 280 + k * int(z * 1.07), q, z, wt=650, k='n')
            if '+' in q:  # the font's plus sign is thinner than its letters: drawn once more with a heavier line
                f = font('n', z, 650); s.d.text((L + s.d.textlength(q[:q.index('+') + 1], font=f) - s.d.textlength('+', font=f), 280 + k * int(z * 1.07)), '+', font=f, fill=INK, stroke_width=5, stroke_fill=INK)
        s.y = 280 + len(title) * int(z * 1.07) + 45; s.t(L, s.y, sub, 90, INK2)
    def t(s, x, y, q, size, col=INK, wt=400, a='la', k='i'):
        f = font(k, size, wt); b = s.d.textbbox((x, y), q, font=f, anchor=a); assert b[0] >= L - 6 and b[2] <= R + 2, ('past the margin', q, b); s.d.text((x, y), q, font=f, fill=col, anchor=a); return b
    def foot(s, y, bold, lines, out):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); s.t(L, y + 42, bold, 84, wt=600); q = y + 155
        for l in lines: b = s.t(L, q, l, 72, MUTE); q += 95
        im = s.im.crop((0, 0, W, int(b[3]) + 95)); assert im.size[1] <= 1.2 * W, im.size; im.save(out, optimize=True); print(out, im.size); return im
SRC = 'Source: SAMHSA, National Survey on Drug Use and Health, 2002 to 2025.'
def lines():
    T = {int(r[0]): (float(r[1]), float(r[5])) for r in tab('1_past_month_use_2002_2025.tsv')}
    c = Card('MARIJUANA IN THE UNITED STATES, 2002 TO 2025', ['Marijuana is now more common', 'at 65+ than at 12 to 17'], 'Share who used it in the past month'); d = c.d
    X0, X1, Y1, Y0 = 330, 2060, c.y + 210, 2800; X = lambda y: X0 + (y - 2002) * (X1 - X0) / 23; Y = lambda p: Y0 - p * (Y0 - Y1) / 9
    for p in (0, 3, 6, 9): d.rectangle([X0, Y(p) - 2, X1, Y(p) + 1], fill=LINE); c.t(X0 - 30, Y(p), f'{p}%', 78, MUTE, a='rm')
    d.rectangle([X(2023) - 2, Y(9), X(2023) + 1, Y0], fill=MUTE)
    for y in (2002, 2010, 2023): b = y != 2010; c.t(X(y), Y0 + 46, str(y), 80, INK if b else MUTE, 700 if b else 400, 'ma')
    for i, col in ((0, BLUE), (1, ACC)):
        p = [(X(y), Y(v[i])) for y, v in sorted(T.items())]; d.line(p, fill=col, width=20, joint='curve')
        for x, v in p: d.ellipse([x - 9, v - 9, x + 9, v + 9], fill=col)
        for x, v in (p[0], p[-1]): d.ellipse([x - 27, v - 27, x + 27, v + 27], fill=col)
    a, z = T[2002], T[2025]
    c.t(X(2002) + 40, Y(a[0]) - 45, f'{a[0]}%', 100, BLUE, 700, 'ls'); c.t(X(2002) + 10, Y(a[1]) - 55, f'{a[1]}%', 100, ACC, 700, 'ls')
    c.t(X(2023) - 40, Y(9) + 18, '65+ first ahead in 2023', 80, INK, 600, 'ra')
    for v, col, n in ((z[1], ACC, '65 and older'), (z[0], BLUE, 'Ages 12 to 17')): c.t(X1 + 70, Y(v) - 8, f'{v}%', 170, col, 700, 'lm'); c.t(X1 + 74, Y(v) + 122, n, 92, col, 700, 'lm')
    c.t(X1 + 74, Y(z[1]) - 170, '2025', 92, wt=700, a='lm')
    return c.foot(2990, 'Close to level from 2021 to 2024, two points apart in 2025.', ['Asked: people 12 and older outside institutions. Since late 2020 also on the web.', 'Inside the younger group: 9.2% at ages 16 and 17 in 2025.', SRC], f'{ROOT}/CARD.png')
def ages(out):
    c = Card('MARIJUANA IN THE UNITED STATES, 2002 AND 2025', ['Marijuana use rose in every age', 'group since 2002, except kids'], 'Share who used it in the past month'); d = c.d
    X0, X1 = 1010, 2620; X = lambda p: X0 + p * (X1 - X0) / 25; y = c.y + 330
    c.t(X(8.2), y - 105, '2002', 80, MUTE, 700, 'ms')
    for n, p, q, _ in tab('2_every_age_2002_and_2025.tsv'):
        p, q = float(p), float(q); col = BLUE if q < p else ACC; d.rectangle([X0, y + 140, X1, y + 142], fill=LINE)
        c.t(L, y, ('Ages ' if n[0:2] != '65' else '') + n, 88, col if q < p else INK, 700, 'lm'); d.line([X(p), y, X(q), y], fill=col, width=20)
        d.ellipse([X(p) - 26, y - 26, X(p) + 26, y + 26], fill=PAPER, outline=MUTE, width=9); d.ellipse([X(q) - 30, y - 30, X(q) + 30, y + 30], fill=col)
        s = 1 if q > p else -1; c.t(X(q) + 55 * s, y, f'{q}%', 92, col, 700, 'lm' if s > 0 else 'rm'); c.t(X(p) - 50 * s, y, f'{p}%', 76, MUTE, 500, 'rm' if s > 0 else 'lm'); y += 285
    c.foot(y - 60, 'Kids 12 to 17 fell by three points. All others rose.', ['Gray ring: 2002. Full dot: 2025. Since late 2020 people also answer on the web.', SRC.replace('2002 to', '2002 and')], out)
if __name__ == '__main__':
    if '--ages' in sys.argv: ages(sys.argv[sys.argv.index('--ages') + 1])
    else:
        im = lines()
        for w in (390, 430, 1000): im.resize((w, round(im.size[1] * w / W)), Image.LANCZOS).save(f'{ROOT}/preview{w}.png', optimize=True)
