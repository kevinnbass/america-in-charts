#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, YEARS, SHARE, FENT, HEROIN
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s, h): s.i = Image.new('RGB', (W, h), PAPER); s.d = ImageDraw.Draw(s.i); s.h = h
    def t(s, x, y, txt, size, col=INK, wt=400, a='la', k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col, anchor=a); b = s.d.textbbox((x, y), txt, font=f, anchor=a); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= s.h, ('runs out', txt, b); return b
    def head(s, kick, title, sub=()):
        s.t(L, 95, kick.upper(), 72, MUTE, 600); s.d.rectangle([L, 205, R, 208], fill=LINE); y = 255; z = 236
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in title) > R - L: z -= 2
        for l in title: s.t(L, y, l, z, INK, 650, k='n'); y += int(z * 1.05)
        y += 30
        for l in sub: s.t(L, y, l, 84, INK2); y += 108
    def foot(s, y, src):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 40
        for l in src: s.t(L, y, l, 70, MUTE); y += 90
        s.i = s.i.crop((0, 0, W, y + 40)); s.h = y + 40
    def save(s, n): assert s.h <= 1.25 * W, s.h; s.i.save(f'{ROOT}/{n}', optimize=True)
def label(c, x, y, num, words, size, col, a='ls'):
    """a number with its words under it, on a patch of paper so that no grid line runs through it"""
    f = c.d.textbbox((x, y), num, font=font('i', size, 700), anchor=a); g = c.d.textbbox((x, y + 118), words, font=font('i', 92, 600), anchor=a)
    c.d.rectangle([min(f[0], g[0]) - 14, f[1] - 14, max(f[2], g[2]) + 14, g[3] + 10], fill=PAPER); c.t(x, y, num, size, col, 700, a); c.t(x, y + 118, words, 92, INK2, 600, a)
def plot(c, y0, y1, top, step, say, ticks, x1=2790):
    x0 = 350; X = lambda y: x0 + (y - YEARS[0]) * (x1 - x0) / (YEARS[-1] - YEARS[0]); Y = lambda v: y0 - v * (y0 - y1) / top
    for k in range(round(top / step) + 1): v = k * step; c.d.rectangle([x0, Y(v) - 2, x1, Y(v) + 1], fill=LINE); c.t(x0 - 40, Y(v), say(v), 78, MUTE, 400, 'rm')
    for y in ticks: e = y in (YEARS[0], YEARS[-1]); c.t(X(y), y0 + 35, str(y), 84, INK if e else MUTE, 700 if e else 400, 'ma')
    return X, Y
def dot(c, x, y, r, col): c.d.ellipse([x - r, y - r, x + r, y + r], fill=col)
SRC = ['Arrests, not people: one person can count twice. They show police work, not drug use.', 'Fiscal years. Source: Bureau of Justice Statistics, December 2026, appendix table 4.']
def card():
    c = Card(3750); c.head('Drug Enforcement Administration (DEA), 2014 to 2024', ['Fentanyl went from almost nothing', 'to 24% of DEA drug arrests'], ['Share of all drug arrests by DEA agents that were for fentanyl'])
    X, Y = plot(c, 2960, 1130, 30, 10, lambda v: f'{v}%', (2014, 2019, 2024)); pts = [(X(y), Y(SHARE[y])) for y in YEARS]
    c.d.polygon([(X(2014), Y(0))] + pts + [(X(2024), Y(0))], fill='#f1dcd2'); c.d.line(pts, fill=ACC, width=24, joint='curve')
    for i, p in enumerate(pts): e = i in (0, len(pts) - 1); dot(c, *p, 36 if e else 17, ACCT if e else ACC)
    label(c, X(2014) + 8, Y(4.6), f'{SHARE[2014]:.1f}%', 'in 2014', 230, INK); label(c, X(2021) + 60, Y(20.6), f'{SHARE[2024]:.0f}%', 'in 2024', 330, ACCT, 'rs')
    c.t(X(2023), Y(SHARE[2023]) - 50, f'{SHARE[2023]:.0f}% in 2023', 84, INK2, 600, 'ms')
    c.foot(3135, SRC); c.save('CARD.png')
def card_2():
    c = Card(3750); c.head('Drug Enforcement Administration (DEA), 2014 to 2024', ['Heroin arrests fell 87% as', 'fentanyl arrests rose 180-fold'], ['Arrests by DEA agents in each year, heroin and fentanyl'])
    X, Y = plot(c, 2960, 1130, 7000, 1000, lambda v: f'{v:,}', (2014, 2019, 2024), 2030)
    for d, col, mark in ((HEROIN, INK2, INK), (FENT, ACC, ACCT)):
        pts = [(X(y), Y(d[y])) for y in YEARS]; c.d.line(pts, fill=col, width=24, joint='curve')
        for i, p in enumerate(pts): e = i in (0, len(pts) - 1); dot(c, *p, 36 if e else 17, mark if e else col)
    label(c, X(2024) + 65, Y(FENT[2024]) + 50, f'{FENT[2024]:,}', 'fentanyl in 2024', 190, ACCT); label(c, X(2024) + 65, Y(HEROIN[2024]) + 20, f'{HEROIN[2024]:,}', 'heroin in 2024', 190, INK)
    label(c, X(2014) + 8, Y(3750), f'{HEROIN[2014]:,}', 'heroin in 2014', 170, INK); label(c, X(2014) + 8, Y(2050), f'{FENT[2014]:,}', 'fentanyl in 2014', 170, ACCT)
    c.foot(3135, SRC); c.save('CARD_2.png')
card(); card_2()
