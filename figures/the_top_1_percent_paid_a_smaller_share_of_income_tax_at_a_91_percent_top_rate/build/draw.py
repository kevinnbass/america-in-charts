#!/usr/bin/env python3
"""Draws CARD.png and SPARE.png from tables/1_who_paid_the_income_tax_1944_2023.tsv (needs Pillow): python3 build/draw.py"""
import csv, os, sys
from PIL import Image, ImageDraw, ImageFont
sys.dont_write_bytecode = True
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = {int(r['tax_year']): r for r in csv.DictReader(open(f'{ROOT}/tables/1_who_paid_the_income_tax_1944_2023.tsv', encoding='utf-8'), delimiter='\t')}
V = lambda y, k: float(D[y][k]); TAX, INC, LOW = 'top_1_percent_share_of_income_tax', 'top_1_percent_share_of_income', 'lower_half_share_of_income_tax'
PAPER, INK, INK2, MUTE, LINE, PANEL, ACC, BLUE, TEAL = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#eeebe2', '#c96442', '#275a82', '#31736b'
W, H, L, R = 3000, 3600, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size)
    f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f

def draw(out, kicker, title, sub, lines, ymax, grid, marks, bold, foot):
    im = Image.new('RGB', (W, H), PAPER); d = ImageDraw.Draw(im)
    def t(x, y, s, size, col=INK, wt=400, a='la', k='i'):
        f = font(k, size, wt); b = d.textbbox((x, y), s, font=f, anchor=a); assert b[0] >= L - 6 and b[2] <= R + 2 and b[3] <= H - 60, ('past the margin', s, b); d.text((x, y), s, font=f, fill=col, anchor=a); return b
    x = L
    for ch in kicker: d.text((x, 105), ch, font=font('i', 72, 600), fill=MUTE); x += d.textlength(ch, font=font('i', 72, 600)) + 8
    d.rectangle([L, 218, R, 221], fill=LINE); z = 230
    while max(d.textlength(s, font=font('n', z, 650)) for s in title) > R - L - 20: z -= 2
    for k, s in enumerate(title): t(L, 275 + k * int(z * 1.07), s, z, wt=650, k='n')
    y = 275 + 2 * int(z * 1.07) + 45; t(L, y, sub, 90, INK2)
    X0, X1, Y1, Y0 = 330, 2190, y + 390, 2700; X = lambda q: X0 + (q - 1944) * (X1 - X0) / 79; Y = lambda p: Y0 - p * (Y0 - Y1) / ymax
    for a, b, big, small in ((1944, 1963.5, '82-94%', 'top rate'), (1963.5, 1981.5, '69-77%', ''), (1981.5, 2023, '28-50%', '')):      # the years of the high rates stand on a panel
        if big != '69-77%': d.rectangle([X(a), y + 140, X(b), Y0], fill=PANEL)
        m = (X(a) + X(b)) / 2; t(m, y + 160, 'Top tax rate' if a != 1963.5 else 'Top rate', 72, INK2, 500, 'ma'); t(m, y + 240, big, 92, INK, 700, 'ma')
    for p in grid:
        d.rectangle([X0, Y(p) - 2, X1, Y(p) + 1], fill=LINE if p else MUTE); t(X0 - 28, Y(p), f'{p}%', 76, MUTE, a='rm')
    for q in (1944, 1963, 1981, 2000, 2023): b = q in (1963, 2023); t(X(q), Y0 + 42, str(q), 80, INK if b else MUTE, 700 if b else 400, 'ma')
    d.rectangle([X(1963) - 2, Y(31.5), X(1963) + 1, Y0], fill=MUTE); t(X(1963) + 24, Y(31.6), '1963, at 91%', 88, INK, 700)
    t(X(1963) + 24, Y(29.1), f'{V(1963, TAX):.0f}%', 150, ACC, 750)
    for k, col, name, dy in lines:
        p = [(X(q), Y(V(q, k))) for q in sorted(D)]; d.line(p, fill=col, width=20, joint='curve')
        for u, v in p: d.ellipse([u - 9, v - 9, u + 9, v + 9], fill=col)
        e = X1, Y(V(2023, k)); d.ellipse([e[0] - 27, e[1] - 27, e[0] + 27, e[1] + 27], fill=col)
        t(X1 + 60, e[1] + dy, f'{V(2023, k):.0f}%', 190, col, 750, 'lm')
        if k == TAX: t(X1 + 60, e[1] + dy - 165, '2023, at 37%', 88, INK, 700, 'lm')
        for j, s in enumerate(name): t(X1 + 60, e[1] + dy + 140 + j * 92, s, 80, col, 600, 'lm')
    for q, k, col, dx, dy, size, s in marks:
        e = X(q), Y(V(q, k)); d.ellipse([e[0] - 27, e[1] - 27, e[0] + 27, e[1] + 27], fill=col); t(e[0] + dx, e[1] + dy, s, size, col, 700, 'mm')
    d.rectangle([L, 2835, R, 2838], fill=LINE); y = 2872
    for s in bold: y = t(L, y, s, 84, wt=600)[3] + 24
    y += 8
    for s in foot: y = t(L, y, s, 70, MUTE)[3] + 18
    im = im.crop((0, 0, W, min(H, int(y) + 70))); assert im.size[1] <= 1.2 * W; im.save(os.path.join(ROOT, out), optimize=True); print(out, im.size, 'title', z); return im

F = ['Federal individual income tax plus self-employment tax in 1951-53.', 'Annual estimates through 1985 from IRS income groups, then IRS shares.', 'Joint splitting began in 1948. From 2001, loss returns in, dependents out.',
     'Source: IRS, Statistics of Income, 1944 to 2023; Historical Table 23.']
c = draw('CARD.png', 'WHO PAYS THE U.S. INCOME TAX, 1944 TO 2023', ['The top 1% paid a smaller', 'share of income tax at 91%'], 'The top 1% of tax returns by adjusted gross income (AGI)',
    [(TAX, ACC, ['of individual', 'income tax'], -30), (INC, BLUE, ['of total AGI'], 0)], 50, (0, 10, 20, 30, 40, 50),
    [(1963, TAX, ACC, 0, 0, 130, ''), (1963, INC, BLUE, 130, 95, 140, f'{V(1963, INC):.0f}%'), (1946, TAX, ACC, 245, -78, 84, f'{V(1946, TAX):.0f}% in 1946')],
    ['1963, top rate 91%: 20% of the tax, 8% of total AGI.', '2023, top rate 37%: 38% of the tax, 21% of total AGI.'], F)
s = draw('SPARE.png', 'WHO PAYS THE U.S. INCOME TAX, 1944 TO 2023', ['The lower half paid more of', 'the income tax at 91%'], 'Share of individual income tax, by adjusted gross income (AGI)',
    [(TAX, ACC, ['top 1%'], -30), (LOW, TEAL, ['lower half'], -75)], 50, (0, 10, 20, 30, 40, 50),
    [(1963, TAX, ACC, 0, 0, 130, ''), (1963, LOW, TEAL, 160, 150, 130, f'{V(1963, LOW):.0f}%'), (1946, TAX, ACC, 245, -78, 84, f'{V(1946, TAX):.0f}% in 1946')],
    ['1963: the top 1% had 8% of total AGI, the lower half 20%.', '2023: the top 1% had 21% of total AGI, the lower half 12%.'], F)
for n in (390, 430, 1000): c.resize((n, round(c.size[1] * n / W)), Image.LANCZOS).save(f'{ROOT}/preview{n}.png', optimize=True)
