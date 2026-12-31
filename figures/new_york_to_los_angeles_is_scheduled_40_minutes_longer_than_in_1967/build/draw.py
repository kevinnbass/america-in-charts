#!/usr/bin/env python3
"""python3 build/draw.py [FOLDER]: draws CARD.png, SPARE_1.png and the three small previews from the numbers count.py makes (needs Pillow)"""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import count
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, BLUE = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#275a82'
W, L, R, H = 3000, 135, 2865, 3600
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(count.ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size)
    f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(c, kicker, title, sub):
        c.im = Image.new('RGB', (W, H), PAPER); c.d = ImageDraw.Draw(c.im); x = L
        for ch in kicker: c.d.text((x, 105), ch, font=font('i', 72, 600), fill=MUTE); x += c.d.textlength(ch, font=font('i', 72, 600)) + 8
        assert x < R, 'kicker too long'
        c.d.rectangle([L, 218, R, 221], fill=LINE); z = 220
        while max(c.d.textlength(s, font=font('n', z, 650)) for s in title) > R - L: z -= 2
        for k, s in enumerate(title): c.t(L, 280 + k * int(z * 1.07), s, z, wt=650, k='n')
        c.y = 280 + len(title) * int(z * 1.07) + 45; c.t(L, c.y, sub, 90, INK2)
    def t(c, x, y, s, size, col=INK, wt=400, a='la', k='i'):
        f = font(k, size, wt); b = c.d.textbbox((x, y), s, font=f, anchor=a); assert b[0] >= L - 6 and b[2] <= R + 2 and b[3] <= H - 60, ('past the margin', s, b)
        c.d.text((x, y), s, font=f, fill=col, anchor=a); return b
    def dot(c, x, y, r, col): c.d.ellipse([x - r - 7, y - r - 7, x + r + 7, y + r + 7], fill=PAPER); c.d.ellipse([x - r, y - r, x + r, y + r], fill=col)
    def dash(c, p, q, col, w=9, on=26, off=22):
        n = ((q[0] - p[0]) ** 2 + (q[1] - p[1]) ** 2) ** .5; s = 0
        while s < n:
            e = min(s + on, n); f = lambda u: (p[0] + (q[0] - p[0]) * u / n, p[1] + (q[1] - p[1]) * u / n); c.d.line([f(s), f(e)], fill=col, width=w); s += on + off
    def foot(c, y, bold, lines):
        c.d.rectangle([L, y, R, y + 3], fill=LINE); b = c.t(L, y + 42, bold, 80, wt=600); y += 160
        for s in lines: b = c.t(L, y, s, 70, MUTE); y += 95
        c.im = c.im.crop((0, 0, W, int(b[3]) + 90)); assert c.im.size[1] <= 1.2 * W, c.im.size
    def save(c, p): c.im.save(p, optimize=True); print(os.path.basename(p), c.im.size)

