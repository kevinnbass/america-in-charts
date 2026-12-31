#!/usr/bin/env python3
"""python3 build/draw.py [FILE]   draws CARD.png from tables/ (needs Pillow);   python3 build/draw.py --spare FILE   the other form"""
import csv, os, sys
from PIL import Image, ImageDraw, ImageFont
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PAPER, INK, INK2, MUTE, LINE, ACC, BLUE = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#275a82'
W, L, R = 3000, 135, 2865
rows = lambda n: {int(r['year']): r for r in csv.DictReader(open(f'{ROOT}/tables/{n}', encoding='utf-8'), delimiter='\t')}
PAY, DO = rows('1_who_pays_1953_2024.tsv'), rows('2_who_does_it_1953_2024.tsv')
C, F = ({y: float(r[k]) for y, r in PAY.items()} for k in ('companies_percent', 'washington_percent'))
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size)
    f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s, kicker, title, sub):
        s.im = Image.new('RGB', (W, 3700), PAPER); s.d = ImageDraw.Draw(s.im); x = L
        for ch in kicker: s.d.text((x, 105), ch, font=font('i', 70, 600), fill=MUTE); x += s.d.textlength(ch, font=font('i', 70, 600)) + 7
        assert x < R, x
        s.d.rectangle([L, 218, R, 221], fill=LINE); z = 220
        while max(s.d.textlength(a, font=font('n', z, 650)) for a in title) > R - L: z -= 2
        for k, a in enumerate(title): s.t(L, 280 + k * int(z * 1.09), a, z, wt=650, k='n')
        s.y = 280 + len(title) * int(z * 1.09) + 45; s.t(L, s.y, sub, 90, INK2)
    def t(s, x, y, a, size, col=INK, wt=400, at='la', k='i'):
        f = font(k, size, wt); b = s.d.textbbox((x, y), a, font=f, anchor=at); assert b[0] >= L - 6 and b[2] <= R + 4, ('past the margin', a, b); s.d.text((x, y), a, font=f, fill=col, anchor=at); return b
    def foot(s, y, bold, small, out):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); s.t(L, y + 42, bold, 84, wt=600)
        for k, a in enumerate(small): b = s.t(L, y + 158 + 95 * k, a, 72, MUTE)
        im = s.im.crop((0, 0, W, int(b[3]) + 90)); assert im.size[1] <= 1.2 * W, im.size; im.save(out, optimize=True); print(out.split('/')[-1], im.size)

def card(out):
    c = Card('WHO PAYS FOR U.S. RESEARCH AND DEVELOPMENT, 1953 TO 2024', ['Washington funded 67% of U.S. research', 'and development. Now companies fund 75%'], 'Share of all the money spent. 67% was in 1964, 75% in 2024.'); d, t = c.d, c.t
    X0, X1, Y1, Y0 = 350, 2130, c.y + 230, 2830; X = lambda q: X0 + (q - 1953) * (X1 - X0) / 71; Y = lambda p: Y0 - p * (Y0 - Y1) / 80
    for p in (0, 25, 50, 75): d.rectangle([X0, Y(p) - 2, X1, Y(p) + 1], fill=LINE); t(X0 - 30, Y(p), f'{p}%', 78, MUTE, at='rm')
    d.rectangle([X(1980) - 2, Y(48) + 40, X(1980) + 1, Y0], fill=MUTE)
    for s, col in ((F, BLUE), (C, ACC)):
        p = [(X(y), Y(s[y])) for y in sorted(s)]; d.line(p, fill=col, width=20, joint='curve')
        for x, v in p: d.ellipse([x - 9, v - 9, x + 9, v + 9], fill=col)
        for y in (1964, 2024): d.ellipse([X(y) - 27, Y(s[y]) - 27, X(y) + 27, Y(s[y]) + 27], fill=col)
    for y in (1953, 1964, 1980, 2000, 2024): b = y in (1964, 1980, 2024); t(X(y), Y0 + 44, str(y), 80, INK if b else MUTE, 700 if b else 400, 'ma')
    t(X0 + 22, Y(F[1964]) - 55, f'{F[1964]:.0f}% Washington', 96, BLUE, 700, 'ls'); t(X0 + 22, Y(25) + 30, f'{C[1964]:.0f}%', 96, ACC, 700); t(X0 + 22, Y(25) + 138, 'Companies', 96, ACC, 700)
    t(X1 + 62, Y(C[2024]) - 2, f'{C[2024]:.0f}%', 150, ACC, 700, 'lm'); t(X1 + 62, Y(C[2024]) + 88, 'Companies', 96, ACC, 700)
    t(X1 + 62, Y(F[2024]) - 2, f'{F[2024]:.0f}%', 150, BLUE, 700, 'lm'); t(X1 + 62, Y(F[2024]) + 88, 'Washington', 96, BLUE, 700)
    t(X(1980) + 34, Y(9), 'Companies pass', 84, wt=600, at='ls'); t(X(1980) + 34, Y(9) + 100, 'Washington in 1980', 84, wt=600, at='ls')
    c.foot(3010, 'Companies have paid the most in every year since 1980.', [f'Other funders paid {float(PAY[2024]["everybody_else_percent"]):.0f}% in 2024 and are not shown. 2024 is an estimate.',
        'Surveys changed in 2008 and 2016, company reporting in 2023.', 'Source: National Science Foundation, National Patterns of R&D Resources, 2026.'], out)

def spare(out):
    c = Card('U.S. RESEARCH AND DEVELOPMENT, 1964 AND 2024', ['Companies did most U.S. research and', 'development in 1964. Washington paid most'], 'Shares of all research and development in the United States'); d, t = c.d, c.t
    y = c.y + 210; X0 = 440
    for head, rowsd in (('Who does the work', [(q, float(DO[q]['companies_percent']), float(DO[q]['washingtons_labs_and_centers_percent'])) for q in (1964, 2024)]), ('Who pays for it', [(q, C[q], F[q]) for q in (1964, 2024)])):
        t(L, y, head, 110, wt=700); y += 175
        for q, a, b in rowsd:
            t(L, y + 110, str(q), 96, wt=600, at='lm'); w = R - X0; x = X0
            for v, col in ((a, ACC), (b, BLUE), (100 - a - b, '#b9b4a6')):
                e = x + w * v / 100; d.rectangle([x, y, e - 8, y + 220], fill=col)
                if v > 6.4: t((x + e - 8) / 2, y + 110, f'{v:.0f}%', 104 if v > 12 else 78, '#ffffff' if col != '#b9b4a6' else INK, 700, 'mm')
                x = e
            y += 262
        y += 90
    x = L
    for n, col in (('Companies', ACC), ('Washington', BLUE), ('Universities and others', '#b9b4a6')):
        d.rectangle([x, y + 8, x + 74, y + 82], fill=col); b = t(x + 104, y + 45, n, 84, INK2, 600, 'lm'); x = b[2] + 100
    c.foot(y + 190, 'The work stayed with the companies. The bill moved to them.', ["Washington's work: its own labs and the research centers it funds.", '2024 is an estimate.', 'Source: National Science Foundation, National Patterns of R&D Resources, 2026.'], out)
if __name__ == '__main__':
    if '--spare' in sys.argv: spare(sys.argv[sys.argv.index('--spare') + 1])
    else: card(sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, 'CARD.png'))
