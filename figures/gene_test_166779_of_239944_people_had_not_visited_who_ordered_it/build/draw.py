#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, PEOPLE, NO_VISIT, SOME, TIE, DIAG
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
    c = Card(3750); y = c.head('Medicare, one gene test, 2018 to 2021', ['$2,000 gene tests. Most patients', "hadn't visited the prescriber in a year"], ['The test was billed to Medicare for 239,944 people. How often', 'had they visited the provider who ordered it?']) + 90
    w = R - L
    for i, (l, v) in enumerate((('7 in 10 had no visit in the year before', NO_VISIT), ('A visit that year, but not two in six months', SOME), ('Two or more visits in six months', TIE))):
        e = i == 0; h = 430 if e else 230; c.t(L, y, l, 116 if e else 96, INK, 700 if e else 600); y += 165 if e else 140; x = L + v / PEOPLE * w
        c.d.rectangle([L, y, R, y + h], fill='#efebe1'); c.d.rectangle([L, y, x, y + h], fill=ACCT if e else GREY)
        if e: c.t(L + 60, y + h / 2, f'{v:,}', 300, PAPER, 700, 'lm')
        else: c.t(x + 45, y + h / 2, f'{v:,}', 160, INK, 700, 'lm')
        y += h + (110 if e else 85)
    c.foot(y + 10, ['Each full bar is all 239,944 people. Visits as seen in Medicare claims by federal', "auditors, who didn't judge medical need. Billing code 81408. Lower two bars:", 'subtraction. Source: HHS Office of Inspector General, June 2023, pp. 6, 8, 14.']); c.save('CARD.png')
def card2():
    c = Card(3750); y = c.head('Medicare, one gene test, 2018 to 2021', ['High blood pressure led the claims', 'for a rare-disease gene test'], ['The ten main diagnoses with the most money, as a share of', "Medicare's payments for billing code 81408"]) + 70
    x0 = 1560; top = 25
    for i, (_, l, _, p, _) in enumerate(DIAG):
        e = i == 0; h = 170 if e else 112; c.t(x0 - 40, y + h / 2, l, 92 if e else 84, INK if e else INK2, 700 if e else 400, 'rm'); x = x0 + p / top * (R - x0 - 20)
        c.d.rectangle([x0, y, x, y + h], fill=ACCT if e else GREY); c.t(x - 35 if e else x + 28, y + h / 2, f'{p}%', 130 if e else 88, PAPER if e else INK, 700, 'rm' if e else 'lm'); y += h + (48 if e else 42)
    c.foot(y + 30, ['Officials of Medicare contractors told auditors that the test is not reasonable and', "necessary for high blood pressure. The other 51% is spread over 2,669 codes. The", "auditors didn't judge medical need. Source: HHS Inspector General, June 2023, pp. 8-9."]); c.save('CARD_2.png')
card1(); card2()