def card(out):
    D = count.line(); m = {y: v[3] for y, v in D.items()}
    assert round(m[2026] - m[1967]) == 40
    c = Card('NONSTOP, KENNEDY TO LOS ANGELES, 1960 TO 2026', ['New York to L.A. is scheduled', '40 minutes longer than in 1967'], 'Average scheduled time from gate to gate')
    X0, X1, Y1, Y0 = 400, 2290, c.y + 250, 2640; X = lambda q: X0 + (q - 1960) * (X1 - X0) / 66; Y = lambda v: Y0 - (v - 300) * (Y0 - Y1) / 84
    for v, s in ((300, '5 h'), (330, '5 h 30'), (360, '6 h')): c.d.rectangle([X0, Y(v) - 2, X1, Y(v) + 1], fill=LINE); c.t(X0 - 30, Y(v), s, 78, MUTE, a='rm')
    c.d.rectangle([X(1973) - 2, Y(384), X(1973) + 2, Y0], fill=MUTE)
    c.t(X(1973) + 30, Y(384) - 12, '1973 rule: civil flights need FAA approval', 74, INK2, 600); c.t(X(1973) + 30, Y(384) + 80, 'to fly faster than sound over the U.S.', 74, INK2, 600)
    old = [y for y in m if y < 1988]; new = [y for y in m if y >= 1988]; P = lambda y: (X(y), Y(m[y]))
    c.d.line([P(y) for y in old], fill=ACC, width=12, joint='curve'); c.dash(P(1982), P(1988), ACC); c.d.line([P(y) for y in new], fill=ACC, width=18, joint='curve')
    for y in old: c.dot(*P(y), 17, ACC)
    for y in (1967, 2026): c.dot(*P(y), 32, INK if y == 1967 else ACC)
    x, y = P(1967); c.t(X(1973) - 34, y + 60, '5 h 25 min', 104, INK, 700, 'ra'); assert count.hm(m[1967]) == '5 h 25 min' and count.hm(m[2026]) == '6 h 06 min'
    x, y = P(2026); c.t(x + 60, y - 8, '6 h 06 min', 104, ACC, 700, 'lm'); c.t(x + 60, y + 100, 'July 2026', 80, INK2, 400, 'lm')
    for q in (1960, 1967, 1988, 2000, 2010, 2026): b = q in (1967, 2026); c.t(X(q), Y0 + 46, str(q), 80, INK if b else MUTE, 700 if b else 400, 'ma')
    c.foot(Y0 + 190, "The 1973 rule didn't make these jets slow down.",
        ['Dots: 1-2 airlines (1967: American). From 1988: all reported July flights.', 'No dots: 1964, 1966, 1969-71, 1973-75, 1977-80, 1983-87. Axis from 5 h.', 'Source: airline timetables; U.S. Bureau of Transportation Statistics from 1988.'])
    c.save(os.path.join(out, 'CARD.png'))
    for w in (390, 430, 1000): c.im.resize((w, round(c.im.size[1] * w / W)), Image.LANCZOS).save(os.path.join(out, f'preview{w}.png'), optimize=True)

MONTH = 'January February March April May June July August September October November December'.split()
def spare(out):
    want = ['1960-01-03', '1962-07-10', '1967-08-01', '1969-03-30', '1974-12-01', '1975-04-15', '1982-08-01', '1984-03-02']; Q = {p[0]: p for p in count.pairs() if p[0] in want}; assert len(Q) == len(want)
    c = Card('NONSTOP, KENNEDY TO LOS ANGELES', ['New York to L.A.: every old', "timetable beats today's"], 'Scheduled time from gate to gate, same month then and now')
    X0, X1, Y0 = 900, 2330, c.y + 370; X = lambda v: X0 + (v - 315) * (X1 - X0) / 75; st = 178
    for v, s in ((330, '5 h 30'), (360, '6 h')): c.d.rectangle([X(v) - 2, Y0 - 80, X(v) + 1, Y0 + 7 * st + 80], fill=LINE); c.t(X(v), Y0 - 95, s, 78, MUTE, a='ms')
    c.t(R, Y0 - 95, 'Longer by', 78, MUTE, a='rs')
    for i, k in enumerate(want):
        d, a, n, o, mo, v = Q[k]; y = Y0 + i * st
        c.t(L, y, f'{MONTH[int(k[5:7]) - 1]} {k[:4]}', 84, INK, 600, 'lm'); c.d.line([(X(o), y), (X(v), y)], fill='#e3b8a8', width=22); c.dot(X(o), y, 27, INK); c.dot(X(v), y, 27, ACC); c.t(R, y, f'{v - o:.0f} min', 96, ACC, 700, 'rm')
    c.foot(Y0 + 7 * st + 150, 'Black: old timetable. Orange: same month of 2026 (December: 2025).',
        ['Timetables: American; United in 1962 and 1982; all three in April 1975.', 'Orange counts all flights of the month in federal data.', 'Source: airline timetables; U.S. Bureau of Transportation Statistics. Axis from 5 h 15.'])
    c.save(os.path.join(out, 'SPARE_1.png'))
if __name__ == '__main__':
    out = sys.argv[1] if len(sys.argv) > 1 else count.ROOT; card(out); spare(out)
