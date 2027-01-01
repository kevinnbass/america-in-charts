#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, KINDS, SEX, END, pct, margin, one_in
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
    c = Card(3750); y = c.head("America's juvenile lockups, 2018", ['Boys reported sexual misconduct', 'by staff twice as often as girls'], ['Share who reported it in the past 12 months, or since they arrived'])
    base, top = 2290, y + 330; Y = lambda p: base - p * (base - top) / 6.9
    for who, x, col, pale in (('boys', 480, ACCT, '#5e2412'), ('girls', 1680, '#cfc8ba', MUTE)):
        p = pct('2018', KINDS[2], who); lo, hi = margin('2018', KINDS[2], who); w = 840; m = x + w / 2
        c.d.rectangle([x, Y(p), x + w, base], fill=col)
        c.d.rectangle([m - 5, Y(hi), m + 5, Y(lo)], fill=pale)
        for v in (lo, hi): c.d.rectangle([m - 45, Y(v) - 5, m + 45, Y(v) + 5], fill=pale)
        c.t(x + w / 2, Y(hi) - 45, f'1 in {int(one_in(p))}', 250, ACCT if who == 'boys' else INK, 700, 'ms')
        c.t(x + w / 2, base - 60, f'{p:.1f}%', 150, '#ffffff' if who == 'boys' else INK, 700, 'ms')
        c.t(x + w / 2, base + 35, who.capitalize(), 120, INK, 700, 'ma')
    c.d.rectangle([L, base, R, base + 4], fill=GREY)
    y = base + 260; c.t(L, y, 'Who the staff were, in the most serious incidents', 92, INK, 700); y += 150
    v = [pct('2018 incidents', k, 'all') for k in SEX]; x = L; full = R - L
    for p, col in zip(v, ('#8d877b', '#bdb7aa', '#ddd8cc')):
        c.d.rectangle([x, y, x + full * p / 100 - 8, y + 170], fill=col); x += full * p / 100
    c.t(L + 45, y + 85, f'{v[0]:.0f}% only women', 100, '#ffffff', 700, 'lm')
    c.t(R, y + 200, f'{v[1]:.0f}% only men, {v[2]:.0f}% both', 84, INK2, 600, 'ra')
    c.foot(y + 350, ['A survey: 6,049 young people, some 18 or older. Thin lines: 95% margins. Staff: boys', "and girls together. Source: Justice Department's statistics bureau, 2019 and 2020."]); c.save('CARD.png')
def card2():
    c = Card(3750); y = c.head('Young people in custody, 2019 to 2022', ['Of confirmed staff cases, 6% had', 'a conviction or fine on record'], ['What followed in about 190 cases of sexual misconduct by staff']) + 90
    for k, name in ((0, 'Fired, or contract not renewed'), (2, 'Arrested or referred to police'), (3, 'Referred for prosecution or indicted'), (4, 'Convicted, pled guilty, sentenced or fined')):
        p = pct('2019-2022 confirmed', END[k], 'all'); hot = k == 4
        c.t(L, y, name, 104, INK, 700 if hot else 600); y += 145
        x = L + p * 2230 / 60.5; c.d.rectangle([L, y, x, y + 190], fill=ACCT if hot else '#cfc8ba')
        c.t(x + 45, y + 95, f'{p:.1f}%', 190 if hot else 150, ACCT if hot else INK2, 700, 'lm'); y += 285
    c.foot(y + 20, ['As on record when officials reported. One case can have several outcomes. Estimates.', "Source: Justice Department's statistics bureau, October 20, 2026, table 17."]); c.save('CARD_2.png')
card1(); card2()
