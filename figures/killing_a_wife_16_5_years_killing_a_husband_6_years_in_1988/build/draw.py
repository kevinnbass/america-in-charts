#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, n
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, SOFT, GREY, MARK = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#f1dcd2', '#bdb7aa', '#ffe27a'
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
    def bar(s, y, who, v, top, col, ink, h=330, unit=' years'):
        s.t(L, y, who, 92, INK, 600); y += 125; w = v / top * 1830
        s.d.rectangle([L, y, L + w, y + h], fill=col); b = s.t(L + w + 50, y + h / 2, f'{v:g}', 290, ink, 700, 'lm'); s.t(b[2] + 30, b[3], unit.strip(), 110, ink, 600, 'ls'); return y + h
    def foot(s, y, src):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 40
        for l in src: s.t(L, y, l, 70, MUTE); y += 90
        s.i = s.i.crop((0, 0, W, y + 40)); s.h = y + 40
    def save(s, name): assert s.h <= 1.25 * W, s.h; s.i.save(f'{ROOT}/{name}', optimize=True)
def card1():
    c = Card(3900); y = c.head('United States, 75 largest counties, 1988', ['Killing a husband cost 6 years.', 'Killing a wife cost 16.5.'], ['Average prison sentence for killing a wife or a husband,', 'cases closed in 1988'])
    y = c.bar(y + 70, 'Husbands who killed their wives', n('years', 'husbands'), 16.5, ACCT, ACCT); y = c.bar(y + 80, 'Wives who killed their husbands', n('years', 'wives'), 16.5, GREY, INK)
    y += 130; top = y; c.t(L + 75, y, "The Justice Department's heading over the gap:", 84, INK2); y += 125
    f = font('n', 130, 700); w = c.d.textlength('"No explanation', font=f); c.d.rectangle([L + 65, y + 2, L + 85 + w, y + 152], fill=MARK); c.t(L + 75, y, '"No explanation', 130, INK, 700, k='n')
    g = c.t(L + 75 + w + 35, y + 8, 'for why State prison sentences', 118, INK, 450, k='n')
    for l in ('were, on average, 10 years shorter for wife', 'defendants than husband defendants"'): y += 150; c.t(L + 75, y + 8, l, 118, INK, 450, k='n')
    c.d.rectangle([L, top, L + 16, y + 160], fill=ACC)
    c.foot(y + 235, ['Life and death sentences are left out. Criminal records are not compared.', 'Estimates from a sample. Source: Bureau of Justice Statistics, Spouse Murder', 'Defendants in Large Urban Counties, 1995, pp. iii and iv.']); c.save('CARD.png')
def card2():
    c = Card(3900); y = c.head('United States, 75 largest counties, 1988', ['Convicted about as often.', 'He got 17 years, she got 7.'], ['Only husbands and wives who killed a spouse who had not', 'attacked them or threatened them with a weapon'])
    base, tall = y + 1440, 1000; half = (R - L) / 2; b = 430
    for i, (key, top, name, u) in enumerate((('free_convicted', 100, 'Convicted', '%'), ('free_years', 17, 'Average prison sentence', ''))):
        mid = L + half * (i + .5); c.t(mid, y + 60, name, 92, INK, 600, 'ma')
        for who, lab, x, col, ink in (('husbands', 'Husbands', mid - b - 30, ACCT, ACCT), ('wives', 'Wives', mid + 30, GREY, INK)):
            v = n(key, who); h = v / top * tall; c.d.rectangle([x, base - h, x + b, base], fill=col); c.t(x + b / 2, base - h - 28, f'{v:g}{u}', 150, ink, 700, 'ms'); c.t(x + b / 2, base + 28, lab, 84, INK, 600, 'ma')
            if not u: c.t(x + b / 2, base - 40, 'years', 84, '#ffffff' if who == 'husbands' else INK, 600, 'ms')
    c.d.rectangle([L, base, R, base + 4], fill=GREY)
    c.foot(base + 190, ['Life and death sentences are left out of the years. Estimates from a sample. Criminal', 'records are not compared. Source: Bureau of Justice Statistics, Spouse Murder', 'Defendants in Large Urban Counties, 1995, pp. iv, 22 and 23.']); c.save('CARD_2.png')
card1(); card2()
