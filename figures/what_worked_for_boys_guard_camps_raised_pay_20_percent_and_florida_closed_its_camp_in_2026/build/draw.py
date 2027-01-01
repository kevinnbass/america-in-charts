#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, corps, academy_gain, camp_gain, m1, m0, c1, c0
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
    c = Card(3750); y = c.head('United States, 1933 to 2026', ['America knew how', 'to help its boys,', 'and kept closing doors'], ['Extra pay, next to those who got less of it or none'])
    x0, x1 = L, 1905; X = lambda p: x0 + p * (x1 - x0) / 20.2
    y += 50
    for name, small, p, tag, sub, shut in (
        ('New Deal work camps', 'for each year in camp, over a lifetime', corps, 'SHUT 1942', ['House vote:', '158 to 151'], True),
        ('High school career academies', 'young men, over eight years', academy_gain, 'STILL OPEN', ['over 350 in', 'California'], False),
        ('National Guard camps for dropouts', 'about three years later, ten states', camp_gain, 'FLORIDA SHUT', ['its camp in 2026,', 'one of the ten'], True)):
        b = c.t(L, y, name, 96, INK, 700); c.t(L, y + 118, small, 76, INK2)
        top, h = y + 235, 250; end = X(p)
        c.d.rectangle([x0, top, end, top + h], fill=ACC if shut else GREY)
        if p > 10: c.t(end - 45, top + h / 2, f'+{p:.0f}%', 200, '#ffffff' if shut else INK, 700, 'rm')
        else: c.t(end + 45, top + h / 2, f'+{p:.0f}%', 200, INK, 700, 'lm')
        c.t(2040, top - 12, tag, 112, ACCT if shut else INK2, 700)
        for j, l in enumerate(sub): c.t(2040, top + 128 + 92 * j, l, 80, INK2)
        y += 610
    c.foot(y + 5, ['Academies and Guard camps: places drawn by lottery. Work camps: longer against', 'shorter stays. Guard camps: about 1 in 5 is a girl; average of ten states.', 'Sources: Aizer and others 2024; MDRC 2008, 2011; Florida National Guard.']); c.save('CARD.png')
def card2():
    c = Card(3750); c.head('High school career academies', ['More husbands', 'and more dads at home'], ['Young men eight years after high school. A lottery had', 'decided who got a place in the program'])
    base, tall, b = 2760, 1480, 430; g = (R - L) / 2
    for i, (won, lost, l) in enumerate(((m1, m0, 'Married, living together'), (c1, c0, 'Raising their own child'))):
        mid = L + g * (i + .5)
        for p, x, col, ink, lab in ((lost, mid - b - 14, PALE, INK2, 'Lost'), (won, mid + 14, ACCT, ACCT, 'Won a place')):
            h = p / 40 * tall; c.d.rectangle([x, base - h, x + b, base], fill=col); c.t(x + b / 2, base - h - 30, f'{p:.0f}%', 210, ink, 700, 'ms'); c.t(x + b / 2, base + 30, lab, 84, INK if lab != 'Lost' else MUTE, 600, 'ma')
        c.t(mid, base + 170, l, 92, INK, 700, 'ma')
    c.d.rectangle([L, base, R, base + 4], fill=GREY)
    c.foot(3090, ['586 young men from nine high schools. Young women: no sure difference in either.', 'Source: MDRC, Career Academies, June 2008, page 38.']); c.save('CARD_2.png')
card1(); card2()
