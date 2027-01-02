#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, CARD, JOBS, ALL, PAY
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, SOFT, GREY = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#f1dcd2', '#bdb7aa'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s, h): s.i = Image.new('RGB', (W, h), PAPER); s.d = ImageDraw.Draw(s.i); s.h = h
    def t(s, x, y, txt, size, col=INK, wt=400, a='la', k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col, anchor=a); b = s.d.textbbox((x, y), txt, font=f, anchor=a); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= s.h, ('runs out', txt, b); return b
    def head(s, kick, title, sub):
        s.t(L, 95, kick.upper(), 72, MUTE, 600); s.d.rectangle([L, 205, R, 208], fill=LINE); y = 245; z = 236
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in title) > R - L: z -= 2
        for l in title: s.t(L, y, l, z, INK, 650, k='n'); y += int(z * 1.05)
        y += 25
        for l in sub: s.t(L, y, l, 84, INK2); y += 108
        return y
    def foot(s, y, src):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 36
        for l in src: s.t(L, y, l, 70, MUTE); y += 88
        s.i = s.i.crop((0, 0, W, y + 36)); s.h = y + 36
    def save(s, n): assert s.h <= 1.25 * W, s.h; s.i.save(f'{ROOT}/{n}', optimize=True)
def card1():
    c = Card(3900); y = c.head('United States, 2025', ['Fifteen jobs that keep America', 'running, all at least 95% men'], ['Men out of every 100 workers']) + 30
    x0, x1, step, b = 1400, 2600, 153, 112
    for n, v, col, ink in [(n, JOBS[k]['share'], ACC, INK) for k, n in CARD] + [('All American workers', ALL['share'], GREY, INK2)]:
        if col == GREY: y += 22
        m = y + b / 2; c.t(x0 - 40, m, n, 92, ink, 600, 'rm'); c.d.rectangle([x0, y, x1, y + b], fill=SOFT if col == ACC else LINE); c.d.rectangle([x0, y, x0 + (x1 - x0) * v / 100, y + b], fill=col); c.t(R, m, f'{v:.0f}', 116, ACCT if col == ACC else INK2, 700, 'rm'); y += step
    c.foot(y + 25, ['15 of the 56 jobs where at least 95 of 100 workers are men. Estimates from a survey.', 'Source: Census Bureau, American Community Survey 2025.']); c.save('CARD.png')
def card2():
    c = Card(3750); y = c.head('United States, pay in 2025', ['The typical power line worker', 'made more than the typical', 'college graduate'], ['Median earnings of people who worked full time, all year']) + 110
    x1, b = R, 330; top = PAY[0][1]
    for (n, v), sub, col, ink in zip(PAY, ('Power line workers', "College graduates, bachelor's degree or higher", "Bachelor's degree and no higher"), (ACCT, GREY, GREY), (PAPER, INK, INK)):
        c.t(L, y, sub, 104, INK, 700); y += 150; w = (x1 - L) * v / top; c.d.rectangle([L, y, L + w, y + b], fill=col); c.t(L + w - 60, y + b / 2, f'${v:,}', 210, ink, 700, 'rm'); y += b + 110
    c.foot(y + 10, ['By the year, not by the hour: overtime is in it, and line workers put in long hours.', "Graduates are 25 or older. Men with a bachelor's or higher: $105,800.", 'Sources: Census Bureau, American Community Survey 2025 (line workers)', 'and Current Population Survey 2026 (graduates).']); c.save('CARD_2.png')
card1(); card2()
