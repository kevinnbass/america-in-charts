#!/usr/bin/env python3
"""python3 build/draw.py [FILE.png]   draws the card from tables/ (needs Pillow). python3 build/draw.py --spare FILE.png draws the other form."""
import csv, os, sys
from PIL import Image, ImageDraw, ImageFont
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
rows = lambda n: list(csv.DictReader(open(os.path.join(ROOT, 'tables', n), encoding='utf-8'), delimiter='\t'))
D = {int(r['year']): r for r in rows('1_killed_at_work_1992_2024.tsv')}; E = {int(r['year']): float(r['men_percent']) for r in rows('2_people_at_work_1992_2024.tsv')}
PAPER, INK, INK2, MUTE, LINE, ACC, BLUE = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#275a82'
W, H, L, R = 3000, 3600, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size)
    f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
def start(kicker, title, sub):
    im = Image.new('RGB', (W, H), PAPER); d = ImageDraw.Draw(im)
    def t(x, y, s, size, col=INK, wt=400, a='la', k='i'):
        f = font(k, size, wt); b = d.textbbox((x, y), s, font=f, anchor=a); assert b[0] >= L - 8 and b[2] <= R + 4, ('past the margin', s, b); d.text((x, y), s, font=f, fill=col, anchor=a); return b
    x = L
    for ch in kicker: d.text((x, 105), ch, font=font('i', 72, 600), fill=MUTE); x += d.textlength(ch, font=font('i', 72, 600)) + 8
    d.rectangle([L, 218, R, 221], fill=LINE); z = 260
    while max(d.textlength(s, font=font('n', z, 650)) for s in title) > R - L: z -= 2
    for k, s in enumerate(title): t(L, 270 + k * int(z * 1.05), s, z, wt=650, k='n')
    y = 270 + 2 * int(z * 1.05) + 50; t(L, y, sub, 90, INK2); return im, d, t, y
def end(im, d, t, y, bold, small, out):
    d.rectangle([L, y, R, y + 3], fill=LINE); t(L, y + 42, bold, 84, wt=600); y += 155
    for s in small: b = t(L, y, s, 72, MUTE); y += 95
    im = im.crop((0, 0, W, int(b[3]) + 90)); assert im.size[1] <= 1.2 * W, im.size; im.save(out, optimize=True); print(out, im.size)
def path(d, p, col, w=20):
    d.line(p, fill=col, width=w, joint='curve')
    for x, v in p: d.ellipse([x - w/2 + 1, v - w/2 + 1, x + w/2 - 1, v + w/2 - 1], fill=col)
def dot(d, x, y, col, r=30): d.ellipse([x - r, y - r, x + r, y + r], fill=col)

def card(out):
    im, d, t, y = start('DEATHS AT WORK IN THE UNITED STATES, 1992 TO 2024', ['Work kills 11 men for', 'every woman in America'], 'People killed on the job, each year')
    X0, X1, Y1, Y0 = 375, 2290, y + 260, 2795; X = lambda q: X0 + (q - 1992) * (X1 - X0) / 32; Y = lambda n: Y0 - n * (Y0 - Y1) / 6400
    for n in (0, 2000, 4000, 6000): d.rectangle([X0, Y(n) - 2, X1, Y(n) + 1], fill=LINE); t(X0 - 32, Y(n), f'{n:,}', 78, MUTE, a='rm')
    for k, col in (('men', ACC), ('women', BLUE)):
        path(d, [(X(q), Y(int(D[q][k]))) for q in sorted(D)], col); a, b = int(D[1992][k]), int(D[2024][k])
        dot(d, X0, Y(a), col); dot(d, X1, Y(b), col); t(X1 + 62, Y(b) - 6, f'{b:,}', 150, col, 700, 'lm'); t(X1 + 62, Y(b) + (76 if k == 'men' else -92), k, 100, col, 700, 'la' if k == 'men' else 'ls')
        t(X0 + 8, Y(a) + (84 if k == 'men' else -58), f'{a:,} {k}', 92, col, 700, 'la' if k == 'men' else 'ls')
    for q in (1992, 2000, 2008, 2016, 2024): b = q in (1992, 2024); t(X(q), Y0 + 46, str(q), 80, INK if b else MUTE, 700 if b else 400, 'ma')
    p = [round(float(D[q]['men_percent'])) for q in (1992, 2024)]
    end(im, d, t, Y0 + 190, f'Men were {p[0]}% of the dead in 1992 and {p[1]}% in 2024.', ['Men work 55% of the hours (Census Bureau). Sept. 11 attacks not counted.', 'Source: Bureau of Labor Statistics, Census of Fatal Occupational Injuries.'], out)

def spare(out):
    im, d, t, y = start('MEN AT WORK IN THE UNITED STATES, 1992 TO 2024', ['Men are 53% of the workers', 'and 92% of the dead'], "Men's share, each year")
    X0, X1, Y1, Y0 = 375, 2290, y + 230, 2795; X = lambda q: X0 + (q - 1992) * (X1 - X0) / 32; Y = lambda n: Y0 - n * (Y0 - Y1) / 100
    for n in (0, 25, 50, 75, 100): d.rectangle([X0, Y(n) - 2, X1, Y(n) + 1], fill=LINE); t(X0 - 32, Y(n), f'{n}%', 78, MUTE, a='rm')
    M = {q: float(r['men_percent']) for q, r in D.items()}
    for s, col, a, b in ((M, ACC, 'killed', 'at work'), (E, INK2, 'of the', 'workers')):
        path(d, [(X(q), Y(s[q])) for q in sorted(s)], col); dot(d, X0, Y(s[1992]), col); dot(d, X1, Y(s[2024]), col)
        t(X1 + 62, Y(s[2024]) - 6, f'{s[2024]:.0f}%', 150, col, 700, 'lm'); t(X1 + 62, Y(s[2024]) + 74, a, 92, col, 600); t(X1 + 62, Y(s[2024]) + 176, b, 92, col, 600)
        t(X0 + 8, Y(s[1992]) + (56 if s is M else -56), f'{s[1992]:.0f}%', 92, col, 700, 'la' if s is M else 'ls')
    for q in (1992, 2000, 2008, 2016, 2024): b = q in (1992, 2024); t(X(q), Y0 + 46, str(q), 80, INK if b else MUTE, 700 if b else 400, 'ma')
    end(im, d, t, Y0 + 190, '4,657 men and 413 women were killed at work in 2024.', ['Workers: 20 and older. Sept. 11 attacks not counted.', 'Source: Bureau of Labor Statistics; Economic Report of the President 2026.'], out)

if __name__ == '__main__':
    a = sys.argv[1:]
    if '--spare' in a: spare(a[a.index('--spare') + 1])
    else: card(a[0] if a else os.path.join(ROOT, 'CARD.png'))
