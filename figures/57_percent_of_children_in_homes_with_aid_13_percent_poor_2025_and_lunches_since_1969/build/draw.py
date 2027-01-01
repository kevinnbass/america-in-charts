#!/usr/bin/env python3
"""Draws CARD_2.png and CARD.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, LUNCH, KIDS, POOR, lunch, aid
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
def grid(c, x0, x1, Y, top):
    for p in range(0, top + 1, 20): c.d.rectangle([x0, Y(p) - 2, x1, Y(p) + 1], fill=LINE); c.t(x0 - 50, Y(p), f'{p}%', 78, MUTE, 400, 'rm')
def whole(y): return f"{100 * int(KIDS[y]['in_home_with_aid_thousands']) / int(KIDS[y]['children_thousands']):.0f}%"  # from the numbers, not from the printed 56.5
def dot(c, x, y, r, col): c.d.ellipse([x - r, y - r, x + r, y + r], fill=col)
def card1():
    a, z = min(LUNCH), max(LUNCH); c = Card(3750)
    c.head('United States, school lunch program', ["Lunch became the government's job:", '73% free or cheap, 15% in 1969'], ['Share of the lunches served in the national school lunch', 'program that are free or reduced-price, every fiscal year'])
    x0, x1, y0, y1 = 300, 2750, 2960, 1060; X = lambda y: x0 + (y - a) * (x1 - x0) / (z - a); Y = lambda p: y0 - p * (y0 - y1) / 100
    grid(c, x0, x1, Y, 100); pts = [(X(y), Y(lunch(y))) for y in LUNCH]; c.d.polygon([(x0, y0)] + pts + [(x1, y0)], fill=SOFT); c.d.line(pts, fill=ACC, width=24, joint='curve')
    for x, y in pts: dot(c, x, y, 12, ACC)
    for y in (a, z): dot(c, X(y), Y(lunch(y)), 36, ACCT)
    r = 2014; c.d.rectangle([X(r) - 4, Y(lunch(r)), X(r) + 4, Y(28)], fill=INK); dot(c, X(r), Y(lunch(r)), 34, INK)
    for i, (l, w) in enumerate((('July 1, 2014', 700), ('Whole schools can', 400), ('eat free in every state.', 400), ('Share that year: 72%', 600))): c.t(X(r) - 30, Y(44) + 98 * i, l, 82, INK, w, 'ra')
    c.t(X(2021) - 50, Y(98), 'Pandemic waivers', 78, MUTE, 600, 'rm')
    for y in (a, 1980, 1990, 2000, 2010, z): b = y in (a, z); c.t(X(y), y0 + 35, str(y), 84, INK if b else MUTE, 700 if b else 400, 'ma')
    c.t(X(a) + 70, Y(6), '15%', 230, INK, 700, 'ls'); c.t(X(z) - 20, Y(54), '73%', 205, ACCT, 700, 'rs')
    c.foot(3135, ['Lunches, not children. Fiscal years; 2026 is preliminary. Before 1971 reduced-price', 'lunches are counted as free. Source: U.S. Department of Agriculture, Dec. 11, 2026.']); c.save('CARD_2.png')
def card2():
    a, z = min(KIDS), max(KIDS); c = Card(3750)
    c.head('United States, children under 18', ['57% of children live in homes', 'on aid. 13% are poor'], ['Children in a home where somebody got school lunch aid, food', 'stamps, Medicaid, cash or housing aid, and children in poverty'])
    x0, x1, y0, y1 = 300, 2700, 2960, 1180; X = lambda y: x0 + (y - a) * (x1 - x0) / (z - a); Y = lambda p: y0 - p * (y0 - y1) / 80
    grid(c, x0, x1, Y, 80)
    for f, col, big in ((aid, ACC, ACCT), (POOR.get, GREY, INK2)):
        pts = [(X(y), Y(f(y))) for y in KIDS]; c.d.line(pts, fill=col, width=24, joint='curve')
        for x, y in pts: dot(c, x, y, 14, col)
        for y in (a, z): dot(c, X(y), Y(f(y)), 34, big)
    c.t(X(a), Y(aid(a)) - 60, whole(a), 170, ACCT, 700, 'ls'); c.t(X(z) + 30, Y(aid(z)) + 90, whole(z), 230, ACCT, 700, 'rt'); c.t(X(2006), Y(aid(2006)) + 90, 'In a home with aid', 96, ACCT, 600, 'mt')
    c.t(X(a), Y(POOR[a]) + 130, f'{POOR[a]:.0f}%', 170, INK2, 700, 'lt'); c.t(X(z) + 30, Y(POOR[z]) + 50, f'{POOR[z]:.0f}%', 200, INK2, 700, 'rt'); c.t(X(2012), Y(POOR[2012]) + 70, 'In poverty', 96, INK2, 600, 'mt')
    c.t(X(2021) - 50, Y(aid(2021)) - 10, 'Pandemic', 78, MUTE, 600, 'rm')
    for y in (a, 2005, 2015, z): b = y in (a, z); c.t(X(y), y0 + 35, str(y), 84, INK if b else MUTE, 700 if b else 400, 'ma')
    c.foot(3135, ['One person in the home is enough: one child with a free or reduced-price school lunch', 'counts. Without school lunch: 26% in 1998, 39% in 2025. Poverty counts cash income.', 'Source: Census Bureau.']); c.save('CARD.png')
card1(); card2()
