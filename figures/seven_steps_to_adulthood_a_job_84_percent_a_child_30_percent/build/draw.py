#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, STEPS, shares, census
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
        for l in sub: s.t(L, y, l, 90, INK2); y += 115
        return y
    def foot(s, y, src):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 40
        for l in src: s.t(L, y, l, 70, MUTE); y += 90
        s.i = s.i.crop((0, 0, W, y + 40)); s.h = y + 40
    def save(s, n): assert s.h <= 1.25 * W, s.h; s.i.save(f'{ROOT}/{n}', optimize=True)
NAMES = {'eddone': 'Finishing school', 'ftwork': 'A full-time job', 'supfam': 'Able to support a family', 'finind': 'Financially independent', 'ownhh': 'Out of the parents\' home', 'getmar': 'Getting married', 'havchld': 'Having a child'}
def card1():
    c = Card(3750); y = c.head('United States, 2002', ['In America, a job makes you', 'an adult. A child doesn\'t.'], ['Share of Americans who in 2002 called each one extremely', 'or quite important for a young person to become an adult']) + 70
    x0, x1 = 1270, 2510
    for q, _ in STEPS:
        s = shares(2002, q)[1]; p = s[0] + s[1]; me = q == 'havchld'; col, tc = (ACC, ACCT) if me else (INK2, INK)
        c.d.rectangle([x0, y, x1, y + 130], fill='#eeebe2'); c.d.rectangle([x0, y, x0 + p * (x1 - x0) / 100, y + 130], fill=col)
        c.t(L, y + 65, NAMES[q], 88, tc, 700 if me else 400, 'lm'); c.t(R, y + 65, f'{p:.0f}%', 118, tc, 700, 'rm'); y += 215
    n = [shares(2002, q)[0] for q, _ in STEPS]; a = sum(shares(2002, 'havchld')[1][3:]); b = census()['havchld']['not_important']
    y += 15; c.t(L, y, f'Asked again in 2012, {b:.0f}% said that having a child isn\'t', 90, INK, 600); c.t(L, y + 112, f'important for becoming an adult. In 2002, it was {a:.0f}%.', 90, INK, 600)
    c.foot(y + 275, [f'{min(n):,} to {max(n):,} people answered in 2002.', 'Source: General Social Survey, NORC; U.S. Census Bureau for 2012.']); c.save('CARD.png')
def card2():
    n, s = shares(2022, 'kidsocst'); parts = [(s[0] + s[1], 'agree', ACC, ACCT), (s[2], 'neither', '#cfc9ba', INK2), (s[3] + s[4], 'disagree', INK2, INK)]
    c = Card(3750); y = c.head('United States, 2022', ['Only 27% say that children', 'raise your standing'], ['Americans were asked if they agree: "Having children', 'increases people\'s social standing in society."']) + 130; x = L; assert f'{parts[0][0]:.0f}' == '27'
    for p, l, col, tc in parts:
        w = p * (R - L) / 100; c.t(x, y, f'{p:.0f}%', 290, tc, 700); c.t(x + 8, y + 330, l, 104, tc, 600); c.d.rectangle([x, y + 510, x + w - 14, y + 1010], fill=col); x += w
    c.foot(y + 1140, [f'{n:,} people answered.', 'Source: General Social Survey, NORC at the University of Chicago.']); c.save('CARD_2.png')
card1(); card2()
