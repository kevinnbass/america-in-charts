#!/usr/bin/env python3
"""Draws CARD.png and its three previews (and a second picture when --spare FILE is named) from tables/*.tsv. Needs Pillow."""
import csv, os, sys
sys.dont_write_bytecode = True
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw, ImageFont
rows = lambda n: list(csv.DictReader(open(f'{ROOT}/tables/{n}', encoding='utf-8'), delimiter='\t'))
D = {int(r['year']): (int(r['scams_dollars']) / 1e9, int(r['hacks_and_leaks_dollars']) / 1e9) for r in rows('1_scams_and_hacks_2015_2025.tsv')}
PAPER, INK, INK2, MUTE, LINE, ACC, BLUE = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#275a82'
W, L, R = 3000, 135, 2865
TITLE = ['In 2025 we counted $9 in scams', 'for each $1 in hacks and leaks']
def font(kind, size, wt=400):
    f = ImageFont.truetype(f"{ROOT}/build/fonts/{'newsreader' if kind == 'n' else 'inter'}.woff2", size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s, H): s.H = H; s.im = Image.new('RGB', (W, H), PAPER); s.d = ImageDraw.Draw(s.im)
    def t(s, x, y, w, size, col=INK, wt=400, a='la', k='i'):
        f = font(k, size, wt); b = s.d.textbbox((x, y), w, font=f, anchor=a); assert b[0] >= L - 6 and b[2] <= R + 4 and b[3] <= s.H - 40, ('past the margin', w, b); s.d.text((x, y), w, font=f, fill=col, anchor=a); return b
    def head(s, kicker, under):
        x = L; f = font('i', 72, 600)
        for ch in kicker: s.d.text((x, 105), ch, font=f, fill=MUTE); x += s.d.textlength(ch, font=f) + 8
        assert x < R; s.d.rectangle([L, 218, R, 221], fill=LINE); z = 170
        while max(s.d.textlength(q, font=font('n', z, 650)) for q in TITLE) > R - L: z -= 2
        for n, q in enumerate(TITLE): s.t(L, 275 + n * int(z * 1.07), q, z, wt=650, k='n')
        y = 275 + 2 * int(z * 1.07) + 50; s.t(L, y, under, 90, INK2); return y + 110
    def foot(s, y, bold, lines):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); s.t(L, y + 42, bold, 84, wt=600)
        for n, q in enumerate(lines): b = s.t(L, y + 158 + n * 95, q, 72, MUTE)
        return int(b[3]) + 90
    def save(s, h, p): s.im = s.im.crop((0, 0, W, h)); assert h <= 1.2 * W, h; s.im.save(p, optimize=True); print(os.path.basename(p), s.im.size)
FOOT = ['Scams include investment fraud and business email compromise.', 'Hacks & leaks include data breaches, ransomware, malware and SIM swaps.']
def card(p):
    c = Card(4000); y = c.head('LOSSES REPORTED TO THE FBI, 2015 TO 2025', 'Billion dollars a year'); d = c.d
    X0, X1, Y1, Y0 = 330, 2080, y + 110, 2690; X = lambda q: X0 + (q - 2015) * (X1 - X0) / 10; Y = lambda v: Y0 - v * (Y0 - Y1) / 17.6
    for v in (0, 5, 10, 15): d.rectangle([X0, Y(v) - 2, X1, Y(v) + 1], fill=LINE); c.t(X0 - 35, Y(v), f'${v}' if v else '0', 80, MUTE, a='rm')
    for q in (2015, 2020, 2025): c.t(X(q), Y0 + 45, str(q), 84, INK if q == 2025 else MUTE, 700 if q == 2025 else 400, 'ma')
    for n, (name, col) in enumerate((('Scams', ACC), ('Hacks & leaks', BLUE))):
        pts = [(X(q), Y(D[q][n])) for q in sorted(D)]; d.line(pts, fill=col, width=22, joint='curve')
        for a, b in pts: d.ellipse([a - 10, b - 10, a + 10, b + 10], fill=col)
        a, b = pts[-1]; d.ellipse([a - 30, b - 30, a + 30, b + 30], fill=col)
        c.t(a + 75, b - (0 if n == 0 else 62), f'${D[2025][n]:.1f} billion', 118, col, 700, 'lm'); c.t(a + 75, b + (112 if n == 0 else 50), name, 96, col, 600, 'lm')
    a, b = X(2021), Y(D[2021][0]); d.rectangle([a - 2, Y(13.9), a + 1, b], fill=MUTE); c.t(a - 30, Y(13.9) - 6, '2021', 92, wt=700, a='ra')
    c.t(a - 30, Y(13.9) + 104, 'Investment scam losses', 80, INK2, 600, 'ra'); c.t(a - 30, Y(13.9) + 200, 'more than quadruple', 80, INK2, 600, 'ra')
    h = c.foot(2860, 'In every year since 2015 it was at least $6 to $1.', FOOT + ['Identity theft, card/check fraud and phishing/spoofing excluded ($0.7B in 2025).', 'Through 2022 one report could count under several kinds.', 'Source: FBI Internet Crime Reports, 2015 to 2025.'])
    c.save(h, p)
def spare(p):
    K = {r['kind']: (r['sorted_as'], int(r['2025'] or 0) / 1e9) for r in rows('3_every_kind_2015_2025.tsv')}
    NAME = {'investment fraud': 'Investment fraud', 'business email compromise': 'Business email fraud', 'fake tech support': 'Fake tech support', 'romance and family': 'Fake romance or family', 'fake officials': 'Fake officials',
        'personal data breach': 'Personal data breaches', 'data breach at a company': 'Company data breaches', 'ransomware': 'Ransomware', 'malware': 'Malware'}
    c = Card(4000); y = c.head('LOSSES REPORTED TO THE FBI IN 2025', 'Billion dollars, the largest kinds on each side') + 70; d = c.d; X0 = 1130; mx = 1250 / 8.65
    for g, label, col in (('scams', 'Scams', ACC), ('hacks and leaks', 'Hacks & leaks', BLUE)):
        c.t(L, y, f"{label}: ${D[2025][g == 'hacks and leaks']:.1f} billion", 100, col, 700); y += 165
        for k, n in NAME.items():
            if K[k][0] != g: continue
            v = K[k][1]; c.t(X0 - 40, y + 45, n, 82, INK, 400, 'rm'); d.rectangle([X0, y, X0 + max(5, v * mx), y + 90], fill=col); c.t(X0 + v * mx + 35, y + 45, f'${v:.1f}' + ' billion' if v >= .1 else f'${v * 1000:.0f} million', 84, INK, 600, 'lm'); y += 146
        y += 60
    c.save(c.foot(y + 10, 'In every year since 2015 it was at least $6 to $1.', ['Smaller kinds are in the totals, not drawn.', 'Identity theft, card/check fraud and phishing/spoofing excluded ($0.7B in 2025).', 'Source: FBI Internet Crime Report 2025.']), p)
card(f'{ROOT}/CARD.png')
im = Image.open(f'{ROOT}/CARD.png')
for w in (390, 430, 1000): im.resize((w, round(im.height * w / im.width)), Image.LANCZOS).save(f'{ROOT}/preview{w}.png', optimize=True)
if '--spare' in sys.argv: spare(sys.argv[sys.argv.index('--spare') + 1])
