#!/usr/bin/env python3
"""Draws CARD.png and the three previews from tables/1_homes_by_decade.tsv (needs Pillow). python3 build/draw.py [--spare FILE] draws the second form into FILE instead."""
import csv, os, sys
from PIL import Image, ImageDraw, ImageFont
sys.dont_write_bytecode = True
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PAPER, INK, INK2, MUTE, LINE, ACC, BLUE, GREY = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#275a82', '#c9c4b7'
W, L, R = 3000, 135, 2865
D = [(r['decade'], int(r['homes'])) for r in csv.DictReader(open(f'{ROOT}/tables/1_homes_by_decade.tsv', encoding='utf-8'), delimiter='\t')]
NEW = [v for k, v in D if k[:2] == '20']; TOTAL = sum(NEW); TW = D[0][1]; TH = lambda n: f'{round(n, -3):,}'

def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size)
    f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f

class Card:
    def __init__(s, H, kicker, title, sub):
        s.im = Image.new('RGB', (W, H), PAPER); s.d = ImageDraw.Draw(s.im); x = L
        for ch in kicker: s.d.text((x, 105), ch, font=font('i', 72, 600), fill=MUTE); x += s.d.textlength(ch, font=font('i', 72, 600)) + 8
        assert x < R; s.d.rectangle([L, 218, R, 221], fill=LINE); z = 220
        while max(s.d.textlength(q, font=font('n', z, 650)) for q in title) > R - L: z -= 2
        for k, q in enumerate(title): s.t(L, 280 + k * int(z * 1.07), q, z, wt=650, k='n')
        s.y = 280 + len(title) * int(z * 1.07) + 45; s.t(L, s.y, sub, 90, INK2)
    def t(s, x, y, q, size, col=INK, wt=400, a='la', k='i'):
        f = font(k, size, wt); b = s.d.textbbox((x, y), q, font=f, anchor=a); assert b[0] >= L - 6 and b[2] <= R + 4 and b[3] <= s.im.size[1] - 40, ('past the margin', q, b); s.d.text((x, y), q, font=f, fill=col, anchor=a); return b
    def foot(s, y, bold, lines):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); s.t(L, y + 42, bold, 84, wt=600)
        for k, q in enumerate(lines): b = s.t(L, y + 158 + k * 92, q, 72, MUTE)
        s.im = s.im.crop((0, 0, W, int(b[3]) + 90)); assert s.im.size[1] <= 1.2 * W, s.im.size

FOOT = ['1920s to 1980s: homes still standing at the census of 1950, 1960, 1970', 'or 1990; the 1950s, 1960s and 1980s run to March of the next year.', '1990s, 2000s: 2025 survey. From 2010: new buildings finished, city count.', 'Sources: U.S. Census Bureau; NYC Department of City Planning.']

def main():
    c = Card(3800, 'HOMES BUILT IN NEW YORK CITY, 1920 TO JUNE 2026', ['New York City built more homes', 'in the 1920s than since 2000'], 'Homes built, by decade, in thousands')
    Y1, Y0 = c.y + 300, 2790; Y = lambda v: Y0 - v * (Y0 - Y1) / TW; pitch, bw = 192, 150; X = lambda i: L + i * pitch + (44 if i else 0)
    names = ['1920s', '30s', '40s', '50s', '60s', '70s', '80s', '90s', '00s', '10s', '20s']
    c.d.rectangle([L, Y0, R, Y0 + 4], fill=MUTE)
    for i, (k, v) in enumerate(D):
        col = ACC if i == 0 else BLUE if i > 7 else GREY; x = X(i) + (10 if i else 0); c.d.rectangle([x, Y(v), x + bw, Y0 - 1], fill=col)
        if i: c.t(x + bw / 2, Y(v) - 22, str(round(v / 1000)), 84, col if i in (0, 8, 9, 10) else INK2, 700 if i in (0, 8, 9, 10) else 600, 'ms')
        c.t(L + 98 if i == 0 else x + bw / 2, Y0 + 40, names[i], 72, INK if col != GREY else MUTE, 700 if col != GREY else 400, 'ma')
    sx, sw = 2490, R - 2490; q = X(0) + bw + 24                                                  # the line from the 1920s and the three decades on top of each other
    while q < R: c.d.rectangle([q, Y(TW) - 3, min(q + 34, R), Y(TW) + 3], fill=ACC); q += 58
    y = Y0
    for v in NEW:
        h = v * (Y0 - Y1) / TW; c.d.rectangle([sx, y - h + 5, sx + sw, y - 1], fill=BLUE); c.t(sx + sw / 2, y - h / 2, str(round(v / 1000)), 84, PAPER, 700, 'mm'); y -= h
    c.t(sx + sw / 2, Y0 + 40, '2000 to 2026', 72, wt=700, a='ma') if c.d.textlength('2000 to 2026', font=font('i', 72, 700)) <= sw + 4 else c.t(R, Y0 + 40, 'all since 2000', 72, wt=700, a='ra')
    c.t(L, Y1 - 34, f'{TH(TW)} in the 1920s', 104, ACC, 700, 'ls'); c.t(sx - 44, Y(TOTAL) + 6, f'about {TH(TOTAL)} since 2000', 104, BLUE, 700, 'ra')
    c.foot(2960, 'The city had 5.6 million people in 1920 and 8.6 million in 2025.', FOOT); c.im.save(f'{ROOT}/CARD.png', optimize=True); print('CARD.png', c.im.size)
    for w in (390, 430, 1000): c.im.resize((w, round(c.im.size[1] * w / W)), Image.LANCZOS).save(f'{ROOT}/preview{w}.png', optimize=True)

def spare(out):
    c = Card(3400, 'HOMES BUILT IN NEW YORK CITY', ['New York City built more homes', 'in the 1920s than since 2000'], 'One block is 10,000 homes')
    y = c.y + 210; n = 24; s = (R - L) / n; g = 14
    for total, parts, label, sub, col in ((TW, [TW], TH(TW), 'in ten years, 1920 to 1929', ACC), (TOTAL, NEW, f'about {TH(TOTAL)}', 'from 2000 to June 2026', BLUE)):
        b = c.t(L, y, label, 190, col, 650, k='n'); c.t(b[2] + 45, b[3] - 4, sub, 88, INK2, 600, 'ls'); y += 260; k = round(total / 10000)
        for i in range(k): x0, y0 = L + (i % n) * s, y + (i // n) * s; c.d.rectangle([x0, y0, x0 + s - g, y0 + s - g], fill=col)
        y += -(-k // n) * s + 110
    c.foot(int(y), 'The city had 5.6 million people in 1920 and 8.6 million in 2025.', ['1920s: homes still standing at the census of 1950. 2000s: 2025 survey.', 'From 2010: new buildings finished, city count.', FOOT[-1]]); c.im.save(out, optimize=True); print(out, c.im.size)

if __name__ == '__main__': spare(sys.argv[2]) if '--spare' in sys.argv else main()
