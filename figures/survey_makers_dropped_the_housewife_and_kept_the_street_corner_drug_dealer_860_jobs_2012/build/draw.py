#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, DROPPED, KEPT
from PIL import Image, ImageChops, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, YEL = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#ffe36e'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s, h=3750): s.i = Image.new('RGB', (W, h), PAPER); s.d = ImageDraw.Draw(s.i); s.h = h
    def t(s, x, y, txt, size, col=INK, wt=400, a='la', k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col, anchor=a); b = s.d.textbbox((x, y), txt, font=f, anchor=a); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= s.h, ('runs out', txt, b); return b
    def head(s, kick, title, sub):
        s.t(L, 95, kick.upper(), 72, MUTE, 600); s.d.rectangle([L, 205, R, 208], fill=LINE); y = 255; z = 236
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in title) > R - L: z -= 2
        for l in title: s.t(L, y, l, z, INK, 650, k='n'); y += int(z * 1.05)
        y += 40
        for l in sub: s.t(L, y, l, 84, INK2); y += 108
        return y
    def foot(s, y, src):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 40
        for l in src: s.t(L, y, l, 70, MUTE); y += 90
        s.i = s.i.crop((0, 0, W, y + 40)); s.h = y + 40
    def save(s, n): assert s.h <= 1.25 * W, s.h; s.i.save(f'{ROOT}/{n}', optimize=True)
    def struck(s, x, y, txt, size, col, wt):
        b = s.t(x, y, txt, size, col, wt, k='n'); m = y + size * .5; s.d.rectangle([x - 25, m - size * .03, b[2] + 30, m + size * .03], fill=INK)
    def marked(s, x, y, txt, size, wt=650):
        w = s.d.textlength(txt, font=font('n', size, wt)); s.d.rectangle([x - 22, y - size * .06, x + w + 26, y + size * 1.03], fill=YEL); s.t(x, y, txt, size, INK, wt, k='n'); return x + w
def card1():
    c = Card(); y = c.head('National survey on the standing of jobs, 2012', ['Survey makers crossed off', 'the housewife and kept', 'the drug dealer'], ["What they did with titles on an older list that, by their own", "report, the Census Bureau doesn't count as occupations"])
    y += 60; c.t(L, y, 'CROSSED OFF: 7', 92, ACCT, 700); y += 145
    c.struck(L + 25, y, DROPPED[0], 250, ACCT, 650); y += 305
    for t in DROPPED[1:]: c.struck(L + 25, y, t, 138, INK2, 450); y += 170
    c.t(L + 25, y + 15, "and four that the report doesn't name", 84, MUTE); y += 185
    c.t(L, y, 'KEPT: 2', 92, INK, 700); y += 140
    c.marked(L + 25, y, KEPT[1], 205); y += 265
    c.marked(L + 25, y, KEPT[0], 138); y += 230
    c.foot(y, ['The older list is from 1989. The new one had 860 titles and was built on the Census', 'list of occupations. Source: NORC at the University of Chicago, General Social Survey,', 'Methodological Report 124, 2015, p. 1.']); c.save('CARD.png')
def card2():
    c = Card(); y = c.head("In the survey report's own words", ['The housewife had to go. The', 'street corner drug dealer stayed.'], []); y += 50
    c.d.rectangle([L, y, L + 14, y + 1240], fill=ACCT); z = 142; f = font('n', z, 450); x0 = L + 75
    rows = [['"we dropped seven titles that refer to'], ['activities that the Census Bureau does not'], ['classify as an occupation (e.g., ', "*'housewife,'"], ["'retiree,' and 'prostitute') but ", '*kept two'], ["('panhandler' and ", "*'street corner"], ["*drug dealer'", ')."']]
    y += 10
    for r in rows:
        x = x0
        for p in r:
            if p[0] == '*': x = c.marked(x, y, p[1:], z)
            else: c.t(x, y, p, z, INK, 450, k='n'); x += c.d.textlength(p, font=f)
        y += 205
    y += 30; c.t(L, y, 'The same passage on page 1 of the report:', 78, MUTE, 600); y += 130
    p = Image.open(f'{ROOT}/sources/report_124_page_1_passage.png').convert('RGB'); m = Image.new('RGB', p.size, 'white'); d = ImageDraw.Draw(m)
    for b in ((2190, 143, 2552, 215), (578, 255, 824, 330), (1334, 255, 2094, 330)): d.rectangle(b, fill=YEL)
    p = ImageChops.multiply(p, m); h = round(p.height * (R - L) / p.width); p = p.resize((R - L, h), Image.LANCZOS); c.i.paste(p, (L, y)); c.d.rectangle([L, y, R, y + h], outline=LINE, width=4); y += h + 70
    c.foot(y, ['The list was built on the Census list of occupations. The report names three of the seven.', 'Source: NORC at the University of Chicago, General Social Survey, Methodological', 'Report 124, 2015, p. 1.']); c.save('CARD_2.png')
card1(); card2()
