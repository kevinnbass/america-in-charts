#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, YEARS, NY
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
    c = Card(3750)
    c.head('American adults, 1968 to 1994', ["Americans turned against the", "husband's slap, not the wife's"], ['Of 100 adults, how many could imagine a situation', "in which they'd approve of the slap"])
    x0, x1, y0, y1 = 280, 2490, 3020, 1180; X = lambda y: x0 + 40 + (y - 1968) * (x1 - x0 - 40) / 26; Y = lambda p: y0 - p * (y0 - y1) / 30
    for p in (0, 10, 20, 30): c.d.rectangle([x0, Y(p) - 2, R, Y(p) + 1], fill=LINE); c.t(x0 - 30, Y(p), str(p), 78, MUTE, 400, 'rm')
    h = [(X(y), Y(v[1])) for y, v in YEARS.items()]; w = [(X(y), Y(v[2])) for y, v in YEARS.items() if v[2] is not None]
    for pts, col, big in ((w, INK, INK), (h, ACC, ACCT)):
        c.d.line(pts, fill=col, width=26, joint='curve')
        for x, y in pts: c.d.ellipse([x - 36, y - 36, x + 36, y + 36], fill=big)
    c.t(X(1981), Y(22) - 55, 'A wife slaps her husband', 104, INK, 700, 'ms')
    c.t(X(1968) + 60, Y(11.3), 'A husband slaps his wife', 100, ACCT, 700, 'ls')
    c.t(X(1968) - 10, Y(22) - 60, '22', 190, INK, 700, 'ls'); c.t(X(1968) - 10, Y(21) + 75, '21', 190, ACCT, 700, 'la')
    c.t(X(1994) + 70, Y(22), '22', 280, INK, 700, 'lm'); c.t(X(1994) + 70, Y(10), '10', 280, ACCT, 700, 'lm')
    c.t(X(1985), Y(13) - 65, '13', 110, ACCT, 600, 'ms'); c.t(X(1992), Y(12) - 65, '12', 110, ACCT, 600, 'ms')
    for y in YEARS: b = y in (1968, 1994); c.t(X(y) + (30 if y == 1994 else -30 if y == 1992 else 0), y0 + 35, str(y), 84, INK if b else MUTE, 700 if b else 400, 'la' if y == 1994 else 'ra' if y == 1992 else 'ma')
    c.foot(3190, ["Four national surveys; 524 adults in the last. For the wife's slap the summaries", 'give 22 at both ends and say it "has not declined". Women are hurt far more often.', 'Source: Violence Commission 1968; Straus and colleagues 1994; summary by M. Fiebert.']); c.save('CARD.png')
def card2():
    c = Card(3750)
    y = c.head('New York State, January to March 2000', ["Fewer New Yorkers thought a", "wife's slap was against the law"], ['"From what you know, is it against the law in New York State"', 'to slap your husband or wife during an argument? Answers of 100 adults']) + 120
    for who, lab, col, tc in (('husband', 'A husband slaps his wife', ACCT, PAPER), ('wife', 'A wife slaps her husband', INK, PAPER)):
        v = NY[who, 'against']; c.t(L, y, lab, 112, INK, 700); y += 165; x = L; S = (R - L) / 100
        for p, f, t, n in zip(v, (col, GREY, '#e9e4d8'), (tc, INK, INK2), ('Yes', 'No', "Don't know")):
            e = x + p * S; c.d.rectangle([x, y, e - 8, y + 330], fill=f); big = n == 'Yes'
            c.t(x + 45 if big else (x + e - 8) / 2, y + 165, str(p), 270 if big else 130, t, 700 if big else 600, 'lm' if big else 'mm')
            c.t(x if big else (x + e - 8) / 2, y + 360, 'Yes, against the law' if big else n, 80, INK2, 600 if big else 400, 'la' if big else 'ma'); x = e
        y += 610
    c.foot(y, ['1,200 adults by phone at six places in the state, not the whole state.', 'Half of them were asked about each slap. Women are hurt far more often.', 'Source: Carlson and Worden, University at Albany, 2001, table 3.1.']); c.save('CARD_2.png')
card1(); card2()
