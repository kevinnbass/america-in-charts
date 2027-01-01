#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/passages.tsv (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, words, rule, cost, deductible
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, SOFT, GREY, YEL = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#f1dcd2', '#bdb7aa', '#ffe27a'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s, h=3750): s.i = Image.new('RGB', (W, h), PAPER); s.d = ImageDraw.Draw(s.i); s.h = h
    def t(s, x, y, txt, size, col=INK, wt=400, a='la', k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col, anchor=a); b = s.d.textbbox((x, y), txt, font=f, anchor=a); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= s.h, ('runs out', txt, b); return b
    def head(s, kick, title, sub):
        s.t(L, 95, kick.upper(), 72, MUTE, 600); s.d.rectangle([L, 205, R, 208], fill=LINE); y = 255; z = 260
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in title) > R - L: z -= 2
        for l in title: s.t(L, y, l, z, INK, 650, k='n'); y += int(z * 1.05)
        y += 30
        for l in sub: s.t(L, y, l, 84, INK2); y += 108
        return y
    def marked(s, x0, x1, y, text, marks, size):
        """the passage word for word, the words of marks on yellow"""
        hot = [any(text.find(m) <= p < text.find(m) + len(m) for m in marks) for p in range(len(text))]; f = font('n', size, 500); g = font('n', size, 700); sp = s.d.textlength(' ', font=f); x = x0; p = 0; lines = [[]]
        for w in text.split(' '):
            h = hot[p + (w[0] == '"')]; p += len(w) + 1; n = s.d.textlength(w, font=g if h else f)
            if x + n > x1: lines.append([]); x = x0
            lines[-1].append((x, w, n, h)); x += n + sp
        for l in lines:
            for j, (x, w, n, h) in enumerate(l):
                if h: s.d.rectangle([x - 8, y - size * .05, x + n + (sp + 1 if j + 1 < len(l) and l[j + 1][3] else 8), y + size * 1.05], fill=YEL)
            for x, w, n, h in l: s.d.text((x, y), w, font=g if h else f, fill=INK)
            y += int(size * 1.28)
        return y
    def foot(s, y, src):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 40
        for l in src: s.t(L, y, l, 70, MUTE); y += 90
        s.i = s.i.crop((0, 0, W, y + 40)); s.h = y + 40
    def save(s, n): assert s.h <= 1.25 * W, s.h; s.i.save(f'{ROOT}/{n}', optimize=True); print(n, s.i.size)
def card1():
    need, zero = rule(); c = Card(); y = c.head('Original Medicare, 2027', ['Medicare can count five', 'hospital nights as zero'], [f'Before it pays for skilled care in a nursing home, it usually', f'asks for {need} days in a row as an admitted hospital patient']) + 95
    split = 1930; top = y; c.t(L + 75, y, "In Medicare's words:", 88, INK2); y += 150
    y = c.marked(L + 75, split, y, '"' + words('observation_zero') + '"', ['under observation', "doesn't count", "even if you're there overnight."], 130); c.d.rectangle([L, top + 8, L + 16, y - 20], fill=ACC)
    mid = (split + 60 + R) / 2; m = (top + y) / 2; c.t(mid, m + 190, str(zero), 900, ACCT, 700, 'ms')
    for j, (l, b) in enumerate(((f'of the {need} days', 1), ('after 5 nights', 0), ('under observation', 0))): c.t(mid, m + 340 + 108 * j, l, 92, INK if b else INK2, 700 if b else 500, 'ms')
    c.foot(y + 90, ['Five nights is an example: the rule takes in all time under observation. Private', 'Medicare Advantage plans and some doctor groups can drop the 3 days.', 'Source: Medicare.gov, "Skilled nursing facility care", January 1, 2027.']); c.save('CARD.png')
def card2():
    (a, b, _, p), (d, e, _, q), (g, *_) = cost(); c = Card(); c.head('Original Medicare, 2027', [f'Nursing home day {b}: ${p}.', f'Day {d}: ${q}. Day {g}: everything.'], ['What you pay a day for skilled care in a nursing home, when', f'your hospital days count and the ${deductible()[1]:,} deductible is paid'])
    x0, x1, y0, y1 = 330, 2810, 2880, 1180; last = 120; X = lambda v: x0 + (v - 1) * (x1 - x0) / last; Y = lambda v: y0 - v * (y0 - y1) / 300
    for v in (0, 100, 200): c.d.rectangle([x0, Y(v) - 2, x1, Y(v) + 1], fill=LINE); c.t(x0 - 30, Y(v), f'${v}', 78, MUTE, 400, 'rm')
    c.d.rectangle([X(d), Y(q), X(g), y0], fill=SOFT); c.d.polygon([(X(g), y0), (X(g), y1 + 60), ((X(g) + x1) / 2, y1 - 110), (x1, y1 + 60), (x1, y0)], fill=ACCT)
    c.d.line([(X(a), y0), (X(d), y0), (X(d), Y(q)), (X(g), Y(q))], fill=ACC, width=24, joint='curve')
    c.t((X(a) + X(d)) / 2 + 10, y0 - 200, f'${p}', 210, INK, 700, 'ms'); c.t((X(a) + X(d)) / 2 + 10, y0 - 95, 'a day', 88, INK2, 600, 'ms')
    c.t((X(d) + X(g)) / 2, Y(q / 2) + 40, f'${q}', 330, ACCT, 700, 'ms'); c.t((X(d) + X(g)) / 2, Y(q / 2) + 160, 'a day', 100, INK2, 600, 'ms')
    u = (X(g) + x1) / 2
    for j, l in enumerate(('You', 'pay', 'all', 'costs')): c.t(u, (y0 + y1) / 2 - 150 + 120 * j, l, 104, PAPER, 700, 'ms')
    for v, l in ((a, 'Day 1'), (d, f'Day {d}'), (g, f'Day {g}')): c.t(X(v), y0 + 35, l, 84, INK, 700, 'ma')
    c.foot(3060, [f'Days 1 to {e} are per benefit period, if you need daily skilled care.', f'From day {g} the page names no amount, and the arrow stands for none.', 'Source: Medicare.gov, "Skilled nursing facility care", January 1, 2027.']); c.save('CARD_2.png')
card1(); card2()
