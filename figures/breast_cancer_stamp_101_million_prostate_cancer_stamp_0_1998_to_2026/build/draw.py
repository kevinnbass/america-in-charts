#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, STAMPS, raised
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
    c = Card(3750); y = c.head('U.S. postage stamps, 1998 to November 2026', ['Breast cancer got a fundraiser,', 'prostate cancer got a sticker'], ['Money each stamp raised for research'])
    base, tall, b = 2560, 1610, 1180; m = (L + (R - L) / 4, R - (R - L) / 4); v = raised('Breast')
    c.d.rectangle([m[0] - b / 2, base - tall * v / 101, m[0] + b / 2, base], fill=ACCT)
    c.t(m[0], base - tall * v / 101 + 130, f'${v:.0f}', 480, '#ffffff', 700, 'ma'); c.t(m[0], base - tall * v / 101 + 640, 'million', 220, '#ffffff', 600, 'ma')
    c.t(m[1], base - 50, '$0', 480, INK, 700, 'ms')
    c.d.rectangle([L, base, R, base + 6], fill=GREY)
    for x, l in ((m[0], ('Breast cancer stamp', 'On sale since 1998. Costs more', 'than postage. The extra goes', 'to research.')), (m[1], ('Prostate cancer stamp', 'Issued in 1999 for 33 cents,', 'the price of a letter.', 'Nothing extra for research.'))):
        for j, t in enumerate(l): c.t(x, base + 50 + (0 if j == 0 else 30 + 100 * j), t, 104 if j == 0 else 80, INK if j == 0 else INK2, 700 if j == 0 else 400, 'ma')
    c.foot(3110, ['More than $101 million, in dollars of each year, not adjusted for inflation.', 'Breast cancer had a plain stamp, too, in 1996. Sources: U.S. Postal Service,', 'Postal Bulletin 21997, Congressional Research Service.']); c.save('CARD.png')
def card2():
    c = Card(3750); y = c.head('U.S. fundraising stamps, 1998 to November 2026', ['Seven stamps raised money', 'for a cause, none for prostate cancer'], ['Money raised by each stamp for its cause']) + 70
    names = {'Breast Cancer Research': 'Breast cancer', 'Heroes of 2001': 'Families of 9/11 rescuers', 'Save Vanishing Species': 'Elephants, rhinos, tigers', 'Stop Family Violence': 'Family violence', 'Healing PTSD': 'Veterans with PTSD', "Alzheimer's": "Alzheimer's", 'Know the Facts About Fentanyl': 'Fentanyl'}
    x0 = 1210; full = R - 330 - x0; step = 218
    for r in STAMPS + [None]:
        v = float(r['raised_million_dollars']) if r else 0; n = names[r['stamp']] if r else 'Prostate cancer'; hot = r is None
        c.t(x0 - 40, y + 75, n, 84, ACCT if hot else INK, 700 if hot else 500, 'rm')
        if v: c.d.rectangle([x0, y, x0 + max(3, full * v / 101), y + 150], fill=ACCT if v > 100 else ACC)
        c.t(x0 + full * v / 101 + 32, y + 75, '$0' if hot else ('$23,000' if v < .1 else f"${r['raised_million_dollars']}" + (' million' if v < 100 else 'M')), 100, ACCT if hot else INK, 700, 'lm'); y += step
    c.d.rectangle([x0 - 4, y - step * 8 - 20, x0, y - 40], fill=GREY)
    c.foot(y + 20, ['On sale for different lengths of time: breast cancer since 1998, fentanyl since', 'October 2026. Dollars of each year, not adjusted for inflation.', 'Sources: U.S. Postal Service; Government Accountability Office, GAO-08-45.']); c.save('CARD_2.png')
card1(); card2()
