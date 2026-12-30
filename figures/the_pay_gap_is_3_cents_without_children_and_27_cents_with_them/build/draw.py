#!/usr/bin/env python3
"""python3 build/draw.py [SPARE.png]   draws CARD.png from tables/1_pay_by_children_1997_2025.tsv (needs Pillow); with a name, also the bars of 2025."""
import csv, os, sys
from PIL import Image, ImageDraw, ImageFont
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = {int(r['year']): r for r in csv.DictReader(open(f'{ROOT}/tables/1_pay_by_children_1997_2025.tsv'), delimiter='\t')}
A = {y: float(r['women_per_100_of_men_no_children']) for y, r in D.items()}; B = {y: float(r['mothers_per_100_of_fathers']) for y, r in D.items()}
PAPER, INK, INK2, MUTE, LINE, ACC, BLUE = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#275a82'
W, L, R = 3000, 135, 2865
def font(k, z, wt=400):
    f = ImageFont.truetype(f"{ROOT}/build/fonts/{'newsreader' if k == 'n' else 'inter'}.woff2", z); f.set_variation_by_axes([wt, 60] if k == 'n' else [28, wt]); return f
class Card:
    def __init__(s, H): s.H = H; s.im = Image.new('RGB', (W, H), PAPER); s.d = ImageDraw.Draw(s.im)
    def t(s, x, y, w, z, col=INK, wt=400, a='la', k='i'):
        f = font(k, z, wt); b = s.d.textbbox((x, y), w, font=f, anchor=a); assert b[0] >= L - 8 and b[2] <= R + 6 and b[3] <= s.H - 40, ('past the margin', w, b); s.d.text((x, y), w, font=f, fill=col, anchor=a); return b
    def head(s, kick, title, sub):
        x = L
        for ch in kick: s.d.text((x, 105), ch, font=font('i', 72, 600), fill=MUTE); x += s.d.textlength(ch, font=font('i', 72, 600)) + 8
        s.d.rectangle([L, 218, R, 221], fill=LINE); z = 235
        while max(s.d.textlength(q, font=font('n', z, 650)) for q in title) > R - L: z -= 2
        for i, q in enumerate(title): s.t(L, 275 + i * int(z * 1.07), q, z, wt=650, k='n')
        y = 275 + len(title) * int(z * 1.07) + 40
        for i, q in enumerate(sub): s.t(L, y + i * 112, q, 88, INK2)
        return y + len(sub) * 112
    def foot(s, y, bold, small, name):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); s.t(L, y + 42, bold, 84, wt=600)
        for i, q in enumerate(small): b = s.t(L, y + 158 + i * 95, q, 72, MUTE)
        s.im = s.im.crop((0, 0, W, int(b[3]) + 90)); assert s.im.size[1] <= 1.2 * W, s.im.size; s.im.save(name, optimize=True); print(name.split('/')[-1], s.im.size)

def lines():
    c = Card(3700); y = c.head('MEN AND WOMEN IN THE UNITED STATES, 1997 TO 2025', ['The pay gap is 3 cents without', 'children, 27 cents with them'], ["What women earn for every dollar men earn,", 'full-time work, ages 25 to 44'])
    d = c.d; X0, X1, Yt, Yb = 330, 2010, y + 150, 2790; X = lambda q: X0 + (q - 1997) * (X1 - X0) / 28; Y = lambda v: Yt + (100 - v) * (Yb - Yt) / 42
    for v in (60, 80): d.rectangle([X0, Y(v) - 2, X1, Y(v) + 1], fill=LINE); c.t(X0 - 28, Y(v), f'{v}¢', 80, MUTE, a='rm')
    q = X0
    while q < X1: d.rectangle([q, Y(100) - 3, min(q + 34, X1), Y(100) + 3], fill=INK2); q += 58
    c.t(X0 - 28, Y(100), '$1', 86, wt=700, a='rm'); c.t(X0 + 15, Y(100) - 28, 'Equal pay', 80, INK2, 600, 'ls')
    for S, col in ((A, BLUE), (B, ACC)):
        p = [(X(k), Y(S[k])) for k in sorted(S)]; d.line(p, fill=col, width=20, joint='curve')
        for a, b in p: d.ellipse([a - 9, b - 9, a + 9, b + 9], fill=col)
        for a, b in (p[0], p[-1]): d.ellipse([a - 27, b - 27, a + 27, b + 27], fill=col)
    c.t(X(1997), Y(A[1997]) + 62, f'{A[1997]:.0f}¢', 92, BLUE, 700, 'ma'); c.t(X(1997), Y(B[1997]) + 48, f'{B[1997]:.0f}¢', 92, ACC, 700, 'ma')
    c.t(X(2011), Y(88.6), 'Women and men without children', 80, BLUE, 700, 'ma'); c.t(X(2011), Y(77.9) - 60, 'Mothers and fathers', 80, ACC, 700, 'ma')
    bx = X1 + 75
    c.t(bx, Y(A[2025]) - 72, f'{A[2025]:.0f}¢', 118, BLUE, 700); c.t(bx, Y(A[2025]) + 60, '3 cents short', 84, BLUE, 600)
    c.t(bx, Y(B[2025]) - 118, f'{B[2025]:.0f}¢', 118, ACC, 700, 'la'); c.t(bx, Y(B[2025]) + 14, '27 cents short', 84, ACC, 600)
    for k in (1997, 2005, 2015, 2025): e = k in (1997, 2025); c.t(X(k), Yb + 40, str(k), 80, INK if e else MUTE, 700 if e else 400, 'ma')
    c.foot(Yb + 185, 'The usual number, 84 cents, puts both groups and all ages together.', ['Middle pay, 35 hours or more, all year. Children: own, under 18, at home.', 'A larger Census survey for 2024 says 94¢ and 75¢.', 'Source: U.S. Census Bureau, Current Population Survey, our count.'], f'{ROOT}/CARD.png')

def bars(name):
    r = D[2025]; c = Card(3700); y = c.head('MEN AND WOMEN IN THE UNITED STATES, 2025', ['Fathers earn $84,000. Mothers and', 'the childless earn about $62,000'], ['Middle pay for full-time work, ages 25 to 44'])
    V = [('Women with children', 'mothers', INK2), ('Women without children', 'women_no_children', INK2), ('Men without children', 'men_no_children', INK2), ('Men with children', 'fathers', ACC)]; y += 110
    for n, k, col in V:
        v = int(r[k]); c.t(L, y, n, 94, INK, 600); w = v / 83741 * 2120; c.d.rectangle([L, y + 125, L + w, y + 330], fill=col); c.t(L + w + 40, y + 228, f'${v:,}', 124, col if col == ACC else INK, 700, 'lm'); y += 480
    c.foot(y + 10, 'Parents in this count are about four years older.', ['35 hours or more, all year. Children: own, under 18, at home.', 'Source: U.S. Census Bureau, Current Population Survey, our count.'], name)
if __name__ == '__main__':
    lines()
    if len(sys.argv) > 1: bars(sys.argv[1])
