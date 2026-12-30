#!/usr/bin/env python3
"""Draws CARD.png from tables/ (needs Pillow). python3 build/draw.py [--spare FILE]"""
import csv, os, sys
from PIL import Image, ImageDraw, ImageFont
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); T = os.path.join(ROOT, 'tables')
tab = lambda n: list(csv.DictReader(open(os.path.join(T, next(x for x in os.listdir(T) if x.startswith(n)))), delimiter='\t'))
MEN = {int(r['school_year_ending']): float(r['percent_men_elementary']) for r in tab('1_')}
WOM = {int(r['school_year_ending']): float(r['percent_women']) for r in tab('2_')}
PAPER, INK, INK2, MUTE, LINE, ACC, BLUE = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#275a82'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size)
    f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s, H): s.H = H; s.im = Image.new('RGB', (W, H), PAPER); s.d = ImageDraw.Draw(s.im)
    def t(s, x, y, txt, size, col=INK, wt=400, a='la', k='i'):
        f = font(k, size, wt); b = s.d.textbbox((x, y), txt, font=f, anchor=a); assert b[0] >= L - 8 and b[2] <= R + 4 and b[3] <= s.H - 40, ('past the margin', txt, b); s.d.text((x, y), txt, font=f, fill=col, anchor=a); return b
    def head(s, kick, title, sub):
        x = L
        for ch in kick: s.d.text((x, 105), ch, font=font('i', 72, 600), fill=MUTE); x += s.d.textlength(ch, font=font('i', 72, 600)) + 8
        assert x < R; s.d.rectangle([L, 218, R, 221], fill=LINE); z = 230
        while max(s.d.textlength(q, font=font('n', z, 650)) for q in title) > R - L: z -= 2
        for k, q in enumerate(title): s.t(L, 280 + k * int(z * 1.07), q, z, wt=650, k='n')
        y = 280 + len(title) * int(z * 1.07) + 45
        for q in sub: s.t(L, y, q, 86, INK2); y += 112
        return y
    def foot(s, y, bold, small):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); s.t(L, y + 42, bold, 84, wt=600); q = y + 155
        for x in small: b = s.t(L, q, x, 70, MUTE); q += 92
        s.im = s.im.crop((0, 0, W, int(b[3]) + 90)); assert s.im.size[1] <= 1.2 * W, s.im.size
    def dot(s, x, y, r, col): s.d.ellipse([x - r, y - r, x + r, y + r], fill=col)
TITLE = ['Men are rarer in elementary', 'teaching than women in engineering']
SRC = ['Public schools; bachelor\'s degrees, engineering technologies included.', 'Dashed: the years between 1971 and 1988.', 'Source: U.S. Department of Education, tables 209.22 and 325.45, and NEA.']
def main(out):
    c = Card(3700); y = c.head('SHARES IN THE UNITED STATES, 1960 TO 2021', TITLE, ["Men's share of elementary school teachers,", "women's share of engineering degrees"])
    X0, X1, Y1, Y0 = 330, 2090, y + 130, 2840; X = lambda q: X0 + (q - 1960) * (X1 - X0) / 61; Y = lambda p: Y0 - p * (Y0 - Y1) / 25
    for p in (0, 10, 20): c.d.rectangle([X0, Y(p) - 2, X1, Y(p) + 1], fill=LINE); c.t(X0 - 30, Y(p), f'{p}%', 78, MUTE, a='rm')
    for q in (1960, 1980, 2000, 2021): b = q in (1980, 2021); c.t(X(q), Y0 + 46, str(q), 80, INK if b else MUTE, 700 if b else 400, 'ma')
    c.d.rectangle([X(1980) - 2, Y(24.8), X(1980) + 1, Y0], fill=MUTE)
    for k, (s, w) in enumerate((('1980', 700), ('Congress passes a law', 600), ('for women in science', 600))): c.t(X(1980) + 34, Y(24.8) + k * 100, s, 92 if not k else 76, INK if not k else INK2, w)
    w = [(X(q), Y(WOM[q])) for q in sorted(WOM) if q >= 1960]; c.d.line(w, fill=ACC, width=20, joint='curve')
    for a in w: c.dot(*a, 9, ACC)
    a = [(X(q), Y(MEN[q])) for q in sorted(MEN)]; n = sorted(MEN).index(1988); c.d.line(a[:n], fill=BLUE, width=20, joint='curve'); c.d.line(a[n:], fill=BLUE, width=20, joint='curve')
    (xa, ya), (xb, yb) = a[n - 1], a[n]; m = 13
    for i in range(m): u, v = (i + .25) / m, (i + .75) / m; c.d.line([(xa + (xb - xa) * u, ya + (yb - ya) * u), (xa + (xb - xa) * v, ya + (yb - ya) * v)], fill=BLUE, width=12)
    for i, q in enumerate(a): c.dot(*q, 17 if i >= n else 9, BLUE)
    for q, col in ((a[-1], BLUE), (w[-1], ACC)): c.dot(*q, 30, col)
    for (x, v), big, l1, l2, col in ((w[-1], f'{WOM[2021]:.0f}%', 'Women in', 'engineering', ACC), (a[-1], f'{MEN[2021]:.0f}%', 'Men teaching', 'elementary', BLUE)):
        c.t(X1 + 70, v - 95, big, 190, col, 700, 'lm'); c.t(X1 + 70, v + 22, l1, 90, col, 700); c.t(X1 + 70, v + 126, l2, 90, col, 700)
    c.t(X(1961), Y(16.7), f'{MEN[1961]:.0f}% Men', 88, BLUE, 700, 'ls'); c.t(X(1960) + 12, Y(1.5), f'{WOM[1960]:.1f}%', 88, ACC, 700, 'ls'); c.t(X(1960) + 12, Y(1.5) - 98, 'Women', 88, ACC, 700, 'ls')
    c.foot(3000, 'In 1971 it was 16% men and 1% women.', SRC); c.im.save(out, optimize=True); print(out, c.im.size)
def spare(out):
    c = Card(3700); y = c.head('SHARES IN THE UNITED STATES, 1971 AND 2021', TITLE, ['Fifty years apart'])
    top = y + 60; bw = 1780; X = lambda p: L + p * bw / 24
    for k, (lab, d, col) in enumerate((('Women among new engineering graduates', WOM, ACC), ('Men among elementary school teachers', MEN, BLUE))):
        q = top + k * 960; c.t(L, q, lab, 100, col, 700)
        for j, yr in enumerate((1971, 2021)):
            v = q + 190 + j * 330; c.t(L, v + 110, str(yr), 92, INK if j else MUTE, 700 if j else 400, 'lm')
            x0 = L + 300; c.d.rectangle([x0, v, x0 + max(14, d[yr] * bw / 24), v + 220], fill=col)
            c.t(x0 + max(14, d[yr] * bw / 24) + 50, v + 110, f'{d[yr]:.0f}%', 190, col, 700, 'lm')
    e = top + 1920; c.foot(e, 'Women went from 1% to 23%. Men went from 16% to 11%.', [SRC[0], SRC[2]]); c.im.save(out, optimize=True); print(out, c.im.size)
if __name__ == '__main__':
    spare(sys.argv[2]) if sys.argv[1:2] == ['--spare'] else main(os.path.join(ROOT, 'CARD.png'))
