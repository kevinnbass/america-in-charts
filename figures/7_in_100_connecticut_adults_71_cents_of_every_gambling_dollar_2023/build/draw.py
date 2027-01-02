#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png out of the count (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, count
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, MARK, PALE = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#ffe27a', '#e9e4d8'
W, L, R = 3000, 135, 2865
T = count(); BOTH = T['1_who_brings_the_money.tsv'][3]; STATE = {r[0]: r for r in T['4_online_casinos_by_year.tsv'][1:]}
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s, h=4600): s.i = Image.new('RGB', (W, h), PAPER); s.d = ImageDraw.Draw(s.i)
    def t(s, x, y, txt, size, col=INK, wt=400, a='la', k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col, anchor=a); b = s.d.textbbox((x, y), txt, font=f, anchor=a); assert b[0] >= 40 and b[2] <= W - 40, ('runs out', txt, b); return b
    def title(s, y, lines, z):
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in lines) > R - L: z -= 2
        for l in lines: s.t(L, y, l, z, INK, 650, k='n'); y += int(z * 1.03)
        return y
    def rule(s, y): s.d.rectangle([L, y, R, y + 3], fill=LINE)
    def foot(s, y, lines, name):
        s.rule(y); y += 32
        for l in lines: s.t(L, y, l, 62, MUTE); y += 80
        i = s.i.crop((0, 0, W, y + 30)); print(name, i.size); assert i.height <= 1.25 * W, i.height; i.save(f'{ROOT}/{name}', optimize=True)
def card1():
    c = Card(); y = c.title(75, ['7 in 100 Connecticut adults pay', '71 cents of every gambling dollar'], 250) + 40
    c.t(L, y, 'They have a gambling problem or are at risk of one', 84, INK2); y += 170
    for v, head in ((BOTH[1], 'of the adults'), (BOTH[2], 'of the gambling money')):
        b = c.t(L, y + 200, v + '%', 250, ACCT, 750, 'ls'); c.t(b[2] + 45, y + 200, head, 110, INK, 650, 'ls'); y += 255
        c.d.rectangle([L, y, R, y + 230], fill=PALE); c.d.rectangle([L, y, L + (R - L) * float(v) / 100, y + 230], fill=ACC); y += 320
    y += 5; c.rule(y); y += 50
    c.t(L, y, 'The researchers the state had hired, on that share:', 84, INK2); y += 120
    q = '"much too high"'; f = font('n', 190, 700); n = c.d.textlength(q, font=f)
    c.d.rectangle([L - 10, y - 8, L + n + 14, y + 205], fill=MARK); c.d.text((L, y), q, font=f, fill=INK); y += 275
    c.foot(y, ['Money: what adults living in Connecticut said they spend, in a survey for the state, 2023.', 'People with a problem are 1.8% of the adults, those at risk 4.9%. Visitors are not counted.', 'Source: Gemini Research for the Connecticut Department of Mental Health and Addiction', 'Services, January 31, 2024, pages 20 and 118.'], 'CARD.png')
def card2():
    c = Card(); y = c.title(75, ["Connecticut's take from online", 'casinos grew 62 percent in two years'], 250) + 40
    rows = [STATE[k] for k in ('2024', '2025', '2026')]; top = float(rows[-1][4]); assert round(top / float(rows[0][4]) * 100) == 162 and all(r[1] == '12' for r in rows)
    c.t(L, y, 'Paid to the state by online casinos, each year from July to June', 84, INK2); y += 180
    x = 800; step = (R - x - 720) / top
    for r in rows:
        v = float(r[4]); c.t(L, y + 150, 'to June', 76, MUTE, 400, 'lm'); c.t(L + 290, y + 150, r[0], 116, INK, 700, 'lm')
        c.d.rectangle([x, y, x + v * step, y + 300], fill=ACC); c.t(x + v * step + 35, y + 150, f'${v / 1e6:.1f} million', 104, ACCT, 750, 'lm'); y += 380
    y += 10
    c.foot(y, ['This comes from all players, not only from those with a problem. Dollars of each year.', "The state's cut was 18 percent of what the casinos kept after winnings and allowed promotions.", 'Under a law of 2021 it went up to 20 percent in October 2026.', 'Source: Connecticut Department of Consumer Protection, monthly file, added up.'], 'CARD_2.png')
if __name__ == '__main__': card1(); card2()
