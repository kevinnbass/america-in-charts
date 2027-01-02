#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, STATES, NAMES, ALL, y80, acs, jobs
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, SOFT, PALE, GREY = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#f1dcd2', '#e9b9a5', '#bdb7aa'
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
def swarm(vals, Y, mid, r):
    """places each dot at its true height and as near the middle as the dots before it allow"""
    done = {}
    for s in sorted(vals, key=lambda s: -vals[s]):
        y = Y(vals[s]); k = 0
        while True:
            dx = ((k + 1) // 2) * 8 * (1 if k % 2 else -1)
            if all((mid + dx - x) ** 2 + (y - yy) ** 2 >= (2 * r + 5) ** 2 for x, yy in done.values()): done[s] = (mid + dx, y); break
            k += 1
    return done
def card1():
    a = {s: y80(s)[0] for s in STATES}; b = {s: acs(2025, s)[0] for s in STATES}; lo, hi = min(a, key=a.get), max(b, key=b.get); c = Card(3750)
    c.head('Fifty states, men in their 30s and 40s', ['Even Utah in 2025 was less', 'married than Nevada in 1980'], ['Married men among every 100 men aged 30 to 49.', 'Each dot is one state'])
    x0, x1, y0, y1 = 290, R, 3180, 1060; Y = lambda p: y0 - p * (y0 - y1) / 90; r = 27
    for p in (0, 20, 40, 60, 80): c.d.rectangle([x0, Y(p) - 2, x1, Y(p) + 1], fill=LINE); c.t(x0 - 30, Y(p), str(p), 78, MUTE, 400, 'rm')
    for x in range(x0, x1, 44): c.d.rectangle([x, Y(a[lo]) - 4, x + 24, Y(a[lo]) + 3], fill=INK)
    m1, m2 = 930, 2230
    for v, mid, col, key, kc in ((a, m1, GREY, lo, INK), (b, m2, PALE, hi, ACCT)):
        pos = swarm(v, Y, mid, r)
        for s, (x, y) in pos.items():
            q = r + 15 if s == key else r; c.d.ellipse([x - q - 4, y - q - 4, x + q + 4, y + q + 4], fill=PAPER); c.d.ellipse([x - q, y - q, x + q, y + q], fill=kc if s == key else col)
    low = Y(min(b.values())) + 60
    c.d.rectangle([m2 - 480, low - 15, m2 + 480, low + 625], fill=PAPER); c.d.rectangle([m1 - 480, Y(a[lo]) + 60, m1 + 480, Y(a[lo]) + 700], fill=PAPER)
    c.t(m1, Y(a[lo]) + 75, NAMES[lo], 110, INK, 700, 'ma'); c.t(m1, Y(a[lo]) + 190, f'{a[lo]:.0f}', 380, INK, 700, 'ma'); c.t(m1, Y(a[lo]) + 590, 'the lowest state of 1980', 84, INK2, 400, 'ma')
    c.t(m2, low, NAMES[hi], 110, ACCT, 700, 'ma'); c.t(m2, low + 115, f'{b[hi]:.0f}', 380, ACCT, 700, 'ma'); c.t(m2, low + 515, 'the highest state of 2025', 84, INK2, 400, 'ma')
    for m, t in ((m1, '1980'), (m2, '2025')): c.t(m, y0 + 30, t, 110, INK, 700, 'ma')
    c.foot(3370, ['Without Washington, D.C. (45 in both years). Separated men don\'t count as married.', '1980: own count from the census sample. 2025: Census Bureau, table B12002.']); c.save('CARD.png')
def card2():
    j = jobs(); g = j.pop(ALL); c = Card(3750)
    c.head('62 common jobs, men in their 30s and 40s', ['One job kept its husbands:', 'the clergy'], ['Married men among every 100 men aged 30 to 49 with that job.', 'Each line is one job'])
    x0, x1, y0, y1 = 620, 2130, 3060, 1120; Y = lambda p: y0 - p * (y0 - y1) / 90
    for p in (0, 20, 40, 60, 80): c.d.rectangle([x0, Y(p) - 2, x1, Y(p) + 1], fill=LINE); c.t(x0 - 385, Y(p), str(p), 78, MUTE, 400, 'rm')
    for k, v in j.items():
        if k != 'clergy': c.d.line([(x0, Y(v[0])), (x1, Y(v[1]))], fill='#cfc9bc', width=7)
    for v, col, w, name in ((g, INK, 20, ('All men', 'with a job')), (j['clergy'], ACCT, 30, ('Clergy',))):
        c.d.line([(x0, Y(v[0])), (x1, Y(v[1]))], fill=col, width=w)
        for x, p in ((x0, v[0]), (x1, v[1])): c.d.ellipse([x - 34, Y(p) - 34, x + 34, Y(p) + 34], fill=col)
        up = -45 if col == ACCT else 75
        c.t(x0 - 60, Y(v[0]) + up, f'{v[0]:.0f}', 170, col, 700, 'rm'); c.t(x1 + 65, Y(v[1]), f'{v[1]:.0f}', 210, col, 700, 'lm')
        for i, n in enumerate(name): c.t(x1 + 365, Y(v[1]) + (i - (len(name) - 1) / 2) * 92, n, 84, col, 600, 'lm')
    for x, t in ((x0, '1980'), (x1, '2024')): c.t(x, y0 + 30, t, 110, INK, 700, 'ma')
    c.foot(3250, ['Jobs with at least 500 men in each sample. The falls for nurses, dentists and', 'architects are within the margin. Own count from Census Bureau files.']); c.save('CARD_2.png')
card1(); card2()
