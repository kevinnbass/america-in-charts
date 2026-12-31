#!/usr/bin/env python3
"""Draws the card from tables/1_tests.tsv (needs Pillow): python3 build/draw.py CARD.png        rows by kind of text
                                                        python3 build/draw.py --years FILE.png  rows by year"""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import count
from PIL import Image, ImageDraw, ImageFont

PAPER, INK, INK2, MUTE, LINE, PANEL = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#eeebe2'
ACC, ACCT, BLUE = '#c96442', '#9a3e20', '#275a82'
W, L, R, H = 3000, 135, 2865, 4200
years = '--years' in sys.argv
out = [a for a in sys.argv[1:] if not a.startswith('--')][0]
im = Image.new('RGB', (W, H), PAPER); d = ImageDraw.Draw(im)


def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(count.ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size)
    f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt])
    return f


def t(x, y, s, size, col=INK, wt=400, anchor='la', kind='i', back=False):
    assert size >= 70, s
    f = font(kind, size, wt); b = d.textbbox((x, y), s, font=f, anchor=anchor)
    assert b[0] >= L - 12 and b[2] <= R + 12, (s, b)
    if back:
        d.rectangle([b[0] - 14, b[1] - 10, b[2] + 14, b[3] + 10], fill=PAPER)
    d.text((x, y), s, font=f, fill=col, anchor=anchor)
    return b


tests = count.rows(count.T1)
for q in tests:
    q['s'] = float(count.share(q['what_the_paper_gives']))
c = {r[0]: r for r in count.counts(tests)}
a = c['all tests']; mid = float(count.middle(tests)); said = count.shown(count.middle(tests), 0)

x = L
for ch in 'BLIND TESTS, 2022 TO 2026':
    d.text((x, 122), ch, font=font('i', 72, 600), fill=MUTE); x += font('i', 72, 600).getlength(ch) + 8
d.rectangle([L, 218, R, 221], fill=LINE)
size, lines = 236, ['AI or human? Middle score:', f'{said}%. A coin gets 50%.']
while max(font('n', size, 650).getlength(s) for s in lines) > R - L:
    size -= 2
y = 268
for s in lines:
    t(L, y, s, size, wt=650, kind='n'); y += round(size * 1.04)
y += 40
t(L, y, f'One dot is one published test, {a[1]} in all.', 88, INK2); y += 190

X0, X1, lo, hi = 860, 2760, 36, 100
px = lambda v: X0 + (v - lo) / (hi - lo) * (X1 - X0)
if years:
    groups = [('2022-23', lambda q: q['year'] in ('2022', '2023'))] + [(str(n), lambda q, n=str(n): q['year'] == n) for n in (2024, 2025, 2026)]
else:
    order = sorted(dict.fromkeys(q['kind'] for q in tests), key=lambda k: count.middle([q for q in tests if q['kind'] == k]))
    groups = [(k, lambda q, k=k: q['kind'] == k) for k in order]
rad, gap = 30, 5
top = y + 120
# rows
yy, rows_ = top + 40, []
for name, f in groups:
    v = sorted((q['s'] for q in tests if f(q)), key=lambda s: abs(s - 50))
    put = []
    for s in v:
        k = 0
        while True:
            dy = (k + 1) // 2 * (rad * 2 + gap) * (1 if k % 2 else -1) if k else 0
            if all((px(s) - p[0]) ** 2 + (dy - p[1]) ** 2 >= (2 * rad + gap - 2) ** 2 for p in put):
                break
            k += 1
        put.append((px(s), dy, s))
    half = max(abs(p[1]) for p in put) + rad
    h = max(2 * half + 54, 262)
    rows_.append((name, len(v), put, yy, h)); yy += h
bottom = yy + 10
for i, (_, _, _, y0, h) in enumerate(rows_):
    if i % 2 == 0:
        d.rectangle([L, y0, R, y0 + h], fill='#f3f0e8')
for v in (60, 70, 80, 90, 100, 40):
    d.line([(px(v), top + 40), (px(v), bottom)], fill=LINE, width=4)
    t(px(v), bottom + 24, f'{v}%', 74, MUTE, anchor='ma')
yk = top - 20
while yk < bottom:
    d.line([(px(50), yk), (px(50), min(yk + 34, bottom))], fill=INK, width=10); yk += 54
d.line([(px(mid), top - 20), (px(mid), bottom)], fill=BLUE, width=10)
t(px(50) - 22, top - 118, 'A coin: 50%', 92, INK, 700, anchor='ra')
t(px(mid) + 22, top - 118, f'Middle score: {said}%', 92, BLUE, 700)
for name, n, put, y0, h in rows_:
    cy = y0 + h / 2
    two = [name]
    ty = cy - (len(two) * 92 + 84) / 2
    for s in two:
        t(L + 28, ty, s, 80, INK, 650); ty += 92
    t(L + 28, ty + 2, f'{n} tests', 72, MUTE)
    for x, dy, s in put:
        col = ACC if s < 50 else BLUE if s > 50 else MUTE
        d.ellipse([x - rad, cy + dy - rad, x + rad, cy + dy + rad], fill=col, outline=PAPER, width=4)
y = bottom + 150
t(L, y, f'{a[3]} tests: worse than a coin.', 92, ACCT, 700)
t(R, y, f'{a[6]} tests: 70% or better.', 92, BLUE, 700, anchor='ra'); y += 150
d.rectangle([L, y, R, y + 3], fill=LINE); y += 34
for s in ('Right = a correct guess, as each paper counts it. Letters = applications, refusals.',
          'Who read: adults, students, teachers, doctors, reviewers. Pairs or single texts.',
          f'Sources and calculations for all {a[1]} papers are on the page.'):
    t(L, y, s, 71, MUTE); y += 94
im = im.crop((0, 0, W, y + 60))
assert im.height <= 1.2 * W, im.height
im.save(out)
print(out, im.size)
