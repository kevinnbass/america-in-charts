#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, usa, hs
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, SOFT, PALE, GREY = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#f1dcd2', '#e9b9a5', '#bdb7aa'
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
    n, k = usa(2022, 'girls'), usa(2022, 'girls', ('9701',)); c = Card(3750)
    c.head('United States, 15-year-olds, 2022', ['Asked their job at 30, three of', f'{n:,} girls said raising children'], ['Each dot is one American girl of 15 who answered the question'])
    b = c.t(L, 1085, str(k), 300, ACCT, 700, 'ls'); c.t(b[2] + 50, 970, 'said raising children', 104, ACCT, 700, 'ls'); c.t(b[2] + 50, 1085, 'and keeping house', 104, ACCT, 700, 'ls')
    cols, r = 50, 21; p = (R - L - 2 * r) / (cols - 1); y0 = 1190
    for i in range(n): x, y = L + r + (i % cols) * p, y0 + (i // cols) * p; h = i < k; q = 24 if h else r; c.d.ellipse([x - q, y - q, x + q, y + q], fill=ACCT if h else '#cfc9bb')
    c.foot(int(y0 + ((n - 1) // cols) * p + 75), ['The question asks for a job. A girl who wants children and a job names the job.', "Source: OECD, PISA 2022 student file, our count. Answers of \"don't know\" are in."]); c.save('CARD.png')
def card2():
    c = Card(3750); c.head('American girls in the last year of high school', ['Housewife at 30: 13% of girls', 'in 1976, 1.7% in 2000-2009'], ['Share of girls who picked "Full-time homemaker or housewife"', 'as the work they expected to be doing at 30'])
    base, tall = 2850, 1550; b = 280; xs = [225, 535, 845, 1155, 1465, 1980, 2430]
    for x, g in zip(xs, ('1976', '1977', '1978', '1979', '1980', '1989-1999', '2000-2009')):
        v = hs(g); h = v / 14 * tall; e = g in ('1976', '2000-2009'); c.d.rectangle([x, base - h, x + b, base], fill=ACCT if e else PALE)
        c.t(x + b / 2, base - h - 28, f'{v:g}%', 150 if e else 104, ACCT if e else INK2, 700, 'ms'); c.t(x + b / 2, base + 30, g, 84, INK if e else MUTE, 700 if e else 400, 'ma')
    c.t(985, base + 150, 'each year', 84, MUTE, 400, 'ma'); c.t(2345, base + 150, 'average of the years', 84, MUTE, 400, 'ma')
    c.d.rectangle([L, base, R, base + 4], fill=GREY)
    c.foot(3130, ['Yearly survey of high school seniors, Monitoring the Future, same question each year.', 'Sources: Herzog and Bachman 1981; Fortin, Oreopoulos and Phipps 2013.']); c.save('CARD_2.png')
card1(); card2()
