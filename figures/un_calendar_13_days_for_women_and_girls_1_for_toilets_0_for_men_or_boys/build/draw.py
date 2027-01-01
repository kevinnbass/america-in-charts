#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, MONTHS, entries, counts, states, have
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACCT, PALE, GREY = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#ece8dd', '#cfc9bb'
ACCD = '#9a3e20'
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
    n = counts(); c = Card(3750)
    y = c.head("United Nations, list of international days", ['The UN has a day for toilets', 'and none for men'], ['How many UN days are named for'])
    y += 10; third = (R - L) / 3
    for i, (v, lab, col) in enumerate(((n['women or girls'], 'women or girls', ACCT), (n['toilets'], 'toilets', INK), (n['men, boys or fathers'], 'men or boys', MUTE))):
        x = L + [0, 1060, 1830][i]; b = c.t(x, y, str(v), 330, ACCD if i == 0 else INK, 700)
        x2 = x + 10; q = y + 400; c.d.rectangle([x2, q + 12, x2 + 64, q + 76], fill=col if i < 2 else PAPER, outline=MUTE if i == 2 else None, width=6); c.t(x2 + 92, q, lab, 88, INK, 600)
    top = y + 560; x0 = 330; pw = (R - x0) / 31; ph = 92; E = {}
    for m, d, a, u, k in entries():
        if k != 'week': E.setdefault((m, d), set()).add(k)
    for d in (1, 10, 20, 31): c.t(x0 + (d - .5) * pw, top, str(d), 60, MUTE, 400, 'ma')
    top += 85; days = (31, 29, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31)
    for m in range(1, 13):
        yy = top + (m - 1) * ph; c.t(L, yy + ph / 2 - 4, MONTHS[m - 1][:3], 68, INK2, 400, 'lm')
        for d in range(1, days[m - 1] + 1):
            k = E.get((m, d), set()); x = x0 + (d - 1) * pw
            c.d.rectangle([x + 4, yy + 4, x + pw - 5, yy + ph - 8], fill=ACCT if 'women or girls' in k else INK if 'toilets' in k else GREY if k else PALE)
    yt = top + 10 * ph; xt = x0 + 18 * pw; c.d.rectangle([xt - 6, yt - 6, xt + pw + 5, yt + ph + 2], outline=INK, width=6)
    yb = top + 12 * ph + 40; xm = xt - 1
    c.d.line([xm, yt + ph, xm, yb + 20], fill=INK, width=8)
    c.t(R, yb + 30, "November 19: World Toilet Day. It's International Men's Day, too.", 80, INK, 600, 'ra')
    c.foot(yb + 190, ["Gray: dates with any other UN day. Weeks are left out. The names on the list were", "counted. Parents, families and children have days, too, for both sexes together.", "Source: United Nations, list of international days and weeks, January 1, 2027."]); c.save('CARD.png')
TILES = {'Alaska': (0, 0, 'AK'), 'Maine': (0, 10, 'ME'), 'Vermont': (1, 9, 'VT'), 'New Hampshire': (1, 10, 'NH'), 'Washington': (2, 0, 'WA'), 'Idaho': (2, 1, 'ID'), 'Montana': (2, 2, 'MT'), 'North Dakota': (2, 3, 'ND'), 'Minnesota': (2, 4, 'MN'), 'Illinois': (2, 5, 'IL'), 'Wisconsin': (2, 6, 'WI'), 'Michigan': (2, 7, 'MI'), 'New York': (2, 8, 'NY'), 'Rhode Island': (2, 9, 'RI'), 'Massachusetts': (2, 10, 'MA'),
 'Oregon': (3, 0, 'OR'), 'Nevada': (3, 1, 'NV'), 'Wyoming': (3, 2, 'WY'), 'South Dakota': (3, 3, 'SD'), 'Iowa': (3, 4, 'IA'), 'Indiana': (3, 5, 'IN'), 'Ohio': (3, 6, 'OH'), 'Pennsylvania': (3, 7, 'PA'), 'New Jersey': (3, 8, 'NJ'), 'Connecticut': (3, 9, 'CT'),
 'California': (4, 0, 'CA'), 'Utah': (4, 1, 'UT'), 'Colorado': (4, 2, 'CO'), 'Nebraska': (4, 3, 'NE'), 'Missouri': (4, 4, 'MO'), 'Kentucky': (4, 5, 'KY'), 'West Virginia': (4, 6, 'WV'), 'Virginia': (4, 7, 'VA'), 'Maryland': (4, 8, 'MD'), 'Delaware': (4, 9, 'DE'),
 'Arizona': (5, 1, 'AZ'), 'New Mexico': (5, 2, 'NM'), 'Kansas': (5, 3, 'KS'), 'Arkansas': (5, 4, 'AR'), 'Tennessee': (5, 5, 'TN'), 'North Carolina': (5, 6, 'NC'), 'South Carolina': (5, 7, 'SC'),
 'Oklahoma': (6, 3, 'OK'), 'Louisiana': (6, 4, 'LA'), 'Mississippi': (6, 5, 'MS'), 'Alabama': (6, 6, 'AL'), 'Georgia': (6, 7, 'GA'), 'Hawaii': (7, 0, 'HI'), 'Texas': (7, 3, 'TX'), 'Florida': (7, 8, 'FL')}
def card2():
    h = set(have()); assert set(TILES) == {s for s, _ in states() if s != 'District of Columbia'}; c = Card(3750)
    y = c.head('United States, January 2023', ['38 States had a commission', 'for women, none for all men'], ['States with an official commission, council or office for women']) + 60
    assert len(h) == 38
    p = (R - 900 - L) / 11; x0 = 900
    c.t(L, y + 60, str(len(h)), 400, ACCD, 700); c.t(L + 10, y + 530, 'of 50 States', 88, INK, 600); c.t(L + 10, y + 640, 'for women', 88, INK2)
    c.t(L, y + 880, '0', 400, INK, 700); c.t(L + 10, y + 1350, 'for all boys', 88, INK, 600); c.t(L + 10, y + 1460, 'and men', 88, INK, 600)
    for s, (r, q, a) in TILES.items():
        x, yy = x0 + q * p, y + 40 + r * p * 1.08; on = s in h
        c.d.rounded_rectangle([x + 6, yy + 6, x + p - 6, yy + p - 2], 18, fill=ACCT if on else PALE, outline=None if on else GREY, width=5); c.t(x + p / 2, yy + p / 2, a, 78, '#ffffff' if on else INK2, 600, 'mm')
    c.foot(y + 1700, ["List of the Brookings Institution, January 13, 2023. Washington, D.C. had one for", "women and an office for fathers, men and boys. Florida had a council for Black men", "and boys. Virginia started a commission for boys and men in 2026."]); c.save('CARD_2.png')
card1(); card2()
