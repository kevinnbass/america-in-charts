#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, SIX, F, GIFTS, GROUPS, got, share, total
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, GREY, YELL = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#8f8a7e', '#ffe37a'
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
def short(d): return f'${d / 1e6:.1f}M' if d >= 1e6 else f'${d:,}'
def card1():
    c = Card(3750); y = c.head("The People's Forum, New York, 2017 to 2022", ["Cuba's loudest American friends", "lived on a Goldman Sachs client's money"], ["Gifts that The People's Forum reported for each year. In 2023 its", "co-director hosted an evening in New York with Cuba's president."])
    base, top, big = 2960, y + 190, max(GIFTS[q] for q in SIX); g = (R - L) / 6; b = 330
    for i, q in enumerate(SIX):
        x = L + g * i + (g - b) / 2; H = lambda d: d / big * (base - top); a, s = GIFTS[q], got(F, q)
        c.d.rectangle([x, base - H(a), x + b, base], fill=GREY); c.d.rectangle([x, base - H(s), x + b, base], fill=ACC)
        c.t(x + b / 2, base - H(a) - 30, short(a), 104 if a >= 1e6 else 88, ACCT if s else INK2, 700, 'ms'); c.t(x + b / 2, base + 30, str(q), 84, INK if not s else MUTE, 700 if not s else 400, 'ma')
    c.d.rectangle([L, base, R, base + 4], fill=INK)
    c.t(L, top + 190, f'{share():.0f}%', 330, ACCT, 700, 'ls')
    for j, l in enumerate(('of all its gifts came', 'through one fund, the', 'Goldman Sachs', 'Philanthropy Fund')): c.t(L + 10, top + 320 + 104 * j, l, 86, INK2, 600 if j > 1 else 400, 'ls')
    x = L + g * 3 + 130; c.d.rectangle([x, top + 60, x + 70, top + 130], fill=ACC); c.t(x + 100, top + 95, 'from that fund', 84, INK2, 400, 'lm'); c.d.rectangle([x, top + 190, x + 70, top + 260], fill=GREY); c.t(x + 100, top + 225, 'from everybody else', 84, INK2, 400, 'lm')
    c.t(L + g * 4, base - 560, '2020 and 2021:', 92, INK, 700, 'ms'); c.t(L + g * 4, base - 450, 'no check listed by the fund', 74, INK2, 400, 'ms')
    c.foot(3120, ['A client of such a fund names the charity, and the fund sends the money. The return', "doesn't name the client. Dollars as printed in each year. Source: tax returns of the", "fund and of The People's Forum."]); c.save('CARD.png')
def card2():
    tie = {'Justice and Education Fund': "paid in 2018 for a workshop that also judged Cuba's revolution", F: "its co-director hosted Cuba's president in New York, 2023", 'Tricontinental': 'its executive director spoke at the same evening', 'CODEPINK': 'runs a program called "END THE CUBA BLOCKADE"', 'BreakThrough BT Media': 'runs the news outlet BreakThrough News'}
    c = Card(3750); y = c.head('Goldman Sachs Philanthropy Fund, 2017 to 2023', ['One Goldman Sachs fund.', f'Five groups. ${total() / 1e6:.0f} million.'], ["Clients' money that the fund sent to each group,", 'and a word on each of them'])
    y += 90; big = max(total(g) for g in GROUPS); full = R - L - 700
    for g in GROUPS:
        v = total(g); c.t(L, y, g, 100, INK, 700); c.t(L, y + 122, tie[g], 78, INK2); z = y + 240; w = max(v / big * full, 8)
        c.d.rectangle([L, z, L + w, z + 120], fill=ACC); c.t(L + w + 40, z + 60, f'${v / 1e6:.1f} million', 104, ACCT, 700, 'lm'); y = z + 185
    c.foot(y + 30, ["The returns don't say which client was behind a check, and no check is marked for Cuba.", "A House committee ties three of the groups to one client: The People's Forum,", "Tricontinental and BreakThrough News. Source: tax returns (Form 990)."]); c.save('CARD_2.png')
card1(); card2()
