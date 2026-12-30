#!/usr/bin/env python3
"""python3 build/draw.py : draws CARD.png and SPARE.png from tables/*.tsv (needs Pillow)"""
import csv, os, sys
from PIL import Image, ImageDraw, ImageFont
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
rows = lambda n: list(csv.DictReader(open(f'{ROOT}/tables/{n}', encoding='utf-8'), delimiter='\t'))
PAPER, INK, INK2, MUTE, LINE, ACC, BLUE = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#275a82'
W, L, R = 3000, 135, 2865
C = {int(r['first_year']): (float(r['house_percent']), float(r['senate_percent'])) for r in rows('1_congress_1945_2025.tsv')}
A = {int(r['year']): float(r['percent']) for r in rows('3_adults_1950_2025.tsv')}
ADULTS_1970 = next(100 * int(r['veterans_thousands']) / int(r['adults_thousands']) for r in rows('3_adults_1950_2025.tsv') if r['year'] == '1970')
NEVER = {y: 100 - (h * 4.35 + s) / 5.35 for y, (h, s) in C.items()}
r5 = lambda x: int(x + .5)
def font(kind, size, wt=400):
    f = ImageFont.truetype(f"{ROOT}/build/fonts/{'newsreader' if kind == 'n' else 'inter'}.woff2", size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f

def base(kicker, title, sub):
    im = Image.new('RGB', (W, 3700), PAPER); d = ImageDraw.Draw(im)
    def t(x, y, s, size, col=INK, wt=400, a='la', k='i'):
        f = font(k, size, wt); b = d.textbbox((x, y), s, font=f, anchor=a); assert b[0] >= L - 6 and b[2] <= R + 2, ('past the margin', s, b); d.text((x, y), s, font=f, fill=col, anchor=a); return b
    x = L
    for ch in kicker: d.text((x, 105), ch, font=font('i', 72, 600), fill=MUTE); x += d.textlength(ch, font=font('i', 72, 600)) + 8
    assert x < R; d.rectangle([L, 218, R, 221], fill=LINE); z = 224
    while max(d.textlength(s, font=font('n', z, 650)) for s in title) > R - L: z -= 2
    for k, s in enumerate(title): t(L, 280 + k * int(z * 1.07), s, z, wt=650, k='n')
    y = 280 + len(title) * int(z * 1.07) + 45; t(L, y, sub, 90, INK2); return im, d, t, y
def foot(im, d, t, y, bold, small, name):
    d.rectangle([L, y, R, y + 3], fill=LINE); t(L, y + 42, bold, 84, wt=600); y += 155
    for s in small: b = t(L, y, s, 72, MUTE); y += 95
    im = im.crop((0, 0, W, int(b[3]) + 95)); assert im.size[1] <= 1.2 * W, im.size; im.save(f'{ROOT}/{name}', optimize=True); print(name, im.size)
def grid(d, t, X, Y, X0, X1, Y0, marks, years, strong):
    for p in marks: d.rectangle([X0, Y(p) - 2, X1, Y(p) + 1], fill=LINE); t(X0 - 30, Y(p), f'{p}%', 78, MUTE, a='rm')
    q = X0
    while q < X1: d.rectangle([q, Y(50) - 3, min(q + 34, X1), Y(50) + 3], fill=INK2); q += 58
    t(X0 - 30, Y(50), '50%', 82, wt=700, a='rm')
    for q in years: b = q in strong; t(X(q), Y0 + 46, str(q), 80, INK if b else MUTE, 700 if b else 400, 'ma')
def line(d, X, Y, pts, col, w=18):
    p = [(X(a), Y(b)) for a, b in pts]; d.line(p, fill=col, width=w, joint='curve')
    for x, v in p: d.ellipse([x - w / 2 + 1, v - w / 2 + 1, x + w / 2 - 1, v + w / 2 - 1], fill=col)
dot = lambda d, x, y, col, r=25: d.ellipse([x - r, y - r, x + r, y + r], fill=col)

def card():
    im, d, t, y = base('EVERY CONGRESS, 1945 TO 2025', ['Most of Congress had served in', "the military. By 2025: 18%."], 'Share who had served in the military')
    X0, X1, Y1, Y0 = 350, 2235, y + 190, 2830; X = lambda q: X0 + (q - 1945) * (X1 - X0) / 80; Y = lambda p: Y0 - p * (Y0 - Y1) / 100
    grid(d, t, X, Y, X0, X1, Y0, (0, 25, 75), (1945, 1973, 1990, 2010, 2025), (1973, 2025))
    d.rectangle([X(1973) - 2, Y(98), X(1973) + 1, Y0], fill=MUTE)
    line(d, X, Y, [(q, A[q]) for q in sorted(A)], MUTE, 13); line(d, X, Y, [(q, C[q][1]) for q in sorted(C)], BLUE); line(d, X, Y, [(q, C[q][0]) for q in sorted(C)], ACC)
    for k, col in ((1, BLUE), (0, ACC)): dot(d, X(1973), Y(C[1973][k]), col); dot(d, X(2025), Y(C[2025][k]), col)
    dot(d, X(2025), Y(A[2025]), MUTE, 21)
    t(X(1973) + 34, Y(98), '1973, the draft ends', 92, wt=700); t(X(1973) + 34, Y(98) + 118, f'{r5(C[1973][1])}% Senate', 88, BLUE, 700); t(X(1973) + 560, Y(98) + 118, f'{r5(C[1973][0])}% House', 88, ACC, 700)
    e = Y(18.1); t(X1 + 72, e - 250, '2025', 92, wt=700, a='lm'); t(X1 + 72, e - 132, f'{r5(C[2025][1])}% Senate', 88, BLUE, 700, 'lm'); t(X1 + 72, e - 16, f'{r5(C[2025][0])}% House', 88, ACC, 700, 'lm')
    t(X1 + 72, Y(A[2025]) + 8, f'{r5(A[2025])}% of adults', 88, MUTE, 700, 'lm')
    for k, s in enumerate((f'{int(ADULTS_1970 + .5)}% of adults', 'in 1970')): t(X(1973) - 34, Y(A[1965]) + 48 + 106 * k, s, 88, MUTE, 700, 'ra')
    t(X1, Y(50) - 32, 'Most had served', 80, INK2, 600, 'rs'); t(X1, Y(50) + 30, 'Most had not', 80, INK2, 600, 'ra')
    foot(im, d, t, Y0 + 170, 'The House fell below half in 1989, the Senate in 1999.', ('Service in the Reserves and the National Guard counts for Congress.', 'Adults are 18 and older, 1950 to 2025.', 'Source: Congressional Research Service; Census Bureau.'), 'CARD.png')

def spare():
    im, d, t, y = base('EVERY CONGRESS, 1945 TO 2025', ['82% of Congress never', 'served in the military'], 'Share of House and Senate together who never served')
    X0, X1, Y1, Y0 = 350, 2330, y + 210, 2830; X = lambda q: X0 + (q - 1945) * (X1 - X0) / 80; Y = lambda p: Y0 - p * (Y0 - Y1) / 90
    d.polygon([(X(q), Y(NEVER[q])) for q in sorted(NEVER)] + [(X1, Y0), (X0, Y0)], fill='#eeebe2')
    grid(d, t, X, Y, X0, X1, Y0, (0, 25, 75), (1945, 1973, 1990, 2010, 2025), (1973, 2025)); line(d, X, Y, sorted(NEVER.items()), ACC, 20)
    dot(d, X(1973), Y(NEVER[1973]), ACC); dot(d, X1, Y(NEVER[2025]), ACC)
    t(X(1973), Y(NEVER[1973]) + 60, f'{r5(NEVER[1973])}% in 1973', 100, ACC, 700, 'ma'); t(X1 + 60, Y(NEVER[2025]), f'{r5(NEVER[2025])}%', 150, ACC, 700, 'lm'); t(X1 + 60, Y(NEVER[2025]) + 105, 'in 2025', 88, ACC, 700, 'lm')
    t(X0 + 15, Y(50) - 32, 'Most never served', 80, INK2, 600, 'ls') if NEVER[1945] < 45 else t(X(1957), Y(50) - 32, 'Most never served', 80, INK2, 600, 'ls')
    first = next(q for q in sorted(NEVER) if q > 1973 and NEVER[q] > 50)
    foot(im, d, t, Y0 + 170, f'Since {first}, most of Congress has never served.', ('Service counts the Reserves and the National Guard.', 'Source: Congressional Research Service.'), 'SPARE.png')
card(); spare()
