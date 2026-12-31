#!/usr/bin/env python3
"""Draws CARD.png and the previews from tables/1_*.tsv (needs Pillow).  python3 build/card.py [SPARE.png] : with a name it draws the second form there."""
import csv, os, sys
from PIL import Image, ImageDraw, ImageFont
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PAPER, INK, INK2, MUTE, LINE, ACC, BLUE = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#275a82'
W, L, R = 3000, 135, 2865
rows = [r for r in csv.DictReader(open(f'{ROOT}/tables/1_workers_reaching_the_cap_and_pay_over_it_1937_2024.tsv', encoding='utf-8'), delimiter='\t')]
wk = {int(r['year']): 100 * int(r['workers_at_or_over_the_cap_thousands']) / int(r['workers_thousands']) if r['workers_at_or_over_the_cap_thousands'] else float(r['percent_of_workers']) for r in rows}
pay = {int(r['year']): 100 - 100 * int(r['taxed_pay_millions']) / int(r['pay_millions']) for r in rows}
TITLE = ['Workers reaching the Social Security', 'cap: 36% in 1965, 6% in 2024']
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size)
    f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s, H, kicker):
        s.H = H; s.im = Image.new('RGB', (W, H), PAPER); s.d = ImageDraw.Draw(s.im); x = L
        for ch in kicker: s.d.text((x, 105), ch, font=font('i', 72, 600), fill=MUTE); x += s.d.textlength(ch, font=font('i', 72, 600)) + 8
        assert x < R; s.d.rectangle([L, 218, R, 221], fill=LINE); z = 220
        while max(s.d.textlength(q, font=font('n', z, 650)) for q in TITLE) > R - L: z -= 2
        for k, q in enumerate(TITLE): s.t(L, 280 + k * int(z * 1.07), q, z, wt=650, k='n')
        s.y = 280 + 2 * int(z * 1.07)
    def t(s, x, y, q, size, col=INK, wt=400, a='la', k='i'):
        f = font(k, size, wt); b = s.d.textbbox((x, y), q, font=f, anchor=a); assert b[0] >= L - 6 and b[2] <= R + 2 and b[3] <= s.H - 60, ('past the margin', q, b)
        s.d.text((x, y), q, font=f, fill=col, anchor=a); return b
    def foot(s, y, bold, small):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); s.t(L, y + 42, bold, 80, wt=600)
        for k, q in enumerate(small): b = s.t(L, y + 158 + 95 * k, q, 72, MUTE)
        s.im = s.im.crop((0, 0, W, int(b[3]) + 90)); assert s.im.size[1] <= 1.2 * W, s.im.size
FOOT = ['Who: workers in jobs under Social Security, the self-employed since 1951.', 'The table skips 1938-39, 1941-44, 1946-49. From 2021 on preliminary.',
        'The cap: $4,800 a year in 1965, $168,600 in 2024.', 'Source: Social Security Administration, table 4.B1 and Fast Facts 2025.']
def card():
    c = Card(3700, 'SOCIAL SECURITY, 1937 TO 2024'); t, d = c.t, c.d
    t(L, c.y + 40, 'Workers owe no Social Security tax on pay above the cap', 88, INK2)
    X0, X1, Y1, Y0 = 330, 2150, c.y + 290, 2730; X = lambda q: X0 + (q - 1937) * (X1 - X0) / 87; Y = lambda p: Y0 - p * (Y0 - Y1) / 40
    for p in (0, 10, 20, 30, 40): d.rectangle([X0, Y(p) - 2, X1, Y(p) + 1], fill=LINE); t(X0 - 30, Y(p), f'{p}%', 78, MUTE, a='rm')
    d.rectangle([X(1965) - 2, Y(40), X(1965) + 1, Y0], fill=MUTE)
    for q in (1937, 1965, 1983, 2000, 2024): b = q in (1965, 2024); t(X(q), Y0 + 46, str(q), 80, INK if b else MUTE, 700 if b else 400, 'ma')
    for s, col in ((pay, BLUE), (wk, ACC)):
        p = [(X(q), Y(s[q])) for q in sorted(s)]; d.line(p, fill=col, width=20, joint='curve')
        for x, v in p: d.ellipse([x - 9, v - 9, x + 9, v + 9], fill=col)
        for q in (1965, 2024): d.ellipse([X(q) - 27, Y(s[q]) - 27, X(q) + 27, Y(s[q]) + 27], fill=col)
    x = X(1975.5)
    for q, col, big, low in ((wk, ACC, 'of workers', 'reached the cap'), (pay, BLUE, 'of pay', 'was over the cap')):
        v = Y(q[1965]); d.rectangle([X(1965), v - 3, x - 22, v + 3], fill=col); t(x, v - 8, f'{q[1965]:.0f}% {big}', 100, col, 700, 'lm'); t(x, v + 92, low, 76, col, 400, 'lm')
    t(X1 + 60, Y(pay[2024]) - 10, f'{pay[2024]:.0f}% of pay', 100, BLUE, 700, 'lm'); t(X1 + 60, Y(wk[2024]) - 10, f'{wk[2024]:.0f}% of workers', 88, ACC, 700, 'lm')
    c.foot(2905, 'Since 1979, pay above the cap has been the larger share.', FOOT); im = c.im
    im.save(f'{ROOT}/CARD.png', optimize=True); print('CARD.png', im.size)
    for w in (390, 430, 1000): im.resize((w, round(im.size[1] * w / W)), Image.LANCZOS).save(f'{ROOT}/preview{w}.png', optimize=True)
def spare(path):
    c = Card(3700, 'OUT OF 100 WORKERS IN SOCIAL SECURITY'); t, d = c.t, c.d
    t(L, c.y + 40, 'In color: those who reached the cap', 88, INK2); w = 800; gap = (R - L - 3 * w) / 2; top = c.y + 360
    for k, q in enumerate((1937, 1965, 2024)):
        x = L + k * (w + gap); n = round(wk[q]); t(x, top - 20, str(q), 110, wt=700, a='ls')
        for j in range(100):
            a, b = x + (j % 10) * w / 10, top + 40 + (9 - j // 10) * w / 10; d.ellipse([a + 7, b + 7, a + 73, b + 73], fill=ACC if j < n else LINE)
        t(x, top + 930, f'{n} of 100', 120, ACC, 700); t(x, top + 1090, f'{pay[q]:.0f}% of pay', 88, BLUE, 700); t(x, top + 1200, 'was over the cap', 76, INK2)
    c.foot(int(top + 1390), 'The cap touched few in 1937, a third in 1965, and few in 2024.', ['The cap: $3,000 a year in 1937, $4,800 in 1965, $168,600 in 2024.'] + FOOT[3:]); c.im.save(path, optimize=True); print(path, c.im.size)
spare(sys.argv[1]) if len(sys.argv) > 1 else card()
