#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, PCT, SIT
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
    c = Card(3750); y = c.head("American children's TV, 2024 and 2025", ["Kids' TV laughed at Dad three", 'times as often as Mom'], ['Of every 100 dads and 100 moms on screen,', 'how many were the butt of the joke']); y += 70
    top, tall, full = y + 190, 1330, 20
    for x, who, g, col, tc in ((470, 'Dads', 'fathers', ACC, ACCT), (1730, 'Moms', 'mothers', GREY, INK2)):
        v = PCT[g, 'butt_of_the_joke']; b = top + tall; t = b - tall * v / full
        c.d.rectangle([x, t, x + 800, b], fill=col); c.t(x + 400, t - 25, f'{v:.0f}', 330, tc, 700, 'mb'); c.t(x + 400, b + 35, who, 140, INK, 700, 'ma')
    b = top + tall; c.d.rectangle([L, b, R, b + 5], fill=INK2); y = b + 250
    c.foot(y, ['149 episodes of 63 shows. Each parent counted once an episode: 162 dads, 157 moms.', "Most dads weren't the joke, and dads were about as warm as moms.", 'Source: Geena Davis Institute, "Present but Punchlines", November 2026.']); c.save('CARD.png')
def card2():
    c = Card(3750); y = c.head('American family sitcoms, 1980 to 2017', ['Sitcom dads became bigger fools', 'at raising their kids'], ['How often a dad looked foolish while parenting. Counted only', 'in scenes with put-down jokes, in 34 top-rated sitcoms']); y += 60
    top, tall, full = y + 170, 1250, 50
    for x, r, col, tc in zip((170, 1100, 2030), SIT, (GREY, PALE, ACC), (INK2, INK2, ACCT)):
        v = int(r['percent_foolish']); b = top + tall; t = b - tall * v / full
        c.d.rectangle([x, t, x + 800, b], fill=col); c.t(x + 400, t - 25, r['as_printed'].replace('just over ', 'over '), 190, tc, 700, 'mb'); c.t(x + 400, b + 35, r['years'], 120, INK, 700, 'ma')
    b = top + tall; c.d.rectangle([L, b, R, b + 5], fill=INK2); y = b + 230
    c.foot(y, ['The last bar is printed as "just over 50%". Parenting means advice, rules, praise', "or correction. Dads weren't the target of a larger share of all the jokes than before.", 'Source: lead author Erica Scharrer, June 2020; Psychology of Popular Media, 2021.']); c.save('CARD_2.png')
card1(); card2()
