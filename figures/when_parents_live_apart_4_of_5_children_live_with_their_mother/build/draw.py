#!/usr/bin/env python3
"""Draws CARD.png from tables/1_children_by_parent_1960_2026.tsv. Needs Pillow.
  python3 build/draw.py            CARD.png and the three previews
  python3 build/draw.py --lines F  the same numbers as two lines, saved as F"""
import csv, os, sys
from PIL import Image, ImageDraw, ImageFont
sys.dont_write_bytecode = True
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, BLUE = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#275a82'
W, L, R = 3000, 135, 2865
D = {int(r['year']): (int(r['with_mother_only']), int(r['with_father_only'])) for r in csv.DictReader(open(f'{ROOT}/tables/1_children_by_parent_1960_2026.tsv', encoding='utf-8'), delimiter='\t')}
mom = lambda y: 100 * D[y][0] / sum(D[y]); dad = lambda y: 100 * D[y][1] / sum(D[y])
def font(k, size, wt=400):
    f = ImageFont.truetype(f"{ROOT}/build/fonts/{'newsreader' if k == 'n' else 'inter'}.woff2", size); f.set_variation_by_axes([wt, 60] if k == 'n' else [28, wt]); return f

def draw(out, form):
    im = Image.new('RGB', (W, 3600), PAPER); d = ImageDraw.Draw(im)
    def t(x, y, s, size, col=INK, wt=400, a='la', k='i'):
        f = font(k, size, wt); b = d.textbbox((x, y), s, font=f, anchor=a); assert b[0] >= L - 8 and b[2] <= R + 4, ('past the margin', s, b); d.text((x, y), s, font=f, fill=col, anchor=a); return b
    x = L
    for c in 'CHILDREN WITH ONE PARENT AT HOME, 1960 TO 2026': d.text((x, 105), c, font=font('i', 72, 600), fill=MUTE); x += d.textlength(c, font=font('i', 72, 600)) + 8
    d.rectangle([L, 218, R, 221], fill=LINE)
    title = ['When parents live apart,', '4 of 5 children live with Mom']; z = 230
    while max(d.textlength(s, font=font('n', z, 650)) for s in title) > R - L: z -= 2
    for i, s in enumerate(title): t(L, 280 + i * int(z * 1.07), s, z, wt=650, k='n')
    y = 280 + 2 * int(z * 1.07) + 45; t(L, y, 'Which parent the children live with, in percent', 90, INK2)
    X0, X1, Y1, Y0 = 385, 2165, y + 230, 2800; X = lambda q: X0 + (q - 1960) * (X1 - X0) / 66; Y = lambda p: Y0 - p * (Y0 - Y1) / 100
    ys = sorted(D); last = 2026; w0 = 1970
    if form == 'area':
        d.rectangle([X0, Y(100), X1, Y0], fill=LINE)
        d.polygon([(X0, Y0)] + [(X(q), Y(dad(q))) for q in ys] + [(X1, Y0)], fill=ACC)
        for p in (0, 50, 100): t(X0 - 30, Y(p), f'{p}%', 78, MUTE, a='rm')
        q = X0
        while q < X1: d.rectangle([q, Y(50) - 2, min(q + 34, X1), Y(50) + 2], fill=MUTE); q += 58
        d.rectangle([X(w0) - 3, Y(100), X(w0) + 2, Y0], fill=INK2)
        t(X(w0) + 38, Y(93), '1970', 92, wt=700, a='lm'); t(X(w0) + 38, Y(93) + 125, f'{mom(w0):.0f}% with Mom', 92, INK, 700, 'lm')
        t(X(w0) + 38, Y(dad(w0)) - 190, f'{dad(w0):.0f}% with Dad', 92, ACCT, 700, 'lm')
        t(X1 + 50, Y(93), '2026', 92, wt=700, a='lm')
        t(X1 + 50, Y(60), f'{mom(last):.0f}%', 230, INK, 700, 'lm'); t(X1 + 50, Y(60) + 170, 'with Mom', 110, INK, 600, 'lm')
        t(X1 + 50, Y(dad(last)) + 40, f'{dad(last):.0f}%', 230, ACCT, 700, 'lm'); t(X1 + 50, Y(dad(last)) + 210, 'with Dad', 110, ACCT, 600, 'lm')
    else:
        for p in (0, 25, 75, 100): d.rectangle([X0, Y(p) - 2, X1, Y(p) + 1], fill=LINE); t(X0 - 30, Y(p), f'{p}%', 78, MUTE, a='rm')
        q = X0
        while q < X1: d.rectangle([q, Y(50) - 3, min(q + 34, X1), Y(50) + 3], fill=INK2); q += 58
        t(X0 - 30, Y(50), '50%', 82, wt=700, a='rm'); t(X(1993), Y(50) - 30, 'An even split would be here', 84, INK2, 600, 'ms')
        d.rectangle([X(w0) - 2, Y(100), X(w0) + 1, Y0], fill=MUTE)
        for f, col, tc, name, up in ((mom, BLUE, BLUE, 'with Mom', 1), (dad, ACC, ACCT, 'with Dad', 0)):
            p = [(X(q), Y(f(q))) for q in ys]; d.line(p, fill=col, width=20, joint='curve')
            for a, b in p: d.ellipse([a - 9, b - 9, a + 9, b + 9], fill=col)
            for q in (w0, last): d.ellipse([X(q) - 27, Y(f(q)) - 27, X(q) + 27, Y(f(q)) + 27], fill=col)
            t(X1 + 60, Y(f(last)), f'{f(last):.0f}%', 200, tc, 700, 'lm'); t(X1 + 60, Y(f(last)) + 150, name, 105, tc, 600, 'lm')
            t(X(w0) + 38, Y(f(w0)) + (110 if up else -100), f'{f(w0):.0f}% in 1970', 92, tc, 700, 'lm')
    for q in (1960, 1970, 1980, 2000, 2026): b = q in (1970, 2026); t(X(q), Y0 + 46, str(q), 80, INK if b else MUTE, 700 if b else 400, 'ma')
    d.rectangle([L, 2965, R, 2968], fill=LINE)
    t(L, 3007, f"Dad's share went from {dad(w0):.0f}% to {dad(last):.0f}% in 56 years.", 84, wt=600)
    t(L, 3120, 'Under 18. About 5% of these children lived with a widowed parent in 2023.', 72, MUTE)
    t(L, 3212, "Since 2007 unmarried couples count as two parents, hence Dad's dip.", 72, MUTE)
    b = t(L, 3304, 'Source: U.S. Census Bureau, table CH-1, November 2026, and table C3, 2023.', 72, MUTE)
    im = im.crop((0, 0, W, int(b[3]) + 95)); assert im.size[1] <= 1.2 * W; im.save(out, optimize=True); print(out, im.size, 'title size', z); return im

if __name__ == '__main__':
    if '--lines' in sys.argv: draw(sys.argv[sys.argv.index('--lines') + 1], 'lines')
    else:
        im = draw(f'{ROOT}/CARD.png', 'area')
        for w in (390, 430, 1000): im.resize((w, round(im.size[1] * w / W)), Image.LANCZOS).save(f'{ROOT}/preview{w}.png', optimize=True)
