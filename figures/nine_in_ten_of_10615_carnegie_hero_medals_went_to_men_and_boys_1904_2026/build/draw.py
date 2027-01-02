#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, numbers
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, SOFT, PALE, GREY = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#f1dcd2', '#e9b9a5', '#bdb7aa'
W, L, R = 3000, 135, 2865
N = numbers()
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
    def medal(s, x, y, r, col, rib):
        """one medal: a ribbon of two bands, a disc and a ring in it"""
        d = s.d; d.polygon([(x - r * .62, y - r * 1.75), (x - r * .05, y - r * 1.75), (x + r * .32, y - r * .7), (x - r * .25, y - r * .7)], fill=rib)
        d.polygon([(x + r * .62, y - r * 1.75), (x + r * .05, y - r * 1.75), (x - r * .32, y - r * .7), (x + r * .25, y - r * .7)], fill=rib)
        d.ellipse([x - r, y - r, x + r, y + r], fill=col); d.ellipse([x - r * .74, y - r * .74, x + r * .74, y + r * .74], outline=PAPER, width=max(4, int(r * .09)))
    def save(s, n): assert s.h <= 1.25 * W, s.h; s.i.save(f'{ROOT}/{n}', optimize=True)
def card1():
    m = round(N['men_percent']); c = Card(3750)
    y = c.head('Carnegie Medal for lifesaving, U.S. and Canada, 1904 to 2026', ['About nine in ten hero medals', 'went to men and boys'], ['If the 10,615 medals of the Carnegie Hero Fund were 100.', 'Each one is for risking your life to save somebody else.'])
    x0, y0, dx, dy, r = 235, y + 215, 187, 208, 64
    for k in range(100):
        i, j = k % 10, k // 10; man = k < m; c.medal(x0 + dx * i, y0 + dy * j, r, ACCT if man else GREY, ACC if man else LINE)
    X = 2065
    c.t(X, y0 + 330, str(m), 430, ACCT, 700, 'ls'); c.t(X, y0 + 460, 'men and boys', 104, INK, 600, 'ls')
    c.t(X, y0 + 760, str(N['died_of_100']), 250, INK, 700, 'ls'); c.t(X, y0 + 880, 'of 100 died doing it', 84, INK2, 500, 'ls')
    yb = y0 + dy * 9
    c.t(X, yb - 70, str(100 - m), 250, MUTE, 700, 'ls'); c.t(X, yb + 50, 'women and girls', 92, INK2, 600, 'ls')
    c.foot(y0 + dy * 9 + 165, FOOT1); c.save('CARD.png')
FOOT1 = [f"The fund gives no number by sex: counted in {N['n']} award texts drawn by lot,", 'margin 3 points. People have to be nominated, and about 1 in 9 gets a medal.', 'Source: Carnegie Hero Fund Commission, list of heroes, January 2027.']
def card2():
    c = Card(3750); v = N['saved']; p = N['child_or_woman']
    c.head('Carnegie Medal for lifesaving, U.S. and Canada, 1904 to 2026', TITLE2, ['Of 100 medals that men and boys got, by who was in danger'])
    base, tall = 2700, 1480; b = 900
    for mid, n, l, l2, col, ink in ((L + 680, p, 'a child or a woman', f"a child under 18: {v['child']}, a woman: {v['woman']}", ACCT, ACCT), (R - 680, 100 - p, 'only men', 'one man or several', GREY, INK2)):
        h = n / p * tall; c.d.rectangle([mid - b / 2, base - h, mid + b / 2, base], fill=col); c.t(mid, base - h - 40, str(n), 300, ink, 700, 'ms'); c.t(mid, base + 40, l, 112, INK, 600, 'ma'); c.t(mid, base + 180, l2, 78, INK2, 400, 'ma')
    c.d.rectangle([L, base, R, base + 4], fill=GREY)
    c.foot(3040, FOOT2); c.save('CARD_2.png')
TITLE2 = ['Six in ten men and boys', 'went in for a child or a woman']
FOOT2 = ['Some went in for a child and a woman, so the two add to more.', f"Counted in {N['men_with_ages']} award texts that say who was in danger, margin 5 points.", 'Source: Carnegie Hero Fund Commission, list of heroes, January 2027.']
if __name__ == '__main__': card1(); card2()
