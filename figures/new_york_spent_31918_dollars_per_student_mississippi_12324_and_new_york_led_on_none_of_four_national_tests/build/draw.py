#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, TESTS, STATES, MONEY, MATH4, CODE, NY, MS, total
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, SOFT, GREY = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#f1dcd2', '#bdb7aa'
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
    c = Card(3750); y = c.head('Public schools, 2023-24 school year', ['New York spent the most', 'per student. Mississippi kept up.'], ['Spending per student, fiscal 2024']) + 20
    for n, v, e in (('New York', NY, True), ('Mississippi', MS, False)):
        x = L + v / NY * (R - L); c.d.rectangle([L, y, x, y + 330], fill=INK2 if e else ACCT)
        c.t(L + 50, y + 165, n, 110, PAPER, 700, 'lm')
        if e: c.t(x - 45, y + 165, f'${v:,.0f}', 250, PAPER, 700, 'rm')
        else: c.t(x + 45, y + 165, f'${v:,.0f}', 250, ACCT, 700, 'lm')
        y += 370
    y += 70; c.d.rectangle([L, y, R, y + 3], fill=LINE); y += 50
    c.t(L, y, 'Average scores on the four national tests of 2024', 92, INK, 700); y += 150
    gap = 50; w = (R - L - 3 * gap) / 4
    for i, t in enumerate(TESTS):
        a, b, v = total(t); x = L + i * (w + gap); up = v == 'HIGHER'; g, s = t.rsplit(' ', 1)
        c.d.rectangle([x, y, x + w, y + 1010], fill=SOFT if up else '#f1eee5'); m = x + w / 2
        c.t(m, y + 40, g.capitalize(), 84, INK2, 600, 'ma'); c.t(m, y + 135, s, 96, INK, 700, 'ma')
        c.t(m, y + 285, 'Mississippi', 80, INK2, 600, 'ma'); c.t(m, y + 375, f'{a:.0f}', 210, ACCT, 700, 'ma')
        c.t(m, y + 610, 'New York', 80, INK2, 600, 'ma'); c.t(m, y + 700, f'{b:.0f}', 210, INK, 700, 'ma')
        y2 = y + 1010; c.d.rectangle([x, y2, x + w, y2 + 170], fill=ACCT if up else INK2); c.t(m, y2 + 85, v, 116, PAPER, 700, 'mm')
    y += 1215
    c.t(L, y, "Bottom row: Mississippi against New York, by the government's own test.", 76, INK2, 600); y += 130
    c.foot(y, ['All students in public schools, scale 0 to 500. EQUAL: the gap is too small to count.', 'Day-to-day spending, without buildings. Prices differ between the states.', 'Sources: U.S. Census Bureau; National Center for Education Statistics (NAEP).']); c.save('CARD.png')
def card2():
    c = Card(3750); c.head('All 50 states, 2023-24 school year', ["States that spent more didn't score", 'higher in fourth grade math'], ['Each state: spending per student and average score, 2024'])
    x0, x1, y0, y1 = 330, 2820, 3210, 950; lo, hi = 222, 248; X = lambda v: x0 + (v - 6000) / 27000 * (x1 - x0); Y = lambda s: y0 - (s - lo) / (hi - lo) * (y0 - y1)
    for s in (230, 240): c.d.rectangle([L, Y(s) - 2, x1 + 45, Y(s) + 1], fill=LINE); c.t(x1 + 45, Y(s) - 18, str(s), 80, MUTE, 400, 'rs')
    c.d.rectangle([L, y0 - 2, x1 + 45, y0 + 1], fill=LINE)
    for v in (10000, 15000, 20000, 25000, 30000): c.t(X(v), y0 + 35, f'${v:,}', 80, MUTE, 400, 'ma')
    c.t(L, y1 - 30, 'Average score. Shown: 222 to 248 of a scale of 0 to 500.', 74, MUTE, 400, 'ls')
    c.t(L, y0 - 30, 'Spending per student, fiscal 2024. The axis starts at $6,000.', 74, MUTE, 400, 'ls')
    hero = ('New York', 'Mississippi'); P = {s: (X(MONEY[s]), Y(MATH4[s])) for s in STATES}; rad = lambda s: 36 if s in hero else 20
    boxes = [(x - rad(s), y - rad(s), x + rad(s), y + rad(s)) for s, (x, y) in P.items()]
    for s, (x, y) in sorted(P.items(), key=lambda p: p[0] not in hero): c.d.ellipse([x - rad(s), y - rad(s), x + rad(s), y + rad(s)], fill=ACCT if s == 'Mississippi' else INK if s == 'New York' else '#8f897c')
    hit = lambda a, b: a[0] < b[2] and b[0] < a[2] and a[1] < b[3] and b[1] < a[3]
    def size(txt, z, wt): l, t, r, b = c.d.textbbox((0, 0), txt, font=font('i', z, wt), anchor='lt'); return r - l, b - t
    for s, dx, dy, col in (('New York', -430, 75, INK), ('Mississippi', -650, -50, ACCT)):
        w, h = size(s, 112, 700); x, y = P[s][0] + dx, P[s][1] + dy; c.d.text((x, y), s, font=font('i', 112, 700), fill=col, anchor='lt'); boxes.append((x, y, x + w, y + h))
    SZ = {s: size(CODE[s], 74, 600) for s in STATES}
    def spots(s):
        (x, y), (w, h) = P[s], SZ[s]
        for g in range(30, 480, 12):
            for k in range(24):
                u, v = math.cos(k * math.pi / 12), math.sin(k * math.pi / 12); m = min(w / 2 / abs(u) if abs(u) > 1e-9 else 1e9, h / 2 / abs(v) if abs(v) > 1e-9 else 1e9)
                qx, qy = x + u * (g + m) - w / 2, y + v * (g + m) - h / 2; yield g, (qx, qy, qx + w, qy + h), (x + u * g, y + v * g)
    def lay(order):
        text, lines, out, cost = list(boxes), [], [], 0
        for s in order:
            x, y = P[s]
            for g, q, e in spots(s):
                if q[2] > x1 + 90 or any(hit((q[0] - 9, q[1] - 9, q[2] + 9, q[3] + 9), z) for z in text + lines): continue
                way = [(x + (e[0] - x) * i / 30, y + (e[1] - y) * i / 30) for i in range(31)] if g > 42 else []
                way = [p for p in way if math.dist(p, (x, y)) > 34]
                if any(z[0] - 7 < a < z[2] + 7 and z[1] - 7 < b < z[3] + 7 for z in text + lines for a, b in way): continue
                text.append(q); lines += [(a - 3, b - 3, a + 3, b + 3) for a, b in way]; out.append((s, q, e if way else None)); cost += g; break
            else: return None
        return cost, out
    rnd = random.Random(1); near = lambda s: -sum(math.dist(P[s], p) < 220 for p in P.values()); best = None
    for i in range(150):
        o = sorted((s for s in STATES if s not in hero), key=lambda s: near(s) + rnd.uniform(0, 6 if i else 0)); got = lay(o)
        if got and (best is None or got[0] < best[0]): best = got
    for s, q, e in best[1]:
        if e: c.d.line([P[s], e], fill='#8f897c', width=6)
        c.d.text(q[:2], CODE[s], font=font('i', 74, 600), fill=INK2, anchor='lt')
    c.foot(3350, ['Fourth graders in public schools. Day-to-day spending, without buildings.', 'No cause is shown. Small gaps between two scores can be chance.', 'Sources: U.S. Census Bureau; National Center for Education Statistics (NAEP).']); c.save('CARD_2.png')
card1(); card2()
