#!/usr/bin/env python3
"""Draws CARD.png from the counted tables: python3 build/draw.py   (needs Pillow). python3 build/draw.py spare FILE draws the second form."""
import os, sys
sys.dont_write_bytecode = True; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import *
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, SOFT = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#eeebe2'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size)
    f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s, kicker, title, sub, H=3600):
        s.im = Image.new('RGB', (W, H), PAPER); s.d = d = ImageDraw.Draw(s.im); s.H = H; x = L
        for ch in kicker: d.text((x, 105), ch, font=font('i', 72, 600), fill=MUTE); x += d.textlength(ch, font=font('i', 72, 600)) + 8
        assert x <= R + 10, x; d.rectangle([L, 218, R, 221], fill=LINE); z = 220
        while max(d.textlength(t, font=font('n', z, 650)) for t in title) > R - L: z -= 2
        for k, t in enumerate(title): s.t(L, 280 + k * int(z * 1.07), t, z, wt=650, k='n')
        s.y = 280 + len(title) * int(z * 1.07) + 45
        for t in sub: s.t(L, s.y, t, 84, INK2); s.y += 106
    def t(s, x, y, v, size, col=INK, wt=400, a='la', k='i'):
        f = font(k, size, wt); b = s.d.textbbox((x, y), v, font=f, anchor=a); assert b[0] >= L - 6 and b[2] <= R + 4 and b[3] <= s.H - 50, ('past the margin', v, b); s.d.text((x, y), v, font=f, fill=col, anchor=a); return b
    def foot(s, y, bold, small, path):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); s.t(L, y + 42, bold, 84, wt=600); y += 158
        for v in small: b = s.t(L, y, v, 70, MUTE); y += 92
        im = s.im.crop((0, 0, W, int(b[3]) + 90)); assert im.size[1] <= 1.2 * W, im.size; im.save(path, optimize=True); print(path.split('/')[-1], im.size)
def line(d, p, col, w):
    d.line(p, fill=col, width=w, joint='curve'); r = w / 2 - 1
    for x, y in p: d.ellipse([x - r, y - r, x + r, y + r], fill=col)
def dot(d, p, col, r=26): d.ellipse([p[0] - r, p[1] - r, p[0] + r, p[1] + r], fill=col)

def card():
    c = Card('PERSONAL BANKRUPTCIES, 2008 TO SEPTEMBER 2026', ['Betting apps spread to 29 States.', 'No wave of bankruptcies followed.'], ['Personal bankruptcy filings a year per 100,000 people'])
    d = c.d; X0, X1, Y1, Y0 = 330, 2130, c.y + 130, 2780; n = len(Q) - 1; X = lambda i: X0 + (i - 3) * (X1 - X0) / (n - 3); Y = lambda v: Y0 - v * (Y0 - Y1) / 520
    for v in (0, 100, 200, 300, 400, 500): d.rectangle([X0, Y(v) - 2, X1, Y(v) + 1], fill=LINE); c.t(X0 - 30, Y(v), str(v), 76, MUTE, a='rm')
    st = AT[2018, 3]; mid = (X(BEFORE) + X(st)) / 2; d.rectangle([mid - 3, Y(415), mid + 2, Y0], fill=MUTE)      # the middle of August 2018
    c.t(mid, Y(415) - 112, 'August 2018', 82, wt=700, a='ls'); c.t(mid, Y(415) - 20, 'the apps start to spread', 76, INK2, a='ls')
    c.t(X(AT[2010, 3]) + 90, Y(500) - 40, 'The wave after the 2008 crash', 76, INK2, 600, 'ls')
    for g, col in ((WITHOUT, INK2), (WITH, ACC)): line(d, [(X(i), Y(rate(g, i))) for i in range(3, n + 1)], col, 20)
    for g, col in ((WITHOUT, INK2), (WITH, ACC)):
        for i in (BEFORE, NOW): dot(d, (X(i), Y(rate(g, i))), col)
    a, b = rate(WITH, BEFORE), rate(WITHOUT, BEFORE)
    c.t(X(st) + 45, Y(a) - 30, f'{a:.0f}', 88, ACC, 700, 'ls'); c.t(X(BEFORE) - 50, Y(b) + 36, f'{b:.0f}', 88, INK2, 700, 'ra')
    a, b = rate(WITH, NOW), rate(WITHOUT, NOW); m = (Y(a) + Y(b)) / 2
    for v, s, u, col, yy, e in ((a, 'With the apps', '29 States', ACC, m - 150, Y(a)), (b, 'Without them', '19 States', INK2, m + 150, Y(b))):
        d.line([(X1 + 30, e), (X1 + 70, yy), (X1 + 92, yy)], fill=col, width=7, joint='curve'); c.t(X1 + 110, yy - 48, f'{v:.0f}', 112, col, 700, 'lm'); w = d.textlength(f'{v:.0f}', font=font('i', 112, 700))
        c.t(X1 + 110 + w + 30, yy - 44, u, 76, col, 700, 'lm'); c.t(X1 + 110, yy + 52, s, 76, col, 600, 'lm')
    for y in (2010, 2014, 2018, 2022, 2026): i = AT[y, 2]; c.t(X(i), Y0 + 42, str(y), 80, INK if y in (2018, 2026) else MUTE, 700 if y in (2018, 2026) else 400, 'ma')
    c.foot(2945, f'Since 2018: down {-change(WITH):.0f}% with the apps, down {-change(WITHOUT):.0f}% without them.',
        ['Nonbusiness cases, twelve months to each quarter. Left out: Nevada (apps since 2010),', 'Missouri (since December 2025) and Washington, D.C. Starts: Aug. 2018 to March 2024.', 'Sources: Federal Judicial Center, U.S. Courts table F-2, Census Bureau, New York Fed.'], os.path.join(ROOT, 'CARD.png'))

