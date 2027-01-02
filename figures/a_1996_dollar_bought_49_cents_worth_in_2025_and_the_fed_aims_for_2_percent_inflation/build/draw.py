#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, YEARS, bought, at
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, SOFT, MARK = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#f1dcd2', '#ffe45c'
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
    a, z = YEARS[0], YEARS[-1]; c = Card(3750)
    c.head('What a dollar of 1996 bought', ['A 1996 dollar bought just', "49 cents' worth in 2025"], ['By consumer prices, every year. The dashed line: a dollar if prices', 'rose exactly 2 percent a year, the rate the Federal Reserve aims for'])
    x0, x1, y0, y1 = 310, 2780, 2960, 1110; X = lambda y: x0 + (y - a) * (x1 - x0) / (z - a); Y = lambda p: y0 - p * (y0 - y1) / 100
    for p in (0, 25, 50, 75, 100): c.d.rectangle([x0, Y(p) - 2, x1, Y(p) + 1], fill=LINE); c.t(x0 - 50, Y(p), f'{p}¢' if p < 100 else '$1', 78, MUTE, 400, 'rm')
    pts = [(X(y), Y(bought(a, y))) for y in YEARS]; two = [(X(y), Y(at(2, y - a))) for y in YEARS]
    c.d.polygon([(x0, y0)] + pts + [(x1, y0)], fill=SOFT)
    n = 400
    for i in range(0, n, 10):
        f = lambda j: a + (z - a) * j / n; c.d.line([(X(f(j)), Y(at(2, f(j) - a))) for j in range(i, i + 7)], fill=INK2, width=15, joint='curve')
    c.d.line(pts, fill=ACC, width=26, joint='curve')
    for x, y in pts: c.d.ellipse([x - 18, y - 18, x + 18, y + 18], fill=ACC)
    for (x, y), r, col in ((pts[0], 36, ACCT), (pts[-1], 38, ACCT), (two[-1], 26, INK2)): c.d.ellipse([x - r, y - r, x + r, y + r], fill=col)
    for y in (a, 2005, 2015, z): b = y in (a, z); c.t(X(y), y0 + 35, str(y), 84, INK if b else MUTE, 700 if b else 400, 'ma')
    c.t(X(z) + 20, Y(20), f'{bought(a, z):.0f}¢', 380, ACCT, 700, 'rs'); c.t(X(z), Y(20) + 115, 'by consumer prices', 88, INK2, 600, 'rs')
    c.t(X(z) + 20, Y(79), f'{at(2, z - a):.0f}¢', 200, INK2, 700, 'rs'); c.t(X(z), Y(79) + 100, 'at exactly 2% a year', 84, INK2, 600, 'rs')
    c.foot(3135, ["Consumer price index, yearly averages. The Fed's goal uses another price index", 'and became official in January 2012. Source: Federal Reserve Bank of Minneapolis.']); c.save('CARD.png')
def card2():
    c = Card(3750); y = c.head('Federal Reserve, closed meeting, July 3, 1996', ['In 1996 Greenspan warned the', 'Fed to keep its 2 percent quiet'], []) + 60
    c.t(L, y, 'Chairman Alan Greenspan to the leaders of the Federal Reserve:', 86, INK2, 600); y += 170
    lines = [('"I will tell you that ', 'if the 2 percent'), ('', 'inflation figure gets out of this room,'), ('it is going to create more problems', ''), ('for us than I think any of you might', ''), ('anticipate."', '')]
    f0, f1 = font('n', 152, 450), font('n', 152, 650); top = y
    for p, m in lines:
        w = c.d.textlength(p, font=f0)
        if m: c.d.rectangle([L + 50 + w - 12, y + 2, L + 50 + w + c.d.textlength(m, font=f1) + 14, y + 176], fill=MARK)
        c.d.text((L + 50, y), p, font=f0, fill=INK); c.d.text((L + 50 + w, y), m, font=f1, fill=INK); assert L + 50 + w + c.d.textlength(m, font=f1) < R; y += 190
    c.d.rectangle([L, top, L + 14, y - 20], fill=ACC); y += 70
    c.t(L, y, 'The same words in the transcript, page 72:', 80, INK2, 600); y += 130
    s = Image.open(f'{ROOT}/sources/warning_page_72.png').convert('RGB'); k = (R - L - 40) / s.width; s = s.resize((int(s.width * k), int(s.height * k)), Image.LANCZOS)
    d = ImageDraw.Draw(s); m = Image.new('RGB', s.size, 'white'); md = ImageDraw.Draw(m); u = s.width / 1195
    for a, b, yy in ((987, 1180, 222), (19, 1180, 250), (19, 1118, 278), (19, 300, 306)): md.rectangle([a * u, (yy - 1) * u, b * u, (yy + 27) * u], fill=MARK)
    from PIL import ImageChops
    s = ImageChops.multiply(s, m); c.d.rectangle([L, y, R, y + s.height + 40], fill='white', outline='#bdb7aa', width=4); c.i.paste(s, (L + 20, y + 20)); y += s.height + 110
    c.foot(y, ['Said in a warning against leaks of every kind. In 1996 prices were rising about 3% a year.', 'Source: Federal Reserve, transcript of the meeting of July 2-3, 1996.']); c.save('CARD_2.png')
card1(); card2()
