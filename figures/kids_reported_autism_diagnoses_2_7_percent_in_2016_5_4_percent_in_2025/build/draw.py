#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, YEARS, share
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, SOFT, BAR, GREY = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#f1dcd2', '#e9b9a5', '#bdb7aa'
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
ASKED = ['Share of children whose parent or other caregiver says a doctor or', 'other health care provider ever told them the child has autism']
def card1():
    m = {y: share(y) for y in YEARS}; c = Card(3750)
    y = c.head('United States, children 3 to 17', ["Kids’ reported autism diagnoses", 'nearly doubled, 2.7% to 5.4%'], ASKED)
    x0, x1, y1, y0 = 280, 2750, y + 130, 3010; X = lambda y: x0 + (y - 2016) * (x1 - x0) / 9; Y = lambda p: y0 - p * (y0 - y1) / 6
    for p in range(0, 7, 2): c.d.rectangle([x0, Y(p) - 2, x1, Y(p) + 1], fill=LINE); c.t(x0 - 30, Y(p), f'{p}%', 78, MUTE, 400, 'rm')
    pts = [(X(y), Y(p)) for y, p in m.items()]; c.d.polygon([(x0, y0)] + pts + [(x1, y0)], fill=SOFT); c.d.line(pts, fill=ACC, width=24, joint='curve')
    for y in YEARS: b = y in (2016, 2025); r = 36 if b else 24; c.d.ellipse([X(y) - r, Y(m[y]) - r, X(y) + r, Y(m[y]) + r], fill=ACCT if b else ACC)
    for y in YEARS: b = y in (2016, 2025); c.t(X(y), y0 + 35, str(y), 84, INK if b else MUTE, 700 if b else 400, 'ma')
    c.t(X(2016) + 60, Y(1.35), f'{m[2016]:.1f}%', 250, INK, 700, 'ls'); c.t(X(2016) + 70, Y(1.35) + 110, 'in 2016', 92, INK2, 600, 'ls')
    c.t(X(2025) - 190, Y(5.42), f'{m[2025]:.1f}%', 250, ACCT, 700, 'rs'); c.t(X(2025) - 200, Y(5.42) + 110, 'in 2025', 92, INK2, 600, 'rs')
    c.foot(3185, ["Parents’ answers in a yearly sample survey, not medical records. Counts Asperger’s.", "It can’t tell more autism from more screening and recognition.", "Source: Census Bureau, National Survey of Children’s Health, 2016 to 2025."]); c.save('CARD.png')
def card2():
    c = Card(3750); y = c.head('United States, children 3 to 17', ["Girls’ reported autism diagnoses", 'nearly tripled, 1.2% to 3.4%'], ASKED)
    top, base = y + 300, 2920; w = 560; s = (base - top) / 7.4
    for x, sex, name in ((L + 20, 'girl', 'Girls'), (R - 20 - 2 * w - 50, 'boy', 'Boys')):
        for i, yr in enumerate((2016, 2025)):
            v = share(yr, sex); a = x + i * (w + 50); col = (ACCT if sex == 'girl' else INK2) if i else (BAR if sex == 'girl' else GREY); c.d.rectangle([a, base - v * s, a + w, base], fill=col)
            c.t(a + w / 2, base - v * s - 35, f'{v:.1f}%', 190, INK if not i else col, 700, 'ms'); c.t(a + w / 2, base + 35, str(yr), 84, INK if i else MUTE, 700 if i else 400, 'ma')
        c.t(x + w + 25, base + 145, name, 120, INK, 700, 'ma')
    c.d.rectangle([L, base, R, base + 4], fill=GREY)
    c.foot(3240, ["Parents’ answers in a yearly sample survey, not medical records. Counts Asperger’s.", 'Boys are still reported more than twice as often. No cause is measured.', "Source: Census Bureau, National Survey of Children’s Health, 2016 and 2025."]); c.save('CARD_2.png')
card1(); card2()
