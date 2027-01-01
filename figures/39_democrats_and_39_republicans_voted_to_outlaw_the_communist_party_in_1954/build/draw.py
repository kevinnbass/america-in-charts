#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, senate, read
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, BLUE, RED, GREY = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#2456a6', '#b8322a', '#77736a'
RUST, ORANGE, PALE = '#983c1e', '#c96442', '#e9b8a5'
TINT = {BLUE: '#e6ecf6', RED: '#f8e6e3'}
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s, h=3900): s.i = Image.new('RGB', (W, h), PAPER); s.d = ImageDraw.Draw(s.i); s.h = h
    def w(s, txt, size, wt=400, k='i'): return s.d.textlength(txt, font=font(k, size, wt))
    def t(s, x, y, txt, size, col=INK, wt=400, a='la', k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col, anchor=a); b = s.d.textbbox((x, y), txt, font=f, anchor=a); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= s.h, ('runs out', txt, b); return b
    def head(s, title, sub):
        y, z = 90, 262
        while max(s.w(l, z, 650, 'n') for l in title) > R - L: z -= 2
        for l in title: s.t(L, y, l, z, INK, 650, k='n'); y += int(z * 1.03)
        y += 42
        for l in sub: s.t(L, y, l, 84, INK2); y += 108
        return y
    def foot(s, y, src):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 36
        for l in src: s.t(L, y, l, 66, MUTE); y += 84
        s.i = s.i.crop((0, 0, W, y + 36)); s.h = y + 36
    def save(s, n): assert s.h <= 1.25 * W, s.h; s.i.save(f'{ROOT}/{n}', optimize=True); print(n, s.i.size)
BIG = {'Kennedy': 'Kennedy', 'Johnson, Tex.': 'L. Johnson', 'Gore': 'Gore Sr.', 'Goldwater': 'Goldwater', 'Bush': 'Bush', 'Dirksen': 'Dirksen'}
SMALL = {'Johnson, Colo.': 'E. Johnson', 'Johnston, S. C.': 'Johnston', 'Smith, Maine': 'Smith (Me.)'}
def card1():
    rows = senate(); c = Card(); y = c.head(['Both parties outlawed the', 'Communist Party, 79 to 0'], ['The Senate\'s final vote on the Communist Control Act, August 19, 1954']) + 40
    gap = 50; half = (R - L - gap) // 2; col = (half - 40) // 3; h = 1650
    for j, (p, name, k) in enumerate((('D', 'Democrats', BLUE), ('R', 'Republicans', RED))):
        x = L + j * (half + gap); n = [r[0] for r in rows if r[3] == p and r[4] == 'yes']
        c.d.rounded_rectangle([x, y, x + half, y + h], 24, fill=TINT[k])
        c.t(x + 36, y + 400, str(len(n)), 470, k, 800, 'ls'); c.t(x + 44, y + 520, name + ' for it', 92, INK, 700, 'ls')
        order = [q for q in BIG if q in n] + [q for q in n if q not in BIG]
        for i, q in enumerate(order):
            cx, cy = x + 62 + i % 3 * col, y + 610 + i // 3 * 78; b = q in BIG; r = 26 if b else 21
            c.d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=k); c.t(cx + 38, cy, BIG.get(q, SMALL.get(q, q)), 52, INK if b else INK2, 800 if b else 500, 'lm')
    y += h + 34; h = 330; c.d.rounded_rectangle([L, y, R, y + h], 24, fill='#eeece5')
    b = c.t(L + 36, y + 262, '0', 300, INK, 800, 'ls'); c.t(b[2] + 44, y + 262, 'against', 130, INK, 700, 'ls')
    c.t(R - 50, y + 150, 'and one independent for it:', 72, INK2, 500, 'rs'); c.t(R - 50, y + 250, 'Morse of Oregon', 72, INK2, 700, 'rs')
    c.foot(y + h + 50, ['17 senators didn\'t vote, Joe McCarthy among them; 16 of the 17 were announced as', 'for it. The House passed it the same day, 265 to 2. Counted by party from the', 'Congressional Record, August 19, 1954, page 15121.']); c.save('CARD.png')
def card2():
    q = {r['what']: (float(r['from']), float(r['to'])) for r in read('on_one_calendar.tsv')}
    c = Card(); y = c.head(['Moscow sent cash, and Cuba had', 'three agents in the U.S. government'], []) + 30
    X = lambda v: L + (v - 1950) / 77 * (R - L); top = y
    def bar(a, b, col, y, h=190): c.d.rectangle([X(a), y, X(b), y + h], fill=col)
    def name(y, a, b): c.t(L, y, a, 92, INK, 750); c.t(L, y + 116, b, 70, INK2)
    name(y, 'Moscow\'s cash for the American Communist Party', 'over $140 million in dollars of 2026, counted by the FBI'); y += 225
    a, b = q["Moscow's cash, with dated counts"], q["Moscow's cash, no dated counts"]; bar(*b, PALE, y); bar(*a, ORANGE, y)
    c.t(X(a[0]) + 20, y + 95, 'from 1958', 60, PAPER, 750, 'lm'); y += 290
    for n, job, k, yr in (('Victor Manuel Rocha, agent of Cuba', 'State Department, White House council, ambassador', 'Victor Manuel Rocha, in the government as an agent', '1981 to 2002'), ('Kendall Myers, agent of Cuba', 'State Department, with a Top Secret clearance', 'Kendall Myers, in the government as an agent', '1983 to 2007'), ('Ana Montes, agent of Cuba', 'Justice Department, then the Pentagon\'s spy agency', 'Ana Montes, in the government as an agent', '1984 to 2001')):
        name(y, n, job); y += 225; f, t = q[k]; bar(f, t, RUST, y); c.t((X(f) + X(t)) / 2, y + 95, yr, 82, PAPER, 800, 'mm'); y += 290
    y += 0; c.t(L, y, 'The Communist Control Act, never repealed', 92, INK, 750); y += 125; f, t = q['Communist Control Act']; bar(f, t, INK, y); c.t(X(f) + 30, y + 95, 'law since 1954', 82, PAPER, 800, 'lm'); y += 250
    c.d.rectangle([L, y, R, y + 4], fill='#b9b4a6')
    for v in range(1950, 2021, 10): c.d.rectangle([X(v) - 2, y, X(v) + 2, y + 24], fill='#b9b4a6'); c.t(max(X(v), L + 80), y + 44, str(v), 74, INK2, 400, 'ma')
    y += 180
    c.foot(y, ['Pale bar: the source dates no sums after April 1968; the FBI\'s operation ended in 1977.', 'All three agents pleaded guilty, none of them under this Act. Sources: Klehr and', 'Haynes, 2022; Defense Department Inspector General, 2005; Justice Department,', '2009 and 2024.']); c.save('CARD_2.png')
if __name__ == '__main__': card1(); card2()
