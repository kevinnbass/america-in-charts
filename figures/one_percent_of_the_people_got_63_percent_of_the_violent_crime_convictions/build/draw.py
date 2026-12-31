#!/usr/bin/env python3
"""python3 build/draw.py [FOLDER]  draws CARD.png and SPARE_1.png from the study's table (needs Pillow). Without FOLDER it writes into the page's folder."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import study, share_of_top, after, EVERYBODY, ROOT
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, PANEL, ACC, ACCT = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#eeebe2', '#c96442', '#9a3e20'
W, L, R = 3000, 135, 2865
st = study(); ALL = st[0][3]
curve = [(0, 0)] + [(100 * r[2] / EVERYBODY, 100 * r[3] / ALL) for r in reversed(st)]
ONE, CONV = curve[-3]; ANY = curve[-1][0]; TOP = curve[-11]
assert (round(ONE, 2), round(CONV, 1), round(ANY, 1), round(TOP[0], 2), round(TOP[1])) == (1.02, 63.2, 3.9, .12, 20)
STOP = 100 * after(3, st) / ALL

def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size)
    f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f

class Card:
    def __init__(s, kicker, title, sub, H=3600):
        s.im = Image.new('RGB', (W, H), PAPER); s.d = ImageDraw.Draw(s.im); s.H = H; x = L
        for ch in kicker: s.d.text((x, 105), ch, font=font('i', 72, 600), fill=MUTE); x += s.d.textlength(ch, font=font('i', 72, 600)) + 8
        assert x < R; s.rule(218); z = 226
        while max(s.d.textlength(q, font=font('n', z, 650)) for q in title) > R - L: z -= 2
        for k, q in enumerate(title): s.t(L, 280 + k * int(z * 1.07), q, z, wt=650, k='n')
        s.y = 280 + len(title) * int(z * 1.07) + 45; s.t(L, s.y, sub, 90, INK2); s.z = z
    def rule(s, y): s.d.rectangle([L, y, R, y + 3], fill=LINE)
    def t(s, x, y, q, size, col=INK, wt=400, a='la', k='i'):
        f = font(k, size, wt); b = s.d.textbbox((x, y), q, font=f, anchor=a); assert b[0] >= L - 6 and b[2] <= R + 2 and b[3] <= s.H - 40, ('past the margin', q, b)
        s.d.text((x, y), q, font=f, fill=col, anchor=a); return b
    def line(s, p, col=ACC, w=20):
        s.d.line(p, fill=col, width=w, joint='curve')
        for x, y in p: s.d.ellipse([x - w / 2, y - w / 2, x + w / 2, y + w / 2], fill=col)
    def dot(s, x, y, r=32, col=ACC): s.d.ellipse([x - r - 9, y - r - 9, x + r + 9, y + r + 9], fill=PAPER); s.d.ellipse([x - r, y - r, x + r, y + r], fill=col)
    def dash(s, x0, y0, x1, y1, col=MUTE, w=6, on=34, off=24):
        n = ((x1 - x0) ** 2 + (y1 - y0) ** 2) ** .5; q = 0
        while q < n: e = min(q + on, n); s.d.line([x0 + (x1 - x0) * q / n, y0 + (y1 - y0) * q / n, x0 + (x1 - x0) * e / n, y0 + (y1 - y0) * e / n], fill=col, width=w); q += on + off
    def foot(s, y, bold, small):
        s.rule(y); s.t(L, y + 42, bold, 84, wt=600); y += 155
        for q in small: b = s.t(L, y, q, 72, MUTE); y += 95
        s.im = s.im.crop((0, 0, W, int(b[3]) + 95))
    def save(s, name): assert s.im.size[1] <= 1.2 * W, s.im.size; s.im.save(name, optimize=True); print(name.rsplit('/', 1)[-1], s.im.size, 'title', s.z)

KICK = 'BORN IN SWEDEN IN 1958–1980 AND LIVING THERE AT 15'
TITLE = ['1% of the people got 63% of', 'the violent crime convictions']
FOOT = f'A stop after the third could prevent at most {STOP:.0f}%.', [
    '2.4 million people living there at 15. Convictions from 1973 to 2004,', 'not crimes. Sexual crimes not counted.', 'Source: Falk and others, 2014, table 2. The 32% is our count from it.']

def main_card(out):
    c = Card(KICK, TITLE, 'Share of the convictions, the most convicted people first')
    X0, X1, Y1, Y0 = 400, 2765, c.y + 260, 2760; X = lambda p: X0 + p * (X1 - X0) / 100; Y = lambda p: Y0 - p * (Y0 - Y1) / 100
    for p in (0, 25, 50, 75, 100): c.d.rectangle([X0, Y(p) - 2, X1, Y(p) + 1], fill=LINE); c.t(X0 - 45, Y(p), f'{p}%', 78, MUTE, a='rm')
    c.dash(X(0), Y(0), X(100), Y(100)); c.t(X(60), Y(50), 'if everybody had', 78, MUTE); c.t(X(60), Y(50) + 92, 'the same number', 78, MUTE)
    c.line([(X(a), Y(b)) for a, b in curve] + [(X(100), Y(100))], w=24)
    c.dot(X(ONE), Y(CONV), 38); c.dot(X(ANY), Y(100), 30)
    c.t(X(ONE) + 85, Y(CONV) - 8, '1% of the people:', 104, ACCT, 700, 'ls'); c.t(X(ONE) + 85, Y(CONV) + 104, '63% of the convictions', 104, ACCT, 700, 'ls')
    c.t(X(ANY) + 60, Y(100) + 48, '4% of the people: 100%', 84, INK, 600)
    c.t(X1, Y(100) - 42, 'The other 96%: not one violent conviction', 84, INK2, 600, 'rs')
    for p in (0, 25, 50, 75, 100): c.t(X(p), Y0 + 40, f'{p}%', 78, MUTE, a='ma')
    c.t((X0 + X1) / 2, Y0 + 140, 'Share of all people', 80, INK2, a='ma')
    c.foot(Y0 + 285, *FOOT); c.save(os.path.join(out, 'CARD.png'))

def spare(out):
    c = Card(KICK, TITLE, 'Share of the convictions, the most convicted people first')
    X0, X1, Y1, Y0 = 400, 2765, c.y + 230, 2760; X = lambda p: X0 + p * (X1 - X0) / 4.2; Y = lambda p: Y0 - p * (Y0 - Y1) / 100
    for p in (0, 25, 50, 75, 100): c.d.rectangle([X0, Y(p) - 2, X1, Y(p) + 1], fill=LINE); c.t(X0 - 45, Y(p), f'{p}%', 78, MUTE, a='rm')
    c.line([(X(a), Y(b)) for a, b in curve] + [(X1, Y(100))], w=24)
    c.d.rectangle([X(ONE) - 3, Y(CONV), X(ONE) + 2, Y0], fill=ACC)
    c.dot(*map(lambda f, v: f(v), (X, Y), TOP), 30); c.dot(X(ONE), Y(CONV), 40); c.dot(X(ANY), Y(100), 30)
    c.t(X(TOP[0]) + 60, Y(TOP[1]) + 6, '0.1%:', 80, INK2, 600, 'lm'); c.t(X(TOP[0]) + 60, Y(TOP[1]) + 100, '20%', 80, INK2, 600, 'lm')
    c.t(X(ONE) + 80, Y(CONV) + 80, '1% of the people:', 104, ACCT, 700, 'ls'); c.t(X(ONE) + 80, Y(CONV) + 200, '63% of the convictions', 104, ACCT, 700, 'ls')
    c.t(X1, Y(74), '3.9% of the people:', 84, INK, 600, 'ra'); c.t(X1, Y(74) + 100, '100%', 84, INK, 600, 'ra')
    c.t(X1, Y(12), 'The other 96%: not one violent conviction', 84, INK2, 600, 'rs')
    for p in (0, 1, 2, 3, 4): c.t(X(p), Y0 + 40, f'{p}%', 78, INK if p == 1 else MUTE, 700 if p == 1 else 400, 'ma')
    c.t((X0 + X1) / 2, Y0 + 140, 'Share of all people', 80, INK2, a='ma')
    c.foot(Y0 + 285, *FOOT); c.save(os.path.join(out, 'SPARE_1.png'))

if __name__ == '__main__':
    out = sys.argv[1] if len(sys.argv) > 1 else ROOT; main_card(out); spare(out)
