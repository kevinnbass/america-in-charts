#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, T3
from PIL import Image, ImageChops, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, GREY = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#bdb7aa'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s, h=3750): s.i = Image.new('RGB', (W, h), PAPER); s.d = ImageDraw.Draw(s.i)
    def t(s, x, y, txt, size, col=INK, wt=400, a='la', k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col, anchor=a); b = s.d.textbbox((x, y), txt, font=f, anchor=a); assert b[0] >= 40 and b[2] <= W - 40, ('runs out', txt, b)
    def head(s, kick, title, sub):
        s.t(L, 95, kick.upper(), 72, MUTE, 600); s.d.rectangle([L, 205, R, 208], fill=LINE); y = 255; z = 236
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in title) > R - L: z -= 2
        for l in title: s.t(L, y, l, z, INK, 650, k='n'); y += int(z * 1.05)
        y += 30
        for l in sub: s.t(L, y, l, 84, INK2); y += 108
        return y
    def foot(s, y, src, name):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 40
        for l in src: s.t(L, y, l, 70, MUTE); y += 90
        i = s.i.crop((0, 0, W, y + 40)); assert i.height <= 1.25 * W, i.height; i.save(f'{ROOT}/{name}', optimize=True); print(name, i.size)
def card1():
    c = Card(); c.head('Asthma, United States', ['Washington banned the $13.50', 'asthma inhaler and left', 'the $39.50 ones'], ['Average pharmacy price of one albuterol inhaler,', 'first half of 2004. The ban came at the end of 2008.'])
    base, tall, b = 2980, 1330, 860; r = T3['Total Market']
    for mid, p, big, col, l1, l2 in ((L + 660, float(r['generic_cfc']), '$13.50', GREY, 'Generic', 'banned'), (R - 660, float(r['ozone_safe_hfa']), '$39.50', ACCT, 'Ozone-safe brands', 'stayed on sale')):
        h = p / 39.47 * tall; c.d.rectangle([mid - b / 2, base - h, mid + b / 2, base], fill=col); c.t(mid, base - h - 35, big, 250, INK if col == GREY else ACCT, 700, 'ms'); c.t(mid, base + 35, l1, 100, INK, 700, 'ma'); c.t(mid, base + 155, l2, 92, INK2, 400, 'ma')
    c.d.rectangle([L, base, R, base + 4], fill=GREY)
    c.foot(3330, ['Averages over all payers, rounded by the FDA from $13.53 and $39.47. Source: Food and', 'Drug Administration, Federal Register, April 4, 2005, pages 17168 and 17185.'], 'CARD.png')
def card2():
    c = Card(); y = c.head('Federal Register, April 4, 2005, page 17187', ['The FDA wrote down who would', 'get most of the money'], ['Its own words on the extra money that patients and insurers would', 'pay once the cheap asthma inhaler was banned, about $1.2 billion a year']) + 60
    p = Image.open(f'{ROOT}/sources/fda_passage_page_17187.png').convert('L'); k = (R - L - 120) / p.width; p = p.resize((R - L - 120, round(p.height * k)), Image.LANCZOS)
    s = p.width / 173; X = lambda v: (v - 219) * s; Y = lambda v: (v - 531.5) * s
    page = Image.new('RGB', p.size, 'white'); d = ImageDraw.Draw(page)
    for x0, y0, x1 in ((304.4, 543.3, 361.9), (222, 553.2, 363.9), (281.9, 573.0, 326.5), (222, 582.9, 350.6)): d.rectangle([X(x0 - 1), Y(y0 - .3), X(x1 + 1), Y(y0 + 9.2)], fill='#ffe45c')
    page = ImageChops.multiply(page, p.convert('RGB')); c.d.rectangle([L, y, R, y + page.height + 100], fill='white', outline=GREY, width=4); c.i.paste(page, (L + 60, y + 50))
    c.foot(y + page.height + 170, ['Yellow added. A part goes to distributors and pharmacies, says the next sentence.', 'A forecast of 2005 at prices of 2004. Source: Food and Drug Administration.'], 'CARD_2.png')
card1(); card2()
