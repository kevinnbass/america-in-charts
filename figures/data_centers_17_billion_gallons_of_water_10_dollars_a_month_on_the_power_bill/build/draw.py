#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from tables/ and sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, WATER, P
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, GREY, GREEN, GREENT = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#bdb7aa', '#3f7d78', '#1f5551'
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
def card1():
    c = Card(4300); y = c.head('Data centers, question by question', ['America picked the wrong', 'fight with data centers'], []) + 6
    T = [('How much water?', 'On site, 2023. America draws it in under 2 hours', '17 billion gal.', 2), ('Can it strain a small town?', "One company's share of water, The Dalles, Oregon, 2024", 'A third', 0),
         ('Your power bill?', 'Where power is short, New Jersey to Illinois, 2026', '+$10 a month', 1), ('How much electricity?', f"Share of America's, 2024. Forecast for 2030: {P['share_2030']}%", f"{P['share_2024']}%", 0),
         ('Jobs that last?', 'At a typical one in Virginia. While it is built: 1,500', 'About 50', 0), ('Loud?', 'Sites in Virginia with noise that neighbors call a problem', '1 in 10', 0),
         ('Farmland?', 'Data centers against farms in Virginia, in acres', '1 to 1,000', 2), ('Who pays if it closes?', 'You could. Ohio: share of their power they must pay for', '60 to 85%', 0), ('A ban?', "New York's pause, signed December 23, 2026", '1 year', 0)]
    for q, s, n, k in T:
        c.d.rectangle([L, y, R, y + 2], fill=LINE); mid = y + 138; col = (INK, ACCT, GREENT)[k]
        c.t(L, mid - 8, q, 114, col, 650, 'ls'); b = c.t(L, mid + 84, s, 74, MUTE, 400, 'ls'); a = c.t(R, mid + 10, n, 150, (INK2, ACCT, GREENT)[k], 700, 'rm'); assert a[0] > b[2] + 30 or a[3] < b[1], (q, a, b); y += 262
    c.foot(y, ['Power bill: a home using 1,000 kilowatt-hours, if the whole wholesale cost is passed on.', 'Sources: Berkeley Lab, USGS, Oregon Public Broadcasting, Monitoring Analytics, Virginia', "legislature's auditors, USDA, Ohio Power Company, New York State."]); c.save('CARD.png')
def card2():
    c = Card(3750); y = c.head('Billion gallons of water in a year', ['Home leaks waste far more', 'water than data centers use'], []) + 50
    x0, one, bar = L, 1780 / WATER[3][1], 250
    for (_, n), (a, b), col, ink, lab in zip(WATER, [('Data centers, in their own buildings', '2023'), ('Data centers, with their power plants', '2023'), ('Leaks in American homes', 'A usual year'), ('Water used outdoors at American homes', 'Mostly lawns and gardens, a usual year')], (ACC, ACC, GREY, GREY), (ACCT, ACCT, INK2, INK2), ('17', '229', 'Nearly 900', 'About 2,900')):
        z = c.t(L, y, a, 106, INK, 650); c.t(z[2] + 40, y + 24, b, 76, MUTE) if z[2] < 1900 else None; y += 150
        c.d.rectangle([x0, y, x0 + n * one, y + bar], fill=col); c.t(x0 + n * one + 36, y + bar / 2, lab, 150, ink, 700, 'lm'); y += bar + 85
    c.foot(y, ['Data centers: water used up. Homes: water drawn. Outdoors: nearly 8 billion gallons a day.', 'Sources: Lawrence Berkeley National Laboratory, 2024; Environmental Protection Agency.']); c.save('CARD_2.png')
if __name__ == '__main__': card1(); card2()