def spare(path):
    c = Card('BANKRUPTCIES BEFORE AND AFTER BETTING APPS', ['Betting apps spread to 29 States.', 'No wave of bankruptcies followed.'], ['Bankruptcy filings per person, compared with the 19 States', 'that have no betting apps. Zero = the last year before the start'])
    d = c.d; ks = list(range(-6, 7)); v = {k: (0, 0, 0, 29) if k == -1 else around([k]) for k in ks}
    X0, X1, Y1, Y0 = 400, 2790, c.y + 60, 2720; X = lambda k: X0 + (k + 6) * (X1 - X0) / 12; Y = lambda p: Y0 - (p + 30) * (Y0 - Y1) / 65
    d.polygon([(X(k), Y(v[k][2])) for k in ks] + [(X(k), Y(v[k][1])) for k in ks[::-1]], fill=SOFT)
    for p in (-20, 0, 20): d.rectangle([X0, Y(p) - 2, X1, Y(p) + (3 if p == 0 else 1)], fill=INK2 if p == 0 else LINE); c.t(X0 - 30, Y(p), f'{p:+d}%' if p else '0%', 78, INK if p == 0 else MUTE, 700 if p == 0 else 400, 'rm')
    d.rectangle([X(-.5) - 3, Y(34), X(-.5) + 2, Y0], fill=MUTE); c.t(X(-.5) + 30, Y(33), 'The apps start', 82, wt=700, a='lm')
    line(d, [(X(k), Y(v[k][0])) for k in ks], ACC, 20)
    for k in ks: dot(d, (X(k), Y(v[k][0])), ACC, 22)
    q = X(0)
    while q < X(6): d.rectangle([q, Y(25) - 4, min(q + 40, X(6)), Y(25) + 4], fill=INK2); q += 64
    c.t(X(0), Y(25) - 24, '+25%: a 2026 study of credit files', 72, INK2, 600, 'ls')
    c.t(X(6), Y(v[6][0]) + 100, f'{v[6][0]:.0f}%', 92, ACC, 700, 'rm')
    for k in ks: c.t(X(k), Y0 + 40, f'{k:+d}' if k > 0 else str(k), 74, MUTE, a='ma')
    c.t((X0 + X1) / 2, Y0 + 132, 'Years before and after', 74, MUTE, a='ma')
    c.foot(3000, 'The court record shows no rise after the start.', ['Each State counts the same. Gray: 95% range. Year 6 stands on 8 States.', 'Left out: Nevada, Missouri and Washington, D.C.', 'Sources: Federal Judicial Center, U.S. Courts table F-2, Census Bureau, New York Fed.'], path)
if __name__ == '__main__': spare(sys.argv[2]) if sys.argv[1:2] == ['spare'] else card()
