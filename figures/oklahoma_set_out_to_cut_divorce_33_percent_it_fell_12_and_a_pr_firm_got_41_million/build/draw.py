#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, goal, rate_fall, together, real, rank
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, PALE, GREY = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#e9b9a5', '#bdb7aa'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s, h): s.i = Image.new('RGB', (W, h), PAPER); s.d = ImageDraw.Draw(s.i); s.h = h
    def t(s, x, y, txt, size, col=INK, wt=400, a='la', k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col, anchor=a); b = s.d.textbbox((x, y), txt, font=f, anchor=a); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= s.h, ('runs out', txt, b); return b
    def head(s, kick, title, z):
        s.t(L, 95, kick.upper(), 72, MUTE, 600); s.d.rectangle([L, 205, R, 208], fill=LINE); y = 255
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in title) > R - L: z -= 2
        for l in title: s.t(L, y, l, z, INK, 650, k='n'); y += int(z * 1.05)
        return y + 40
    def bar(s, y, h, x1, col, txt, ink): s.d.rectangle([L, y, x1, y + h], fill=col); s.t(x1 - 45, y + h / 2, txt, 210, ink, 700, 'rm')
    def foot(s, y, src):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 40
        for l in src: s.t(L, y, l, 70, MUTE); y += 90
        s.i = s.i.crop((0, 0, W, y + 40)); s.h = y + 40
    def save(s, n): assert s.h <= 1.25 * W, s.h; s.i.save(f'{ROOT}/{n}', optimize=True); print(n, s.i.size)
def card1():
    c = Card(3750); y = c.head('Oklahoma and Washington, 1999 to 2026', ["Government couldn't save", 'marriage, but it kept paying'], 236)
    X = lambda p, top: L + (R - L) * p / top
    c.t(L, y, "Drop in Oklahoma's divorce rate, 1999 to 2010", 96, INK, 700); y += 150
    for lab, p, col, ink in (("The governor's goal", goal, PALE, INK), ('What came', rate_fall, ACCT, '#ffffff')):
        c.t(L, y, lab, 84, INK2); c.bar(y + 115, 270, X(p, goal), col, f'{p:.0f}%', ink); y += 440
    y += 40; c.d.rectangle([L, y, R, y + 3], fill=LINE); y += 60
    c.t(L, y, "Couples still together in Washington's test", 96, INK, 700); y += 150
    for lab, p, col, ink in (('Offered marriage classes', together[0], ACCT, '#ffffff'), ('Not offered them', together[1], PALE, INK)):
        c.t(L, y, lab, 84, INK2); c.bar(y + 115, 270, X(p, 100), col, f'{p:.1f}%', ink); y += 440
    c.foot(y + 10, ["The PR firm that ran Oklahoma's program won new federal grants in 2015, 2020, 2025.", 'America\'s divorce rate fell too: 10% from 2000 to 2010. Test: eight places, 30 months.', 'Sources: Oklahoma health department; HHS; MDRC, January 2014.']); c.save('CARD.png')
def card2():
    c = Card(3750); y = c.head('United States, 2008 to 2026', ['A PR firm won the most', 'federal marriage money'], 250)
    for l in ('Awards from the federal marriage and fatherhood', 'program, in millions of dollars of 2025'): c.t(L, y, l, 88, INK2); y += 112
    y += 60; N = {'PUBLIC STRATEGIES, INC.': 'Public Strategies, PR firm, Oklahoma City', 'AUBURN UNIVERSITY': 'Auburn University, Alabama', 'RIDGE PROJECT INC': 'Ridge Project, Ohio', 'ANTHEM STRONG FAMILIES': 'Anthem Strong Families, Texas', 'THE CENTER FOR RELATIONSHIP EDUCATION': 'Center for Relationship Education, Colorado'}
    for i, n in enumerate(rank[:5]):
        v = real[n] / 1e6; c.t(L, y, N[n], 88, INK, 700 if i == 0 else 400); x = L + (R - L) * v / (real[rank[0]] / 1e6)
        c.d.rectangle([L, y + 120, x, y + 330], fill=ACCT if i == 0 else PALE); c.t(x - 45, y + 225, f'${v:.1f}M', 150, '#ffffff' if i == 0 else INK, 700, 'rm'); y += 400
    c.foot(y + 10, ['The five largest of 420 receivers. Awards, not payments, 10/2007 to 3/2026.', 'Public Strategies as awarded, without inflation: $41.4 million.', 'Sources: USAspending, program 93.086; price index of the Minneapolis Fed.']); c.save('CARD_2.png')
card1(); card2()
