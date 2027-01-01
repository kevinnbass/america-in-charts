#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, SHARE, ST
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, SOFT = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#f1dcd2'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s, h): s.i = Image.new('RGB', (W, h), PAPER); s.d = ImageDraw.Draw(s.i); s.h = h
    def t(s, x, y, txt, size, col=INK, wt=400, a='la', k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col, anchor=a); b = s.d.textbbox((x, y), txt, font=f, anchor=a); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= s.h, ('runs out', txt, b); return b
    def head(s, kick, title, sub):
        s.t(L, 95, kick.upper(), 72, MUTE, 600); s.d.rectangle([L, 205, R, 208], fill=LINE); y = 255; z = 250
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in title) > R - L: z -= 2
        for l in title: s.t(L, y, l, z, INK, 650, k='n'); y += int(z * 1.05)
        y += 30
        for l in sub: s.t(L, y, l, 92, INK2); y += 118
    def foot(s, y, src):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 40
        for l in src: s.t(L, y, l, 72, MUTE); y += 92
        s.i = s.i.crop((0, 0, W, y + 40)); s.h = y + 40
    def save(s, n): assert s.h <= 1.25 * W, s.h; s.i.save(f'{ROOT}/{n}', optimize=True)
def card1():
    c = Card(3750); c.head('United States, 1970 to 2025', ['Parent or child born abroad:', '7% in 1970, 26% in 2025'], ['Share of children born in another country or with a parent who was'])
    x0, x1, y0, y1 = 300, 2700, 2940, 1150; X = lambda y: x0 + 60 + (y - 1970) * (x1 - x0 - 60) / 55; Y = lambda p: y0 - p * (y0 - y1) / 30
    for p in (0, 10, 20): c.d.rectangle([x0, Y(p) - 2, x1, Y(p) + 1], fill=LINE); c.t(x0 - 30, Y(p), f'{p}%', 78, MUTE, 400, 'rm')
    S = dict(sorted(SHARE.items())); pts = [(X(y), Y(p)) for y, p in S.items()]; c.d.polygon([(pts[0][0], y0)] + pts + [(pts[-1][0], y0)], fill=SOFT); c.d.line(pts, fill=ACC, width=24, joint='curve')
    for (x, y), yr in zip(pts, S): z = 40 if yr in (1970, 2025) else 28 if yr in (1990, 2000) else 15; c.d.ellipse([x - z, y - z, x + z, y + z], fill=ACCT if z == 40 else ACC)
    for y in (1970, 1990, 2000, 2025): b = y in (1970, 2025); c.t(X(y), y0 + 55, str(y), 84, INK if b else MUTE, 700 if b else 400, 'ma')
    c.t(X(1970) + 70, Y(S[1970]) + 90, f'{S[1970]:.0f}%', 230, INK, 700, 'lt'); c.t(X(2025) + 60, Y(S[2025]) - 90, f'{S[2025]:.0f}%', 230, ACCT, 700, 'rs')
    for y in (1990, 2000): c.t(X(y) - 30, Y(S[y]) - 60, f'{S[y]:.0f}%', 130, INK2, 600, 'rs')
    c.foot(3130, ['1970, 1990, 2000: census. From 2006: yearly Census survey (not 2020).', '1970: under 15. Later: under 18, living with a parent, by the parent\'s birthplace.', 'People born abroad to American parents don\'t count as born abroad.', 'Source: U.S. Census Bureau.']); c.save('CARD.png')
GRID = """AK,,,,,,,,,,ME|,,,,,,,,,VT,NH|WA,ID,MT,ND,MN,IL,WI,MI,NY,RI,MA|OR,NV,WY,SD,IA,IN,OH,PA,NJ,CT,|CA,UT,CO,NE,MO,KY,WV,VA,MD,DE,|,AZ,NM,KS,AR,TN,NC,SC,,,|,,,OK,LA,MS,AL,GA,,,|HI,,,TX,,,,,FL,,"""
AB = dict(zip('AL AK AZ AR CA CO CT DE FL GA HI ID IL IN IA KS KY LA ME MD MA MI MN MS MO MT NE NV NH NJ NM NY NC ND OH OK OR PA RI SC SD TN TX UT VT VA WA WV WI WY'.split(), ST))
def card2():
    c = Card(3750); c.head('United States, 1990 and 2025', ['Not just California:', '3 states in 1990, 21 in 2025'], ['States where at least 1 in 5 children live', 'with a parent born in another country'])
    q, seen = 142, set()
    for top, yr, j in ((1090, 1990, 0), (2300, 2025, 2)):
        n = 0
        for r, row in enumerate(GRID.split('|')):
            for k, ab in enumerate(row.split(',')):
                if not ab: continue
                on = ST[AB[ab]][j] >= 20; n += on; seen.add((ab, yr)); x, y = L + k * q, top + r * q; c.d.rectangle([x, y, x + q - 10, y + q - 10], fill=ACC if on else '#e9e4d8'); c.t(x + (q - 10) / 2, y + (q - 10) / 2, ab, 66, '#ffffff' if on else MUTE, 700 if on else 400, 'mm')
        c.t(2270, top + 330, str(yr), 130, INK2, 600, 'ms'); c.t(2270, top + 760, str(n), 430, ACCT if j else INK, 700, 'ms'); c.t(2270, top + 890, 'states', 130, INK2, 600, 'ms')
    assert len(seen) == 100
    c.foot(3480, ['Share of all children under 18 in households. Source: U.S. Census Bureau.']); c.save('CARD_2.png')
card1(); card2()
