#!/usr/bin/env python3
"""Draws CARD.png from tables/1_degrees_by_level_1970_2024.tsv: python3 build/draw_card.py [OUT.png] (needs Pillow)"""
import csv, os, sys
from PIL import Image, ImageDraw, ImageFont
H = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(H)
W, HT, L, R = 3000, 3110, 110, 2890
PAPER, INK, SEC, RULE, RUST = '#faf9f5', '#141413', '#4a4843', '#cfc9bb', '#9a3e20'
AHEAD, BEHIND, GRAY = '#e4dfd2', '#efc9b8', '#77736a'
def font(n, w, serif=False):
    f = ImageFont.truetype(f"{H}/fonts/{'newsreader' if serif else 'inter'}.woff2", n); f.set_variation_by_axes([w, 48] if serif else [24, w]); return f
D = {}
for r in csv.DictReader(open(ROOT + '/tables/1_degrees_by_level_1970_2024.tsv', encoding='utf-8'), delimiter='\t'):
    D.setdefault(r['level'], []).append((int(r['school_year_ending']), 100 * int(r['men']) / (int(r['men']) + int(r['women']))))
im = Image.new('RGB', (W, HT), PAPER); g = ImageDraw.Draw(im)
f = font(192, 650, True); y = 225
for line in ([('Every degree, 1970 to now:', INK)], [('men went from ', INK), ('ahead to behind', RUST)]):
    x = L
    for s, c in line: g.text((x, y), s, font=f, fill=c, anchor='ls'); x += f.getlength(s)
    y += 202
g.text((L, y - 60), 'Men’s share of the degrees that American colleges award, at each level', font=font(72, 520), fill=SEC, anchor='ls')
TOP, BOT, HI, LO = 660, 2620, 97, 25
Y = lambda v: TOP + (HI - v) / (HI - LO) * (BOT - TOP)
GAP = 70; PW = (R - L - 3 * GAP) / 4; mid = Y(50)
for i, (lv, pts) in enumerate(D.items()):
    x0 = L + i * (PW + GAP); a, b = x0 + 40, x0 + PW - 40
    X = lambda t: a + (t - 1970) / (2024 - 1970) * (b - a)
    P = [(X(t), Y(v)) for t, v in pts]
    big = []                                                      # crossings of the 50 line, so that each side gets its own tint
    for p, q in zip(P, P[1:]):
        big.append(p)
        if (p[1] - mid) * (q[1] - mid) < 0: big.append((p[0] + (mid - p[1]) / (q[1] - p[1]) * (q[0] - p[0]), mid))
    big.append(P[-1])
    for side, col in ((-1, AHEAD), (1, BEHIND)):
        s = [(px, min(py, mid) if side < 0 else max(py, mid)) for px, py in big]
        g.polygon([(s[0][0], mid)] + s + [(s[-1][0], mid)], fill=col)
for x in range(L, R, 44): g.rectangle((x, mid - 4, min(x + 26, R), mid + 4), fill=INK)
for i, (lv, pts) in enumerate(D.items()):
    x0 = L + i * (PW + GAP); a, b = x0 + 40, x0 + PW - 40
    X = lambda t: a + (t - 1970) / (2024 - 1970) * (b - a)
    P = [(X(t), Y(v)) for t, v in pts]
    g.line(P, fill=RUST, width=20, joint='curve')
    for (px, py), rad in ((P[0], 30), (P[-1], 36)): g.ellipse((px - rad, py - rad, px + rad, py + rad), fill=RUST)
    g.text((P[0][0] - 34, P[0][1] - 62), f'{pts[0][1]:.0f}%', font=font(150, 650), fill=INK, anchor='ls')
    g.text((x0 + PW, P[-1][1] + 62), f'{pts[-1][1]:.0f}%', font=font(226, 720), fill=RUST, anchor='rt')
    g.text((x0 + PW / 2, BOT + 34), lv.replace("'", '’'), font=font(94, 680), fill=INK, anchor='mt')
    g.text((a - 30, BOT - 4), '1970', font=font(62, 560), fill=GRAY, anchor='ls'); g.text((b + 30, BOT - 4), '2024', font=font(62, 560), fill=GRAY, anchor='rs')
    if i: g.line((x0 - GAP / 2, TOP + 60, x0 - GAP / 2, BOT + 120), fill=RULE, width=4)
g.text((R, mid - 34), 'half', font=font(76, 620), fill=INK, anchor='rs')
g.line((L, BOT + 176, R, BOT + 176), fill=RULE, width=4)
y = BOT + 250
for s in ('Men earn more degrees than in 1970 at every level. Women’s numbers grew much faster.',
          '1970 is the school year 1969-70, 2024 is 2023-24. Doctorates include law, medicine and dentistry.',
          'Source: National Center for Education Statistics, tables 310 and 318.10; 2023 and 2024 from its IPEDS files, our sum.'):
    g.text((L, y), s, font=font(50, 520), fill=SEC, anchor='ls'); y += 68
out = sys.argv[1] if len(sys.argv) > 1 else ROOT + '/CARD.png'
im.save(out)
for w in (390, 1000): im.resize((w, round(HT * w / W)), Image.Resampling.LANCZOS).save(os.path.join(os.path.dirname(os.path.abspath(out)), f'preview{w}.png'))
