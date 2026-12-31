#!/usr/bin/env python3
"""python3 build/draw.py [OUT.png]    draws the card from tables/1 (needs Pillow). python3 build/draw.py --spare OUT.png draws every country."""
import csv, os, sys
sys.dont_write_bytecode = True
from PIL import Image, ImageDraw, ImageFont
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PAPER, INK, INK2, MUTE, LINE, ACC, BLUE = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#275a82'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
def table(n): return list(csv.DictReader(open(f'{ROOT}/tables/{n}', encoding='utf-8'), delimiter='\t'))

class Card:
    def __init__(s, H, kicker, title, sub):
        s.H = H; s.im = Image.new('RGB', (W, H), PAPER); s.d = ImageDraw.Draw(s.im); x = L
        for ch in kicker: s.d.text((x, 105), ch, font=font('i', 72, 600), fill=MUTE); x += s.d.textlength(ch, font=font('i', 72, 600)) + 8
        assert x < R, 'kicker'; s.d.rectangle([L, 218, R, 221], fill=LINE); z = 232
        while max(s.d.textlength(t, font=font('n', z, 650)) for t in title) > R - L: z -= 2
        for k, t in enumerate(title): s.t(L, 275 + k * int(z * 1.06), t, z, wt=650, k='n')
        s.y = 275 + len(title) * int(z * 1.06) + 45
        for t in sub: s.t(L, s.y, t, 90, INK2); s.y += 118
    def t(s, x, y, w, size, col=INK, wt=400, a='la', k='i'):
        f = font(k, size, wt); b = s.d.textbbox((x, y), w, font=f, anchor=a); assert b[0] >= L - 8 and b[2] <= R + 4 and b[3] <= s.H - 50, ('past the margin', w, b); s.d.text((x, y), w, font=f, fill=col, anchor=a); return b
    def foot(s, y, bold, small):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); s.t(L, y + 40, bold, 84, wt=600); y += 158
        for w in small: b = s.t(L, y, w, 72, MUTE); y += 98
        s.im = s.im.crop((0, 0, W, int(b[3]) + 90)); return s
    def save(s, p): assert s.im.size[1] <= 1.2 * W, s.im.size; s.im.save(p, optimize=True); print(os.path.basename(p), s.im.size)

def main(p):
    T = table('1_knee_canada_denmark_2005_2025.tsv'); C = {int(r['year']): float(r['canada_middle_wait_days']) for r in T if r['canada_middle_wait_days']}; K = {int(r['year']): float(r['denmark_middle_wait_days']) for r in T if r['denmark_middle_wait_days']}
    c = Card(3700, 'KNEE REPLACEMENTS, 2005 TO 2025', ['Middle wait for a new knee:', f'Canada {C[2025]:.0f} days, Denmark {K[2025]:.0f}'], ['Days from decision to surgery in Canada, from referral in Denmark.', 'Both countries cover everybody.'])
    X0, X1, Y1, Y0 = 330, 2130, c.y + 130, 2790; X = lambda q: X0 + (q - 2005) * (X1 - X0) / 20; Y = lambda n: Y0 - n * (Y0 - Y1) / 200; d = c.d
    for n in (0, 50, 100, 150, 200): d.rectangle([X0, Y(n) - 2, X1, Y(n) + 1], fill=LINE); c.t(X0 - 30, Y(n), str(n), 78, MUTE, a='rm')
    for q in (2005, 2010, 2015, 2020, 2025): c.t(X(q), Y0 + 44, str(q), 80, INK if q == 2025 else MUTE, 700 if q == 2025 else 400, 'ma')
    def line(pts, col):
        v = [(X(a), Y(b)) for a, b in pts]; d.line(v, fill=col, width=20, joint='curve')
        for x, y in v: d.ellipse([x - 9, y - 9, x + 9, y + 9], fill=col)
    line(sorted(C.items()), ACC); line([z for z in sorted(K.items()) if z[0] < 2019], BLUE); line([z for z in sorted(K.items()) if z[0] > 2019], BLUE)
    dot = lambda q, n, col: d.ellipse([X(q) - 27, Y(n) - 27, X(q) + 27, Y(n) + 27], fill=col)
    for q, n, col in ((2008, C[2008], ACC), (2022, C[2022], ACC), (2025, C[2025], ACC), (2022, K[2022], BLUE), (2025, K[2025], BLUE)): dot(q, n, col)
    c.t(X(2008), Y(C[2008]) - 52, f'{C[2008]:.0f} in 2008', 84, ACC, 700, 'ms'); c.t(X(2022), Y(C[2022]) - 48, f'{C[2022]:.0f} in 2022', 84, ACC, 700, 'ms')
    b = d.textbbox((X(2022), Y(K[2022]) - 48), f'{K[2022]:.0f}', font=font('i', 84, 700), anchor='ms'); d.rectangle([b[0] - 22, Y(100) - 2, b[2] + 22, Y(100) + 1], fill=PAPER)  # the grid line stops at the number
    c.t(X(2022), Y(K[2022]) - 48, f'{K[2022]:.0f}', 84, BLUE, 700, 'ms')
    for n, name, col in ((C[2025], 'Canada', ACC), (K[2025], 'Denmark', BLUE)):
        c.t(X1 + 75, Y(n) + 38, f'{n:.0f} days', 158, col, 700, 'ls'); c.t(X1 + 78, Y(n) + 62, name + ', 2025', 88, col, 600, 'la')
    c.t(X(2019), Y(17), 'new count', 72, MUTE, 400, 'mm'); d.line([(X(2019), Y(27)), (X(2019), Y(52))], fill=MUTE, width=5)
    c.foot(Y0 + 190, "Denmark's clock even starts earlier: at the referral.", ['Publicly paid operations, median. Canada since 2008: April to September or the', 'nearest six months. Denmark: no number for 2019, a new way of counting from 2020.', 'Source: OECD, waiting times, read December 30, 2026.']).save(p)

def spare(p):
    T = [(r['country'], float(r['days_2024'])) for r in table('2_knee_every_country_2024_2025.tsv') if r['days_2024']]
    keep = [x for x in T if x[1] < 400]
    c = Card(3900, 'KNEE REPLACEMENTS IN 2024', ['A new knee takes 55 days in', 'Denmark and 151 in Canada'], ['Middle wait in days, countries that report to the OECD'])
    y, X0 = c.y + 50, 880; step = 122; X = lambda n: X0 + n * (2620 - X0) / 260
    for n, v in keep:
        col = ACC if n == 'Canada' else BLUE if n == 'Denmark' else '#b9b4a6'; b = n in ('Canada', 'Denmark')
        c.t(X0 - 35, y + 44, n, 80, col if b else INK2, 700 if b else 400, 'rm'); c.d.rectangle([X0, y + 6, X(v), y + 82], fill=col); c.t(X(v) + 28, y + 44, f'{v:.0f}', 84, col if b else INK2, 700 if b else 600, 'lm'); y += step
    c.foot(y + 45, "In Denmark and Norway the clock starts earlier: at the referral.", ['United Kingdom: England. Costa Rica (601) and Chile (797) are off the', 'chart. The United States does not report. Source: OECD, waiting times.']).save(p)

if __name__ == '__main__':
    a = [x for x in sys.argv[1:] if x != '--spare']; (spare if '--spare' in sys.argv else main)(a[0] if a else os.path.join(ROOT, 'CARD.png'))
