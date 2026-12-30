#!/usr/bin/env python3
"""python3 build/draw.py            draws CARD.png from tables/1_students_by_sex_1947_2024.tsv (needs Pillow)
python3 build/draw.py --spare FILE   draws the same finding as two bars"""
import csv, os, sys
from PIL import Image, ImageDraw, ImageFont
sys.dont_write_bytecode = True
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PAPER, INK, INK2, MUTE, LINE, MEN, WOMEN = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#275a82'
W, L, R = 3000, 135, 2865
S = {int(r['fall']): (100 * int(r['men']) / int(r['students']), 100 * int(r['women']) / int(r['students'])) for r in csv.DictReader(open(f'{ROOT}/tables/1_students_by_sex_1947_2024.tsv'), delimiter='\t')}
def font(k, size, wt):
    f = ImageFont.truetype(f'{ROOT}/build/fonts/' + ('newsreader' if k == 'n' else 'inter') + '.woff2', size); f.set_variation_by_axes([wt, 60] if k == 'n' else [28, wt]); return f
def page(H, kicker, title, sub):
    im = Image.new('RGB', (W, H), PAPER); d = ImageDraw.Draw(im)
    def t(x, y, s, size, col=INK, wt=400, a='la', k='i'):
        f = font(k, size, wt); b = d.textbbox((x, y), s, font=f, anchor=a); assert b[0] >= L - 8 and b[2] <= R + 4 and b[3] <= H - 40, ('past the margin', s, b); d.text((x, y), s, font=f, fill=col, anchor=a); return b
    x = L
    for ch in kicker: d.text((x, 105), ch, font=font('i', 72, 600), fill=MUTE); x += d.textlength(ch, font=font('i', 72, 600)) + 8
    d.rectangle([L, 218, R, 221], fill=LINE); z = 240
    while max(d.textlength(s, font=font('n', z, 650)) for s in title) > R - L: z -= 2
    for k, s in enumerate(title): t(L, 275 + k * int(z * 1.07), s, z, wt=650, k='n')
    y = 275 + 2 * int(z * 1.07) + 45; t(L, y, sub, 92, INK2); return im, d, t, y
def foot(im, d, t, y, bold, small):
    d.rectangle([L, y, R, y + 3], fill=LINE); t(L, y + 42, bold, 84, wt=600)
    for k, s in enumerate(small): b = t(L, y + 155 + 95 * k, s, 72, MUTE)
    im = im.crop((0, 0, W, int(b[3]) + 90)); assert im.size[1] <= 1.2 * W, im.size; return im

def card():
    im, d, t, y = page(3600, 'COLLEGE STUDENTS IN THE UNITED STATES, 1947 TO 2024', ['Men are now rarer in college', 'than women were in 1972'], 'Share of all college students')
    X0, X1, Y1, Y0 = 330, 2070, y + 260, 2830; lo, hi = 22, 73
    X = lambda q: X0 + (q - 1947) * (X1 - X0) / 77; Y = lambda p: Y0 - (p - lo) * (Y0 - Y1) / (hi - lo)
    q = X0
    while q < X1: d.rectangle([q, Y(50) - 3, min(q + 30, X1), Y(50) + 2], fill=MUTE); q += 56
    t(X0 - 30, Y(50), '50%', 80, MUTE, 600, 'rm')
    d.rectangle([X(1972) - 2, Y(68), X(1972) + 1, Y0], fill=MUTE); d.rectangle([X0, Y0, X1, Y0 + 3], fill=LINE)
    t(X(1972), Y(68) - 22, 'Title IX, 1972', 88, INK, 700, 'mb')
    for i, col in ((1, WOMEN), (0, MEN)):
        p = [(X(q), Y(S[q][i])) for q in sorted(S)]; d.line(p, fill=col, width=22, joint='curve')
        for a, b in p: d.ellipse([a - 10, b - 10, a + 10, b + 10], fill=col)
    q = X(1972)
    while q < X1 - 40: d.rectangle([q, Y(S[1972][1]) - 3, q + 14, Y(S[1972][1]) + 2], fill=WOMEN); q += 34
    for q, i, col in ((1947, 0, MEN), (1947, 1, WOMEN), (1972, 1, WOMEN), (2024, 0, MEN), (2024, 1, WOMEN)):
        r = 32 if q != 1947 else 22; d.ellipse([X(q) - r, Y(S[q][i]) - r, X(q) + r, Y(S[q][i]) + r], fill=col)
    P = lambda q, i: f'{S[q][i]:.0f}%'
    t(X(1947) + 20, Y(S[1947][0]) - 50, f'{P(1947, 0)} Men', 88, MEN, 700, 'lb'); t(X(1947) + 20, Y(S[1947][1]) + 52, f'{P(1947, 1)} Women', 88, WOMEN, 700, 'la')
    t(X(1972) + 45, Y(S[1972][1]) + 40, f'{P(1972, 1)} Women', 120, WOMEN, 700, 'la')
    t(X1 + 62, Y(S[2024][1]), f'{P(2024, 1)} Women', 120, WOMEN, 700, 'lm'); t(X1 + 62, Y(S[2024][0]), f'{P(2024, 0)} Men', 120, MEN, 700, 'lm')
    t(X(1979) + 70, Y(61.5), '1979: women pass men', 88, INK2, 600, 'lb'); d.line([(X(1979), Y(51.8)), (X(1979) + 95, Y(61))], fill=INK2, width=6)
    for q in (1947, 1972, 2000, 2024): t(X(q), Y0 + 42, str(q), 84, INK if q in (1972, 2024) else MUTE, 700 if q in (1972, 2024) else 400, 'ma')
    im = foot(im, d, t, Y0 + 185, f'Women in 1972: {S[1972][1]:.1f}%. Men in 2024: {S[2024][0]:.1f}%.', ['Undergraduate and graduate students, each fall.', 'Source: U.S. Department of Education, tables 303.10 and 306.10.'])
    im.save(f'{ROOT}/CARD.png', optimize=True); print('CARD.png', im.size)
    for w in (390, 430, 1000): im.resize((w, round(im.size[1] * w / W)), Image.LANCZOS).save(f'{ROOT}/preview{w}.png', optimize=True)

def spare(out):
    im, d, t, y = page(3600, 'COLLEGE STUDENTS IN THE UNITED STATES', ['Men are now rarer in college', 'than women were in 1972'], 'Share of all college students'); y += 240
    for q, note in ((1972, 'Congress passes Title IX'), (2024, 'Newest count')):
        b = t(L, y, str(q), 150, wt=700); t(b[2] + 40, b[3], note, 92, INK2, a='ls'); y += 215; order = ((1, WOMEN, 'Women'), (0, MEN, 'Men'))
        x = L
        for i, col, n in (order if q == 1972 else order[::-1]):
            w = (R - L) * S[q][i] / 100; d.rectangle([x, y, x + w - 8, y + 420], fill=col); t(x + 55, y + 210, f'{S[q][i]:.0f}% {n}', 170, PAPER, 700, 'lm'); x += w
        y += 420 + 170
    im = foot(im, d, t, y - 20, 'The same gap, turned around. Women passed men in 1979.', ['Undergraduate and graduate students, fall 1972 and fall 2024.', 'Source: U.S. Department of Education, tables 303.10 and 306.10.']); im.save(out, optimize=True); print(out, im.size)
if __name__ == '__main__': spare(sys.argv[2]) if '--spare' in sys.argv else card()
