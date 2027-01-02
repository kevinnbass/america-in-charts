#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, YEARS, HS, CO, OWN, PLACES, share
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, SOFT, PALE = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#f1dcd2', '#e9b8a6'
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
    h = {int(y): share(y, 'men', HS, OWN)[0] for y in YEARS}; o = {int(y): share(y, 'men', CO, OWN)[0] for y in YEARS}; c = Card(3750)
    c.head('United States, men aged 30 to 50', ['High school men once owned homes', 'nearly as often as college men'], ['Of every 100 men, how many lived in a home', 'that they, their wife or their partner owned'])
    x0, x1, y0, y1 = 270, 2590, 3010, 1210; X = lambda y: x0 + (y - 1980) * (x1 - x0) / 44; Y = lambda p: y0 - p * (y0 - y1) / 80
    for p in (0, 20, 40, 60, 80): c.d.rectangle([x0, Y(p) - 2, x1, Y(p) + 1], fill=LINE); c.t(x0 - 40, Y(p), str(p), 78, MUTE, 400, 'rm')
    c.d.polygon([(X(y), Y(v)) for y, v in o.items()] + [(X(y), Y(v)) for y, v in reversed(list(h.items()))], fill=SOFT)
    for m, col, dark in ((o, INK2, INK), (h, ACC, ACCT)):
        c.d.line([(X(y), Y(v)) for y, v in m.items()], fill=col, width=24, joint='curve')
        for y, v in m.items():
            r = 36 if y in (1980, 2024) else 22; c.d.ellipse([X(y) - r, Y(v) - r, X(y) + r, Y(v) + r], fill=dark if r == 36 else col)
            up = m is o; big = y in (1980, 2024)
            if y == 2024: c.t(X(y) + 55, Y(v), f'{v:.0f}', 170, dark, 700, 'lm')
            elif y == 1980: c.t(X(y) + 5, Y(v) + (-50 if up else 60), f'{v:.0f}', 170, dark, 700, 'ls' if up else 'la')
            else: c.t(X(y), Y(v) + (-45 if up else 45), f'{v:.0f}', 104, dark, 600, 'ms' if up else 'ma')
    c.t(X(2003.6), Y(61), 'Four years of college', 92, INK, 700, 'la'); c.t(X(1980.3), Y(53), 'Stopped at', 92, ACCT, 700, 'la'); c.t(X(1980.3), Y(53) + 108, 'high school', 92, ACCT, 700, 'la')
    for y in h: b = y in (1980, 2024); c.t(X(y), y0 + 35, str(y), 84 if b else 78, INK if b else MUTE, 700 if b else 400, 'ma')
    c.foot(3180, ["High school: finished it, went no further. About 71 and 75 in 1980: partners", 'and roommates had one code. From 2010 on a survey, before it the census.', "Our count from the Census Bureau's files of individual people."]); c.save('CARD.png')
def card2():
    rows = [('He, his wife or his partner owns it', OWN), ('He, his wife or his partner rents it', PLACES[2:4]), ("A parent's home, owned", PLACES[4:5]), ("A parent's home, rented", PLACES[5:6]), ("Another relative's home, owned", PLACES[6:7]), ("Another relative's home, rented", PLACES[7:8]),
            ("Somebody else's home, owned", PLACES[8:9]), ("Somebody else's home, rented", PLACES[9:10]), ('Prison, jail, hospital, nursing home', PLACES[10:11]), ('Other group housing', PLACES[11:])]
    rows = [(n, share('1980', 'men', HS, p)[0], share('2024', 'men', HS, p)[0]) for n, p in rows]; assert abs(sum(r[1] for r in rows) - 100) < 1e-9 and abs(sum(r[2] for r in rows) - 100) < 1e-9
    rows.sort(key=lambda r: -r[2]); c = Card(3750)
    y = c.head('United States, men aged 30 to 50 who stopped at high school', ["Grown sons in a parent's own home:", 'from 3.5% to 11.7%'], ['Where they lived in 1980 and in 2024, of every 100']) + 30
    c.d.rectangle([L, y + 8, L + 70, y + 78], fill=PALE); c.t(L + 95, y + 43, '1980', 84, INK2, 600, 'lm'); c.d.rectangle([L + 400, y + 8, L + 470, y + 78], fill=ACCT); c.t(L + 495, y + 43, '2024', 84, ACCT, 700, 'lm'); y += 150
    xb = 1480; k = (R - 230 - xb) / 72
    for n, a, b in rows:
        hot = n == "A parent's home, owned"
        if hot: c.d.rectangle([L - 45, y - 18, R + 45, y + 200], fill=SOFT)
        c.t(L, y + 91, n, 78, ACCT if hot else INK, 700 if hot else 500, 'lm')
        for j, (v, col, tc) in enumerate(((a, PALE, INK2), (b, ACCT, ACCT))): q = y + 94 * j; c.d.rectangle([xb, q, xb + v * k, q + 86], fill=col); c.t(xb + v * k + 28, q + 43, f'{v:.1f}', 88 if hot else 80, tc, 700 if j or hot else 500, 'lm')
        y += 228
    c.foot(y + 10, ['High school: finished it, went no further. In 1980 partners and roommates had', "one code; all of them are counted as partners here. Our count from the Census", "Bureau's files of individual people, census of 1980 and survey of 2024."]); c.save('CARD_2.png')
if __name__ == '__main__': card1(); card2()
