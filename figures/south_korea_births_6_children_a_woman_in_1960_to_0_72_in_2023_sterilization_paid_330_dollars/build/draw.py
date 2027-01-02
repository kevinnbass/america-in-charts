#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, BIRTHS, PAY, N, real
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, SOFT, GREY, GREENT = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#f1dcd2', '#bdb7aa', '#1f5551'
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
        for l in src: s.t(L, y, l, 68, MUTE); y += 84
        s.i = s.i.crop((0, 0, W, y + 30)); s.h = y + 30
    def save(s, n): assert s.h <= 1.25 * W, s.h; s.i.save(f'{ROOT}/{n}', optimize=True)
def card1():
    c = Card(3750); c.head('South Korea, 1960 to 2025', ["America's experts cheered", "South Korea's falling births"], ['Children for each woman'])
    x0, x1, y0, y1 = 250, 2790, 3180, 900; X = lambda y: x0 + (y - 1960) * (x1 - x0) / 65; Y = lambda p: y0 - p * (y0 - y1) / 6.4
    for p in (0, 2, 4, 6): c.d.rectangle([x0, Y(p) - 2, x1, Y(p) + 1], fill=LINE); c.t(x0 - 30, Y(p), str(p), 84, MUTE, 400, 'rm')
    pts = [(X(y), Y(p)) for y, p in BIRTHS.items()]; c.d.polygon([(x0, y0)] + pts + [(x1, y0)], fill=SOFT)
    for x in range(x0, x1, 44): c.d.rectangle([x, Y(2.1) - 4, x + 24, Y(2.1) + 4], fill=INK2)
    c.t(x1, Y(2.1) - 28, '2.1 keeps a country from shrinking', 80, INK2, 600, 'rs')
    c.d.line(pts, fill=ACC, width=26, joint='curve')
    for y, top, big, small in ((1961, 6.3, '1961', 'The state wants fewer babies'), (1967, 5.05, '1967', "New York's experts: \"Reasons for Hope\""), (1983, 3.55, '1983', 'The slogan: "Two\'s too much"')):
        x, z = X(y), Y(BIRTHS[y]); tx = x + 130; c.d.line([(x, z), (tx - 25, Y(top))], fill=INK2, width=6); c.d.ellipse([x - 32, z - 32, x + 32, z + 32], fill=INK)
        b = c.t(tx, Y(top), big, 116, INK, 700, 'lm'); c.t(b[2] + 32, Y(top) + 4, small, 88, INK2, 600, 'lm')
    x, z = X(1996), Y(BIRTHS[1996]); c.d.ellipse([x - 32, z - 32, x + 32, z + 32], fill=INK); c.t(x - 20, z + 65, '1996', 116, INK, 700, 'ma'); c.t(x - 20, z + 195, 'The program ends', 88, INK2, 600, 'ma')
    x, z = X(2025), Y(BIRTHS[2025]); c.d.ellipse([x - 38, z - 38, x + 38, z + 38], fill=ACCT); c.t(x1, y0 - 40, f'{BIRTHS[2025]:.2f}', 210, ACCT, 700, 'rs')
    for y in (1960, 1980, 2000, 2025): c.t(X(y), y0 + 28, str(y), 84, INK if y in (1960, 2025) else MUTE, 700 if y in (1960, 2025) else 400, 'ma')
    c.foot(3340, ["Korea's own state decided it and paid for most of it. Incomes rose, too.", 'Sources: World Bank, December 2026; Korea Times for 2025; Foreign Affairs, 1967;', 'Korea Institute for Health and Social Affairs; Journal of Korean Medical Science.']); c.save('CARD.png')
def card2():
    c = Card(3750); y = c.head('South Korea, 1980s', ['South Korea paid the poor', 'to stop at one child'], ['Paid to a poor man or woman for being sterilized']) + 60
    one = 2250 / N['pay_one']
    for (k, v), lab in zip(PAY, ('With three children or more', 'With two children', 'With one child')):
        e = k == 'one'; c.t(L, y, lab, 104, INK, 650); y += 145; x = L + v * one; h = 250; c.d.rectangle([L, y, x, y + h], fill=ACCT if e else GREY)
        if e: c.t(x - 50, y + h / 2, f'${v:.0f}', 210, PAPER, 700, 'rm'); c.t(L + 50, y + h / 2, f'About ${round(real(v, 1987), -2):.0f} in 2024 dollars', 88, PAPER, 600, 'lm')
        else: c.t(x + 40, y + h / 2, f'${v:.0f}', 180, INK2, 700, 'lm')
        y += h + 75
    y += 15; c.d.rectangle([L, y, R, y + 3], fill=LINE); y += 50
    c.t(L, y, 'For a first child born in 2027', 104, INK, 650); y += 130; c.t(L, y, 'South Korea pays parents about', 104, INK2, 400); c.t(R, y + 95, f"${N['first_child_2027_dollars']:,.0f}", 300, GREENT, 700, 'rs'); y += 185
    c.foot(y, ['Only people with low incomes were paid, by a report of 1988. 2027: 10 million won.', 'Sources: Ross and Isaacs, World Bank, 1988; Korea Times, December 31, 2026.']); c.save('CARD_2.png')
if __name__ == '__main__': card1(); card2()
