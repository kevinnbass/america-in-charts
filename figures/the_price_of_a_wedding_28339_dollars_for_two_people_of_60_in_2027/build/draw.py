#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, WEDDING, LINE, usd, r
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE_, ACC, ACCT, GREY = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#8d887c'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s, h): s.i = Image.new('RGB', (W, h), PAPER); s.d = ImageDraw.Draw(s.i); s.h = h
    def t(s, x, y, txt, size, col=INK, wt=400, a='la', k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col, anchor=a); b = s.d.textbbox((x, y), txt, font=f, anchor=a); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= s.h, ('runs out', txt, b); return b
    def head(s, kick, title, sub):
        s.t(L, 95, kick.upper(), 72, MUTE, 600); s.d.rectangle([L, 205, R, 208], fill=LINE_); y = 255; z = 236
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in title) > R - L: z -= 2
        for l in title: s.t(L, y, l, z, INK, 650, k='n'); y += int(z * 1.05)
        y += 30
        for l in sub: s.t(L, y, l, 84, INK2); y += 108
        return y
    def foot(s, y, src):
        s.d.rectangle([L, y, R, y + 3], fill=LINE_); y += 40
        for l in src: s.t(L, y, l, 70, MUTE); y += 90
        s.i = s.i.crop((0, 0, W, y + 40)); s.h = y + 40
    def save(s, n): assert s.h <= 1.25 * W, s.h; s.i.save(f'{ROOT}/{n}', optimize=True)
def card1():
    _, _, before, after = WEDDING[0]; c = Card(3750)
    c.head('United States, 2027', [f'Live together: {usd(before)}', f'in help. Get married: {usd(after)}.'], ['Federal help with health insurance, a year, for two', 'people who are both 60 and earn $50,000 each'])
    base, tall = 2700, 1560; b = 1000; x1, x2 = L + 120, R - 120 - b
    c.d.rectangle([x1, base - tall, x1 + b, base], fill=ACCT); c.t(x1 + b / 2, base - tall / 2, usd(before), 215, PAPER, 700, 'mm')
    c.t(x2 + b / 2, base - 50, usd(after), 420, ACCT, 700, 'ms'); c.d.rectangle([L, base, R, base + 6], fill=INK)
    for x, a, l in ((x1, 'Living together', f'income limit {usd(LINE["one"])} each'), (x2, 'Married', f'income limit {usd(LINE["two"])} for both')):
        c.t(x + b / 2, base + 45, a, 124, INK, 700, 'ma'); c.t(x + b / 2, base + 205, l, 80, INK2, 400, 'ma')
    c.foot(3060, ['The middle one of 1,984 counties in 27 States, second-cheapest silver plan. Younger', 'couples lose less. Own count. Sources: HealthCare.gov prices, IRS, HHS.']); c.save('CARD.png')
def card2():
    c = Card(3750); y = c.head('United States, 2027', ['A wedding costs four couples', '$6,168 to $28,339 a year'], ['And a fifth couple saves. Federal money only, each rule on its own'])
    labels = [('Health insurance help', 'both 60, $50,000 each'), ("A soldier's widow, under 55", 'her check from Veterans Affairs stops'), ('Tax refunds of two parents', '$24,000 and two kids each'), ('Two disability checks (SSI)', 'the largest checks, two people'), ('Income tax on one salary', '$100,000, the other earns nothing')]
    top = WEDDING[0][2] - WEDDING[0][3]; y += 70; full = R - L
    for (a, b), (_, _, u, m) in zip(labels, WEDDING):
        v = m - u; w = float(abs(v) / top) * full; h = 165; lost = v < 0; x = c.t(L, y, a, 96, INK, 700)[2]; c.t(x + 40, y + 12, b, 74, INK2)
        c.d.rectangle([L, y + 130, L + w, y + 130 + h], fill=(ACCT if w == full else ACC) if lost else GREY); s = ('loses ' if lost else 'saves ') + usd(abs(v))
        if w > full * .6: c.t(L + w - 45, y + 130 + h / 2, s, 130, PAPER, 700, 'rm')
        else: c.t(L + w + 35, y + 130 + h / 2, s, 130, ACCT if lost else INK2, 700, 'lm')
        y += 130 + h + 75
    c.foot(y, ['First bar: the middle one of 1,984 counties. SSI is for poor people who are old, blind', 'or disabled. Own count. Sources: IRS, HHS, HealthCare.gov, Social Security, VA.']); c.save('CARD_2.png')
card1(); card2()
