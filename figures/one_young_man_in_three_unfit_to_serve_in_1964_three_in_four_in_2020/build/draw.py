#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, REASONS, unfit
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACCT, GREY = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#9a3e20', '#cfc9bc'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s): s.i = Image.new('RGB', (W, 3750), PAPER); s.d = ImageDraw.Draw(s.i)
    def t(s, x, y, txt, size, col=INK, wt=400, a='la', k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col, anchor=a); b = s.d.textbbox((x, y), txt, font=f, anchor=a); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= 3750, ('runs out', txt, b); return b
    def head(s, kick, title):
        s.t(L, 95, kick.upper(), 72, MUTE, 600); s.d.rectangle([L, 205, R, 208], fill=LINE); y = 255; z = 236
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in title) > R - L: z -= 2
        for l in title: s.t(L, y, l, z, INK, 650, k='n'); y += int(z * 1.05)
        return y + 60
    def foot(s, y, src, n):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 40
        for l in src: s.t(L, y, l, 70, MUTE); y += 90
        i = s.i.crop((0, 0, W, y + 40)); assert i.height <= 1.25 * W, i.height; i.save(f'{ROOT}/{n}', optimize=True); print(n, i.size)
def man(d, x, y, w, col):
    """one standing man: head, body, two legs; w wide, 2.5 w tall"""
    r = w * .25; m = x + w / 2; d.ellipse([m - r, y, m + r, y + 2 * r], fill=col); top = y + w * .58
    d.rounded_rectangle([x, top, x + w, top + w * .95], radius=w * .24, fill=col)
    for a, b in ((x + w * .17, m - w * .035), (m + w * .035, x + w * .83)): d.rounded_rectangle([a, top + w * .5, b, y + w * 2.5], radius=w * .1, fill=col)
def card1():
    c = Card(); y = c.head('Young men in the United States', ['Unfit to serve: one young man', 'in three, then three in four'])
    n = 12; step = (R - L) / n; w = 165
    assert unfit('male', 2020) == 75
    for year, big, k, rule in (('1964', '1 in 3', 4, ('Every man turning 18,', 'by the rules of the draft')), ('2020', '3 in 4', 9, ('Men from 17 to 24, by the rules', 'for volunteers, without a waiver'))):
        b = c.t(L, y, big, 300, ACCT, 700); c.t(1180, y + 28, year, 130, INK, 700)
        for j, l in enumerate(rule): c.t(1620, y + 38 + 104 * j, l, 84, INK2)
        y += 370
        for i in range(n): man(c.d, L + i * step + (step - w) / 2, y, w, ACCT if i < k else GREY)
        y += int(w * 2.5) + 130
    c.foot(y - 30, ['Two yardsticks, not one series. Both are Pentagon estimates. Each row has 12 men.', 'Women of 17 to 24, unfit in 2020: 79%. Sources: "One-Third of a Nation", January 1,', '1964; Defense Department, Qualified Military Available study for 2020.'], 'CARD.png')
def card2():
    c = Card(); y = c.head('Young men of 17 to 24, 2020', ['Drugs and alcohol kept out as', 'many young men as weight'])
    for l in ('Share of young men who could not have enlisted without', 'a waiver, by reason. Many had more than one reason.'): c.t(L, y, l, 84, INK2); y += 108
    y += 70; x0 = 1150; full = 1350 / 40
    for i, (r, m, _) in enumerate(REASONS):
        hot = i < 2; c.t(x0 - 50, y + 90, r, 88, INK, 650 if hot else 400, 'rm'); c.d.rectangle([x0, y, x0 + m * full, y + 180], fill=ACCT if hot else '#e9b9a5'); c.t(x0 + m * full + 35, y + 90, f'{m}%', 130, ACCT if hot else INK2, 700, 'lm'); y += 245
    c.d.rectangle([x0 - 4, y - 7 * 245 - 20, x0, y - 45], fill=INK2)
    c.foot(y + 20, ['Estimates from national surveys, rounded. Reasons overlap, so they do not add up.', 'Drugs include medicines and alcohol abuse, now or in the past. Dependents are', 'children or others to support. Source: Defense Department, study for 2020, slide 9.'], 'CARD_2.png')
card1(); card2()
