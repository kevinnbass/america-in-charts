#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ and build/outlines.json.gz (Python 3 and Pillow)."""
import collections, gzip, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, FULL, NOW, ALL, alone
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, GREY = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#d3ccbc'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s, h): s.i = Image.new('RGB', (W, h), PAPER); s.d = ImageDraw.Draw(s.i); s.h = h
    def t(s, x, y, txt, size, col=INK, wt=400, a='la', k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col, anchor=a); b = s.d.textbbox((x, y), txt, font=f, anchor=a); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= s.h, ('runs out', txt, b); return b
    def head(s, kick, title, sub=()):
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
with gzip.open(f'{ROOT}/build/outlines.json.gz', 'rt') as f: SHAPES = json.load(f)
# the 1990 borders stand in for 1980; an area made between the two years gets the color of the 1980 county it was cut out of
PARENT = {'02013': '02010', '02016': '02010', '02188': '02140', '02164': '02070', '04012': '04027', '35006': '35061'}
BOX = (-2350, -1565, 2260, 1345)  # kilometers; Alaska and Hawaii are set in below the Southwest, Alaska at about a third of its scale
def place(g, x, y): return (x, y) if g == 'US' else (-2290 + (x + 2160) * .33, 640 + (y + 2370) * .33) if g == 'AK' else (-1010 + (x + 338) * .9, 1030 + (y + 1027) * .9)
def map_(c, x0, y0, wide, year, data):
    k = 3; s = wide * k / (BOX[2] - BOX[0]); high = round((BOX[3] - BOX[1]) * s / k); im = Image.new('RGB', (wide * k, high * k), PAPER); d = ImageDraw.Draw(im); on = alone(data); edge = collections.defaultdict(set)
    for code, (g, *parts) in SHAPES[year].items():
        q = PARENT.get(code, code) if year == '1990' else code; assert q in data, code
        for p in parts:
            z = [((u - BOX[0]) * s, (v - BOX[1]) * s) for u, v in (place(g, *xy) for xy in p)]; d.polygon(z, fill=ACC if q in on else GREY, outline=PAPER, width=1)
            for a, b in zip(z, z[1:]): edge[(a, b) if a < b else (b, a)].add(code[:2])
    for (a, b), st in edge.items():
        if len(st) > 1: d.line([a, b], fill=PAPER, width=6)
    c.i.paste(im.resize((wide, high), Image.LANCZOS), (x0, y0)); return high
def key(c, x, y, col, txt): c.d.rectangle([x, y + 8, x + 70, y + 78], fill=col); return c.t(x + 100, y, txt, 80, INK2, 600)[2] + 90
TITLE = ['In most of America, living alone', 'has beaten the full house']
KICK = 'Who fills American homes, county by county'
FOOT = ['1980: full count. 2020 to 2024: survey, and small counties carry survey error.', 'Source: Census Bureau, 1980 census, table 33, and survey table B11016.']
def side(c, x, y, year, big, small, col): c.t(x, y, year, 110, INK2, 600); c.t(x - 8, y + 135, big, 205, col, 700); c.t(x, y + 385, small[0], 84, INK2); c.t(x, y + 490, small[1], 84, INK2)
def card():
    c = Card(3800); y = c.head(KICK, TITLE); y += 10; x = key(c, L, y, ACC, 'More people living alone'); key(c, x, y, GREY, 'More homes with four or more people'); y += 165
    for yr, data, tag, big in (('1990', FULL[1980], '1980', '1 in 7'), ('2024', NOW, '2020–2024', '6 in 7')):
        h = map_(c, 860, y, 2005, yr, data); side(c, L, y + 220, tag, big, ('counties:', f'{len(alone(data)):,} of {len(data):,}'), INK if tag == '1980' else ACCT); y += h + 30
    c.foot(y + 5, FOOT); c.save('CARD.png')
def card_2():
    c = Card(3800); c.head('U.S. counties, 1980 to 2024', ['By 2000, living alone had beaten', 'the full house in most counties'], ['Counties with more people living alone than homes', 'with four or more people, in every 100 counties'])
    y0, y1, x0 = 2950, 1130, 330; Y = lambda v: y0 - v * (y0 - y1) / 100
    for v in (0, 25, 50, 75, 100): c.d.rectangle([x0, Y(v) - 2, R, Y(v) + 1], fill=LINE); c.t(x0 - 30, Y(v), str(v), 78, MUTE, 400, 'rm')
    step = (R - x0) / len(ALL)
    for i, (yr, d) in enumerate(ALL.items()):
        v = 100 * len(alone(d)) / len(d); m = x0 + step * (i + .5); e = i in (0, len(ALL) - 1); c.d.rectangle([m - 150, Y(v), m + 150, y0], fill=ACC if i else GREY)
        c.t(m, Y(v) - 30, f'{v:.0f}', 150, ACCT if i else INK, 700, 'ms'); c.t(m, y0 + 35, yr.replace('2020-', '2020–'), 76, INK if e else MUTE, 700 if e else 400, 'ma')
    c.foot(3135, ['Full counts of the census; the last bar is the survey of 2020 to 2024.', 'Source: Census Bureau, homes by number of people, every county.']); c.save('CARD_2.png')
if __name__ == '__main__': card(); card_2()
