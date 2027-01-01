#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from the table (Python 3 and Pillow)."""
import csv, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, TABLE
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, SOFT = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#f1dcd2'
W, L, R = 3000, 135, 2865
with open(f'{ROOT}/{TABLE}', encoding='utf-8') as f: T = [(int(q['about']), float(q['newcomers']), float(q['born_in_israel'])) for q in csv.DictReader(f, delimiter='\t')]
FOOT = ['All numbers are approximate, read off a graph. Children up to 2020.', 'Women who came younger were also born later. Israeli-born families', 'got smaller, too. Asked: 1,041 newcomers and 8,404 Israeli-born.', 'Source: Schifris and Okun, Demographic Research, 2024, figure 1.']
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
        for l in src: s.t(L, y, l, 72, MUTE); y += 92
        s.i = s.i.crop((0, 0, W, y + 30)); s.h = y + 30
    def save(s, n): assert s.h <= 1.25 * W, s.h; s.i.save(f'{ROOT}/{n}', optimize=True)
def card1():
    c = Card(3750); c.head('Children per woman, secular Jewish women in Israel', ['They came to Israel young', 'and almost caught up'], ['About how many children she had, by her age when she came', 'from the former Soviet Union in 1990 or 1991'])
    x0, x1, y0, y1 = 300, 2780, 3010, 1210; X = lambda a: x0 + (38 - a) * (x1 - x0) / 25; Y = lambda v: y0 - v * (y0 - y1) / 3
    for v in (0, 1, 2, 3): c.d.rectangle([x0, Y(v) - 2, x1, Y(v) + 1], fill=LINE); c.t(x0 - 55, Y(v), str(v), 84, MUTE, 400, 'rm')
    new = [(X(a), Y(n)) for a, n, h in T]; old = [(X(a), Y(h)) for a, n, h in T]
    c.d.polygon(old + new[::-1], fill=SOFT); c.d.line(old, fill=INK, width=22, joint='curve'); c.d.line(new, fill=ACC, width=26, joint='curve')
    for a, n, h in T:
        big = a in (38, 18); r = 36 if big else 14
        c.d.ellipse([X(a) - r, Y(h) - r, X(a) + r, Y(h) + r], fill=INK); c.d.ellipse([X(a) - r, Y(n) - r, X(a) + r, Y(n) + r], fill=ACCT if big else ACC)
        if big:
            left = a == 38; dx = -20 if left else 0; an = 'l' if left else 'm'
            c.t(X(a) + dx, Y(h) - 60, f'{h:.1f}', 190, INK, 700, an + 's'); c.t(X(a) + dx, Y(n) + 60, f'{n:.1f}', 190, ACCT, 700, an + 't')
    c.t(X(33.5), Y(2.53) - 70, 'Born in Israel', 92, INK, 600, 'ls'); c.t(X(33.5), Y(1.71) + 75, 'Came from the Soviet Union', 92, ACCT, 600, 'lt')
    for a in (38, 28, 18, 13): b = a in (38, 18); c.t(L if a == 38 else X(a), y0 + 35, f'Came at {a}' if a == 38 else str(a), 84, INK if b else MUTE, 700 if b else 400, 'la' if a == 38 else 'ma')
    c.foot(3190, FOOT); c.save('CARD.png')
def card2():
    c = Card(3750); y = c.head('Secular Jewish women in Israel', ['About one child behind.', 'Then almost level.'], ['About how many children per woman. Newcomers came from', 'the former Soviet Union in 1990 or 1991.']); y += 60; D = {a: (n, h) for a, n, h in T}; full = 1900; x = 840
    for a, lab in ((38, 'Came in their late thirties'), (18, 'Came in their late teens')):
        n, h = D[a]; c.t(L, y, lab, 110, INK, 700); y += 190
        for who, v, col, tc in (('Newcomers', n, ACC, ACCT), ('Born in Israel', h, INK, INK)):
            c.t(L, y + 130, who, 92, INK2, 600, 'lm'); w = full * v / 3; c.d.rectangle([x, y, x + w, y + 260], fill=col); c.t(x + w + 45, y + 130, f'{v:.1f}', 190, tc, 700, 'lm'); y += 300
        y += 110
    c.foot(int(y), FOOT); c.save('CARD_2.png')
if __name__ == '__main__': card1(); card2()
