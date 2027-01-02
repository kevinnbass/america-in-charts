#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, MM, NEW, REAL, SCI, PUB, F5, best
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, GREY = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#bdb7aa'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s): s.h = 3750; s.i = Image.new('RGB', (W, s.h), PAPER); s.d = ImageDraw.Draw(s.i)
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
    def even(s, x, y0, y1):
        for y in range(int(y0), int(y1), 44): s.d.rectangle([x - 4, y, x + 4, min(y + 26, y1)], fill=INK)
    def save(s, n): assert s.h <= 1.25 * W, s.h; s.i.save(f'{ROOT}/{n}', optimize=True)
def card1():
    c = Card(); y = c.head('Who gets the callback, 2009 to 2020', ['Scientists guessed men had', 'twice the odds. It was about even.'], ["A man's odds of a callback for every 1.00 of a woman's,", "in jobs usually held by men and in mixed jobs"])
    y += 60; X = lambda o: L + o * (R - L - 20) / 3.1; x1 = X(1); c.t(x1, y, 'Even: 1.00', 84, INK, 700, 'ma'); y += 145; bars = []
    for l, w, e in (('499 American adults guessed', PUB, 0), ('312 scientists guessed', SCI, 0), ('The real hiring tests', REAL, 1)):
        o = best(MM, NEW, w); c.t(L, y, l, 104, ACCT if e else INK, 700); y += 145; c.d.rectangle([L, y, X(o), y + 250], fill=ACCT if e else GREY); bars.append((y, o, e)); y += 340
    # the even line runs over the bars and stops at the labels
    for b, o, e in bars: c.even(x1, b - 12, b + 262)
    for b, o, e in bars:
        if e: c.t(x1 + 55, b + 125, f'{o:.2f}', 250, ACCT, 700, 'lm')
        else: c.t(X(o) - 45, b + 125, f'{o:.2f}', 200, INK, 700, 'rm')
    c.foot(y + 20, ['Real: pooled tests with equal applications, sent to real employers. Callbacks only,', 'not pay or promotion. 0.95 is read off Figure 7. Guesses: average on a log scale.', 'Source: Organizational Behavior and Human Decision Processes 179, 2023.']); c.save('CARD.png')
def card2():
    c = Card(); y = c.head('Hiring tests, 1976 to 2020', ["In women's jobs, men got fewer", 'callbacks before 2009 and after'], ["A man's odds of a callback for every 1.00 of a woman's"])
    y += 40; X = lambda o: 1010 + o * (R - 1010 - 20) / 1.4; x1 = X(1); c.t(x1, y, 'Even: 1.00', 84, INK, 700, 'ma'); y += 130
    for g, (j, eg) in enumerate((("women's", 'nurse, receptionist'), ('mixed', 'accountant, sales rep'), ("men's", 'engineer, plumber'))):
        e = g == 0; c.t(L, y, ('Mixed' if j == 'mixed' else j.capitalize()) + ' jobs', 110, ACCT if e else INK, 700); c.t(L, y + 140, eg, 78, MUTE); s = y
        for p, yr in enumerate(('before 2009', NEW)):
            o, lo, hi = F5[j, yr]; b = y + p * 250; c.d.rectangle([X(0), b, X(o), b + 200], fill=ACC if e else GREY); c.t(X(0) + 35, b + 100, yr.replace('before', 'Before').replace('-', ' to '), 80, INK if not e else PAPER, 600, 'lm')
            c.t(X(o) - 35 if X(o) < x1 - 30 else x1 - 35, b + 100, f'{o:.2f}', 130, PAPER if e else INK, 700, 'rm')
            c.d.rectangle([X(lo), b + 186, X(hi), b + 194], fill=INK2)
            for v in (lo, hi): c.d.rectangle([X(v) - 4, b + 170, X(v) + 4, b + 210], fill=INK2)
        c.even(x1, s - 10, s + 460); y += 560
    c.foot(y, ["All years together, women's jobs: 0.75, a quarter lower (95% range 0.68 to 0.83).", 'Thin lines: 95% ranges. The values by years are read off Figure 5A. Few tests before', '2000. Source: Organizational Behavior and Human Decision Processes 179, 2023.']); c.save('CARD_2.png')
if __name__ == '__main__': card1(); card2()
