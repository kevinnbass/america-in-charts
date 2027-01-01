#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, YEARS, LATER, year, span, cited
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, GREY = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#bdb7aa'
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
    c = Card(3750); y = c.head('United States, nuclear reactors', ['Nuclear power got a safety agency.', 'Then America stopped ordering reactors.'], ['Reactors ordered each year, 1953 to 1989'])
    # key
    y += 12; x = L
    for col, l in ((GREY, 'ran'), (ACCT, 'never ran')): c.d.rectangle([x, y + 8, x + 70, y + 78], fill=col); x = c.t(x + 95, y, l, 84, INK, 600)[2] + 90
    x0, base, top = 250, 2880, 1210; step = 62; bw = 50; Y = lambda n: base - n * (base - top) / 42; X = lambda yy: x0 + (yy - YEARS[0]) * step + 6
    end = X(YEARS[-1]) + bw + 6
    for n in (0, 10, 20, 30, 40):
        c.d.rectangle([x0, Y(n) - 2, end if not n else X(1975) - 7, Y(n) + 1], fill=LINE if n else GREY); c.t(x0 - 28, Y(n), str(n), 78, MUTE, 400, 'rm')
    for yy in YEARS:
        ran, no = year(yy); a = X(yy)
        if ran: c.d.rectangle([a, Y(ran), a + bw, base], fill=GREY)
        if no: c.d.rectangle([a, Y(ran + no), a + bw, Y(ran)], fill=ACCT)
    b = c.t(X(1973) + bw, Y(41) - 30, str(sum(year(1973))), 270, INK, 700, 'rs'); c.t(b[0] - 40, Y(41) - 30, 'ordered in 1973', 84, INK2, 600, 'rs')
    # the agency opens, January 1975
    g = X(1975) - 7; c.d.rectangle([g - 4, top - 10, g + 4, base], fill=INK)
    for i, l in enumerate(('January 1975:', 'the Nuclear Regulatory', 'Commission opens')): c.t(g + 45, top - 5 + 100 * i, l, 84, INK, 700 if i == 0 else 600)
    n = sum(span(1975, 1978)); assert span(1975, 1978)[0] == 0 and sum(span(1979, 1989)) == 0
    c.t(g + 45, 1720, str(n), 270, ACCT, 700); c.t(g + 50, 2015, 'ordered from 1975', 84, INK2, 600); c.t(g + 50, 2115, 'to 1978, none finished', 84, INK2, 600)
    z0, z1 = X(1979), end - 6; zy = base - 120; c.t((z0 + z1) / 2, zy - 32, '1979 to 1989: zero', 84, ACCT, 700, 'ms'); c.d.rectangle([z0, zy, z1, zy + 6], fill=ACCT); c.d.rectangle([z0, zy, z0 + 6, zy + 30], fill=ACCT); c.d.rectangle([z1 - 6, zy, z1, zy + 30], fill=ACCT)
    for yy in (1953, 1960, 1967, 1973, 1980, 1989): c.t(X(yy) + bw / 2, base + 32, str(yy), 78, INK if yy == 1973 else MUTE, 700 if yy == 1973 else 400, 'ma')
    # the four licensed in 2012, after a gap in the years
    four = [x for x in LATER if x['licensed'].startswith('2012')]; ran = sum(x['finished'] == 'yes' for x in four); m = 2745
    c.d.rectangle([m - 85, base - 2, m + 85, base + 1], fill=GREY); c.d.rectangle([m - 25, Y(ran), m + 25, base], fill=GREY); c.d.rectangle([m - 25, Y(len(four)), m + 25, Y(ran)], fill=ACCT)
    c.t(m, base + 32, '2012', 78, MUTE, 400, 'ma'); c.t(m, Y(len(four)) - 128, str(ran), 150, INK, 700, 'ms'); c.t(m, Y(len(four)) - 36, 'finished', 70, INK2, 600, 'ms')
    c.foot(3045, ['2012: the four licensed that year. Ten more, licensed 2015 to 2018, were never begun.', 'Demand grew more slowly and money was short, too: the chart shows when, not why.', 'Source: Energy Information Administration, Table E1; World Nuclear Association.']); c.save('CARD.png')
def card2():
    c = Card(3750); y = c.head('100 reactors canceled, 1972 to 1982', ['Power companies blamed the rules', 'for 38 of 100 canceled reactors'], ['Reasons the companies gave. Most reactors have more', 'than one, so the bars add up to more than 100.'])
    rows = [('demand_grew_less', 'Demand grew less than expected'), ('money', 'Money was short'), ('rules', 'Changing rules, late licenses'), ('cheaper_alternatives', 'Something else became cheaper'), ('state_said_no', 'The State said no'), ('other', 'Other reasons')]
    y += 60; full = (R - L - 330) / 52
    for k, l in rows:
        n = cited(k); hot = k == 'rules'; c.t(L, y, l, 88, INK, 700 if hot else 500); c.d.rectangle([L, y + 120, L + n * full, y + 255], fill=ACCT if hot else GREY); c.t(L + n * full + 35, y + 188, str(n), 150, ACCT if hot else INK2, 700, 'lm'); y += 325
    c.foot(y + 20, ['The study says that no company named the rules as the only reason.', 'Five of the 38 were canceled before the agency opened in January 1975.', 'Source: Energy Information Administration, DOE/EIA-0392, April 1983, Table 4.']); c.save('CARD_2.png')
card1(); card2()
