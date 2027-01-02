#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, WHO, Q, at_once
from PIL import Image, ImageChops, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, PALE, GREY, MARK = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#e9b9a5', '#bdb7aa', '#ffe066'
BAND = '#ffeb99'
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
def pos(w):
    """a date on the calendar; one known only by its month or year stands in the middle of it"""
    d = w[0] + (w[1] - w[0]) / 2; return d.year + (d.timetuple().tm_yday - 1) / 365.25
OFFICE = {'Victor Manuel Rocha': 'State Department, White House council, ambassador to Bolivia', 'Kendall Myers': 'State Department, senior intelligence analyst', 'Ana Montes': "Top Cuba analyst at the Pentagon's spy agency"}
CAUGHT = {'Victor Manuel Rocha': 'caught 2023', 'Kendall Myers': 'caught 2009', 'Ana Montes': 'caught 2001'}
def card1():
    c = Card(3750); y = c.head("Three secret agents of Cuba, 1973 to 2023", ['Havana had three agents inside', 'the American government at once'], [])
    sw = y + 20
    for x, col, txt in ((L, PALE, 'secret agent for Cuba'), (L + 1140, ACCT, 'also inside the U.S. government')): c.d.rectangle([x, sw + 8, x + 90, sw + 78], fill=col); c.t(x + 120, sw, txt, 84, INK2)
    a0, a1 = 1973, 2024; X = lambda v: L + (v - a0) / (a1 - a0) * (R - L); y0 = sw + 200; rows = 3; step = 590; base = y0 + 300 + rows * step
    m = WHO['Ana Montes']; bx = X(pos(m[2])), X(pos(m[3])); years = at_once()[2]
    c.d.rectangle([bx[0], y0, bx[1], base], fill=BAND); mid = (bx[0] + bx[1]) / 2
    c.t(mid, y0 + 20, f'{years} years', 170, INK, 700, 'ma'); c.t(mid, y0 + 210, 'all three at once', 84, INK, 600, 'ma')
    for i, (n, w) in enumerate(WHO.items()):
        y = y0 + 330 + i * step; c.t(L, y, n, 112, INK, 700); c.t(L, y + 135, OFFICE[n], 80, INK2); t, b = y + 255, y + 425
        c.d.rectangle([X(pos(w[0])), t, X(pos(w[1])), b], fill=PALE); c.d.rectangle([X(pos(w[2])), t, X(pos(w[3])), b], fill=ACCT)
        c.t((X(pos(w[2])) + X(pos(w[3]))) / 2, (t + b) / 2, f'{w[2][0].year} to {w[3][0].year}', 104, 'white', 700, 'mm')
        if w[0][0].year != w[2][0].year: c.t(X(pos(w[0])) + 24, (t + b) / 2, str(w[0][0].year), 78, INK, 600, 'lm')
        if n == 'Victor Manuel Rocha': c.t(R - 60, (t + b) / 2, CAUGHT[n], 84, INK, 600, 'rm')
        else: c.t(X(pos(w[1])) + 30, (t + b) / 2, CAUGHT[n], 84, INK, 600, 'lm')
        assert CAUGHT[n].endswith(str(w[1][0].year))
    c.d.rectangle([L, base, R, base + 4], fill=GREY)
    for v in range(1980, 2021, 10): c.d.rectangle([X(v) - 2, base, X(v) + 2, base + 24], fill=GREY); c.t(X(v), base + 36, str(v), 78, INK2, a='ma')
    c.foot(base + 185, ['All three pleaded guilty. Myers: 1983 is the first year on the job after his recruitment', 'that the papers give. Sources: Defense Department Inspector General, 2005;', 'Justice Department, 2009, 2010, 2024 and 2026.']); c.save('CARD.png')
def marked(name, width, marks):
    p = Image.open(f'{ROOT}/sources/{name}').convert('L'); s = width / p.width; p = p.resize((int(p.width * s), int(p.height * s)), Image.LANCZOS).convert('RGB'); m = Image.new('RGB', p.size, 'white'); d = ImageDraw.Draw(m)
    for x0, y0, x1, y1 in marks: d.rectangle([x0 * s, y0 * s, x1 * s, y1 * s], fill=MARK)
    return ImageChops.multiply(p, m)
def card2():
    c = Card(3750); y = c.head('Ana Montes, analyst at the Defense Intelligence Agency', ['Cuba gave its spy a medal. American', 'intelligence gave her an award.'], ["From the Pentagon's own report on her, released with black bars"])
    for big, small, name, marks in (('1989', "Cuba's spy service", 'page_16_cut.png', M16), ('Later', 'the Director of Central Intelligence (DCI)', 'page_34_cut.png', M34)):
        y += 60; b = c.t(L, y, big, 220, ACCT, 700); c.t(b[2] + 60, b[3], small, 96, INK2, 600, 'ls'); y = b[3] + 50
        p = marked(name, R - L - 120, marks); c.d.rectangle([L, y, R, y + p.height + 80], fill='white', outline=LINE, width=4); c.i.paste(p, (L + 60, y + 40)); y += p.height + 80
    assert '1989' in Q['montes_medal']
    c.foot(y + 110, ['The report gives 1997 as the year of the American award. She was arrested in 2001', 'and pleaded guilty in 2002. Source: Defense Department Inspector General, Report', '05-INTEL-18, June 16, 2005, pages 13, 16 and 34.']); c.save('CARD_2.png')
M16 = [(1196, 48, 1586, 92), (30, 94, 636, 138)]  # "awarded a medal by the Cuban Intelligence Service."
M34 = [(1218, 22, 1552, 66), (34, 70, 1088, 114), (772, 168, 1602, 212), (34, 216, 176, 260)]  # "the DCI awarded her the ... Certificate of Distinction", "one of the highest awards that the DCI can bestow"
if __name__ == '__main__': card1(); card2()
