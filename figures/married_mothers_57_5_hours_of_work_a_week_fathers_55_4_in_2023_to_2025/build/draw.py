#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, D, WORK, hours
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, GREY, GREEN = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#bdb7aa', '#3f7d78'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s, h): s.i = Image.new('RGB', (W, h), PAPER); s.d = ImageDraw.Draw(s.i); s.h = h
    def t(s, x, y, txt, size, col=INK, wt=400, a='la', k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col, anchor=a); b = s.d.textbbox((x, y), txt, font=f, anchor=a); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= s.h, ('runs out', txt, b); return b
    def head(s, kick, title, sub):
        s.t(L, 80, kick.upper(), 72, MUTE, 600); s.d.rectangle([L, 185, R, 188], fill=LINE); y = 215; z = 236
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in title) > R - L: z -= 2
        for l in title: s.t(L, y, l, z, INK, 650, k='n'); y += int(z * 1.04)
        y += 22
        for l in sub: s.t(L, y, l, 84, INK2); y += 104
        return y
    def foot(s, y, src):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 32
        for l in src: s.t(L, y, l, 66, MUTE); y += 82
        s.i = s.i.crop((0, 0, W, y + 30)); s.h = y + 30
    def save(s, n): assert s.h <= 1.25 * W, s.h; s.i.save(f'{ROOT}/{n}', optimize=True)
H = {s: [hours(D, s, k)[0] for k in WORK] for s in 'MW'}; ALL = {s: hours(D, s, *WORK)[0] for s in 'MW'}
def card1():
    c = Card(4000); y = c.head('Married parents, hours of work a week', ['Count all the work, and the', 'chore gap nearly closes'], ['Averages from 2023 to 2025, children under 18 at home']) + 90
    one, bar = (R - L) / 60, 430
    for s, who in (('W', 'Mothers'), ('M', 'Fathers')):
        c.t(L, y + 150, who, 150, INK, 650, 'ls'); c.t(R, y + 150, f'{ALL[s]:.1f} hours', 210, ACCT if s == 'W' else INK, 700, 'rs'); y += 200; x = L
        for v, col, ink, lab in zip(H[s], (GREY, ACC, GREEN), (INK, 'white', 'white'), ('Paid job', 'Housework', 'Children')):
            c.d.rectangle([x, y, x + v * one - 8, y + bar], fill=col); m = x + v * one / 2 - 4
            c.t(m, y + 175, f'{v:.1f}', 170, ink, 700, 'mm'); b = c.t(m, y + 325, lab, 84, ink, 600, 'mm'); assert b[2] - b[0] < v * one - 20, lab; x += v * one
        y += bar + 110
    c.foot(y, ['Housework counts cooking, cleaning, laundry, bills, lawn, repairs and the car. Everybody', 'is averaged over seven days, with or without a job. The gap between the two totals is', 'about two hours, give or take two. Source: Bureau of Labor Statistics, American Time Use', 'Survey, 4,003 diaries of parents under 65, our count.']); c.save('CARD.png')
def card2():
    c = Card(4000); y = c.head('Married parents, hours a week on their children', ['Dads spend three times as long', 'on child care as in 1965'], ['Feeding, bathing, teaching, playing, driving them around']) + 70
    top, base, one = y + 190, y + 190 + 1500, 1500 / 15
    for x0, who, a, b, col, ink in ((L + 60, 'Fathers', 2.6, H['M'][2], ACC, ACCT), (L + 1470, 'Mothers', 10.6, H['W'][2], GREY, INK2)):
        for j, (v, yr) in enumerate(((a, '1965'), (b, '2023 to 2025'))):
            x = x0 + j * 610; c.d.rectangle([x, base - v * one, x + 540, base], fill=col); c.t(x + 270, base - v * one - 30, f'{v:.1f}', 190, ink, 700, 'ms'); c.t(x + 270, base + 90, yr, 84, INK2, 500, 'ms')
        c.t(x0 + 575, base + 245, who, 140, INK, 650, 'ms')
    c.d.rectangle([L, base, R, base + 4], fill=INK2)
    c.foot(base + 320, ['Child care as the main thing a parent was doing. Diaries of 1965 and of 2023 to 2025; the', 'surveys differ in size and in some details. Sources: Pew Research Center, Modern Parenthood,', '2013 (1965); Bureau of Labor Statistics, American Time Use Survey, our count (2023 to 2025).']); c.save('CARD_2.png')
if __name__ == '__main__': card1(); card2()
