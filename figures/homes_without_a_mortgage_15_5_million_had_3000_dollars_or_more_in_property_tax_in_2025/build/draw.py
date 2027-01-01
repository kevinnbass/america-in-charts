#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, PLACES, share, MONTH, US
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACCT, GREY = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#9a3e20', '#bdb7aa'
STEPS = ((0, 'under 20%', '#f6e9e2', INK), (20, '20s, 30s', '#efcdbd', INK), (40, '40s, 50s', '#e2a58c', INK), (60, '60s, 70s', '#c4603d', '#ffffff'), (80, '80% up', '#8a3318', '#ffffff'))
WHERE = {'Alaska': ('AK', 0, 0), 'Maine': ('ME', 10, 0), 'Wisconsin': ('WI', 5, 1), 'Vermont': ('VT', 9, 1), 'New Hampshire': ('NH', 10, 1)}
for r, c0, line in ((2, 0, 'WA Washington,ID Idaho,MT Montana,ND North Dakota,MN Minnesota,IL Illinois,MI Michigan'), (2, 8, 'NY New York,MA Massachusetts'),
                    (3, 0, 'OR Oregon,NV Nevada,WY Wyoming,SD South Dakota,IA Iowa,IN Indiana,OH Ohio,PA Pennsylvania,NJ New Jersey,CT Connecticut,RI Rhode Island'),
                    (4, 0, 'CA California,UT Utah,CO Colorado,NE Nebraska,MO Missouri,KY Kentucky,WV West Virginia,VA Virginia,MD Maryland,DE Delaware'),
                    (5, 1, 'AZ Arizona,NM New Mexico,KS Kansas,AR Arkansas,TN Tennessee,NC North Carolina,SC South Carolina,DC District of Columbia'),
                    (6, 3, 'OK Oklahoma,LA Louisiana,MS Mississippi,AL Alabama,GA Georgia'), (7, 0, 'HI Hawaii'), (7, 3, 'TX Texas'), (7, 8, 'FL Florida')):
    for i, x in enumerate(line.split(',')): WHERE[x[3:]] = (x[:2], c0 + i, r)
assert set(WHERE) == set(PLACES) and len({v[1:] for v in WHERE.values()}) == 51 == len({v[0] for v in WHERE.values()})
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
    c = Card(3750); y0 = c.head('United States, homes without a mortgage, 2025', ['No mortgage. Still taxed $3,000', 'or more: 15.5 million homes.'], ['Share of the homes without a mortgage in each state that had', 'a property tax bill of $3,000 or more for the year']) + 50
    g = (R - L + 14) / 11; s = g - 14
    for p, (ab, col, row) in WHERE.items():
        v = round(share(p)); _, _, fill, ink = [x for x in STEPS if v >= x[0]][-1]; x, y = L + col * g, y0 + row * g
        c.d.rectangle([x, y, x + s, y + s], fill=fill); c.t(x + s / 2, y + 88, ab, 76, ink, 600, 'ms'); c.t(x + s / 2, y + 196, f'{v}%', 98, ink, 700, 'ms')
    c.foot(int(y0 + 8 * g + 40), ['Estimates from a survey. 2.7 million homes without a mortgage had no property tax.', 'Dollars of 2025. New Jersey and Connecticut are too close to rank.', 'Source: Census Bureau, American Community Survey 2025, table B25102.']); c.save('CARD.png')
def card2():
    lo, hi = MONTH[US][0][3], MONTH[US][0][2]; c = Card(3750)
    y = c.head('United States, homeowners, 2025', ['No mortgage: the median home', f'still cost ${lo} a month'], ['Median monthly housing cost: property tax, insurance, power, heat,', 'water and fees, and the mortgage where there is one']) + 130
    for l, v, col in (('Without a mortgage', lo, ACCT), ('With a mortgage', hi, GREY)):
        c.t(L, y, l, 104, INK, 700); y += 155; x = L + v / hi * (R - L); c.d.rectangle([L, y, x, y + 330], fill=col)
        if col == ACCT: c.t(x + 50, y + 165, f'${v:,}', 280, ACCT, 700, 'lm')
        else: c.t(x - 50, y + 165, f'${v:,}', 280, INK, 700, 'rm')
        y += 470
    c.foot(y + 10, ['Half of the homes cost more, half less. Repairs are not in it. Homes without a', 'mortgage have older owners: 56% are 65 or older, against 22% with one.', 'Source: Census Bureau, American Community Survey 2025, tables B25088, B25027.']); c.save('CARD_2.png')
card1(); card2()
