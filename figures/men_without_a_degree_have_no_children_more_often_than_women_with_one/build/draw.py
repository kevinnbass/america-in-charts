#!/usr/bin/env python3
"""python3 build/draw.py : draws CARD.png from tables/1_no_children_by_period.tsv (needs Pillow). python3 build/draw.py --spare FILE : the same finding as four pairs of dots."""
import csv, os, sys
from PIL import Image, ImageDraw, ImageFont
sys.dont_write_bytecode = True
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PAPER, INK, INK2, MUTE, LINE, ACC, BLUE = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#275a82'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
D = {r['years']: r for r in csv.DictReader(open(os.path.join(ROOT, 'tables', '1_no_children_by_period.tsv')), delimiter='\t') if r['age'] == '40 to 44'}
MID = {'1986-88': 1987, '1990-93': 1991.5, '1996': 1996, '2001-04': 2002.5, '2009': 2009, '2014': 2014, '2018-19': 2018.5, '2020-22': 2021, '2023-25': 2024}
V = lambda y, g: float(D[y][g + '_percent']); M, F = 'men_without_a_degree', 'women_with_a_degree'

class Sheet:
    def __init__(s, H): s.H = H; s.im = Image.new('RGB', (W, H), PAPER); s.d = ImageDraw.Draw(s.im)
    def t(s, x, y, txt, size, col=INK, wt=400, a='la', k='i'):
        f = font(k, size, wt); b = s.d.textbbox((x, y), txt, font=f, anchor=a); assert b[0] >= L - 8 and b[2] <= R + 4 and b[3] <= s.H - 50, ('past the margin', txt, b); s.d.text((x, y), txt, font=f, fill=col, anchor=a); return b
    def head(s, kicker, title, sub):
        x = L
        for ch in kicker: s.d.text((x, 105), ch, font=font('i', 72, 600), fill=MUTE); x += s.d.textlength(ch, font=font('i', 72, 600)) + 8
        assert x < R; s.d.rectangle([L, 218, R, 221], fill=LINE); z = 220
        while max(s.d.textlength(q, font=font('n', z, 650)) for q in title) > R - L: z -= 2
        for k, q in enumerate(title): s.t(L, 275 + k * int(z * 1.07), q, z, wt=650, k='n')
        y = 275 + len(title) * int(z * 1.07) + 40; s.t(L, y, sub, 88, INK2); return y + 110
    def foot(s, y, bold, lines):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 40; s.t(L, y, bold, 80, wt=600); y += 112
        for q in lines: b = s.t(L, y, q, 70, MUTE); y += 92
        s.im = s.im.crop((0, 0, W, min(s.H, int(b[3]) + 90))); assert s.im.size[1] <= 1.2 * W, s.im.size

FOOT = ['Four years of college before 1996, then a bachelor\'s or higher. Biological children only.', 'Before 1996 we left out about 8% of men without a degree.', 'Dots show survey periods. Lines join them. The survey was redesigned for 2014.', 'Source: U.S. Census Bureau, Survey of Income and Program Participation.']
def card(out):
    s = Sheet(3600); y = s.head('AMERICANS AGED 40 TO 44, 1986 TO 2025', ['Childless in their early 40s:', 'men without degrees passed', 'women with degrees'], 'Share who have no children'); d = s.d
    X0, X1, Y1, Y0 = 640, 2130, y + 90, 2770; X = lambda q: X0 + (q - 1987) * (X1 - X0) / 37; Y = lambda p: Y0 - p * (Y0 - Y1) / 34
    for p in (0, 10, 20, 30): d.rectangle([X(2005.2) if p == 30 else X0, Y(p) - 2, X1, Y(p) + 1], fill=LINE); s.t(L, Y(p), f'{p}%', 78, MUTE, a='lm')
    xm = X(2004.5); d.rectangle([xm - 2, Y(33.6), xm + 1, Y0], fill=MUTE)
    s.t(xm - 34, Y(33.9), '2001-04: nearly level,', 84, INK, 700, 'ra')
    s.t(xm - 34, Y(33.9) + 104, 'the men ahead by 2009', 76, INK2, 400, 'ra')
    for g, col in ((F, BLUE), (M, ACC)):
        p = [(X(MID[q]), Y(V(q, g))) for q in MID]; d.line(p, fill=col, width=22, joint='curve')
        for a, b in p: d.ellipse([a - 17, b - 17, a + 17, b + 17], fill=col)
        for a, b in (p[0], p[-1]): d.ellipse([a - 32, b - 32, a + 32, b + 32], fill=col)
    e = X1 + 62
    s.t(e, Y(V('2023-25', M)) - 100, f"{V('2023-25', M):.0f}%", 190, ACC, 700, 'lm'); s.t(e, Y(V('2023-25', M)) + 38, 'Men without', 92, ACC, 700, 'lm'); s.t(e, Y(V('2023-25', M)) + 142, 'a degree', 92, ACC, 700, 'lm')
    s.t(e, Y(V('2023-25', F)) + 60, f"{V('2023-25', F):.0f}%", 190, BLUE, 700, 'lm'); s.t(e, Y(V('2023-25', F)) + 198, 'Women with', 92, BLUE, 700, 'lm'); s.t(e, Y(V('2023-25', F)) + 302, 'a degree', 92, BLUE, 700, 'lm')
    s.t(X0 - 58, Y(V('1986-88', F)) - 22, f"{V('1986-88', F):.0f}%", 124, BLUE, 700, 'rm'); s.t(X0 - 58, Y(V('1986-88', M)) + 22, f"{V('1986-88', M):.0f}%", 124, ACC, 700, 'rm')
    for q, l, b, a in ((1987, '1986-88', 1, 'ma'), (1996, '1996', 0, 'ma'), (2009, '2009', 0, 'ma'), (2017.4, '2018-19', 0, 'ma'), (2024, '2023-25', 1, 'la')): s.t(X(q) - (40 if a == 'la' else 0), Y0 + 44, l, 80, INK if b else MUTE, 700 if b else 400, a)
    r = lambda g, q: f'{V(q, g):.0f}%'
    s.foot(2935, f"Men with a degree: {r('men_with_a_degree', '1986-88')}, then {r('men_with_a_degree', '2023-25')}. Women without: {r('women_without_a_degree', '1986-88')}, then {r('women_without_a_degree', '2023-25')}.", FOOT)
    s.im.save(out, optimize=True); print(out, s.im.size)

def spare(out):
    s = Sheet(3600); y = s.head('AMERICANS AGED 40 TO 44, 1986 TO 2025', ['Men without a degree: the share', 'with no children has doubled'], 'Share who have no children, 1986-88 and 2023-25'); d = s.d
    X0, X1 = 330, 2650; X = lambda p: X0 + p * (X1 - X0) / 35; top = y + 170
    for p in (0, 10, 20, 30): d.rectangle([X(p) - 2, top - 40, X(p) + 1, top + 4 * 440 - 60], fill=LINE); s.t(X(p), top + 4 * 440 - 40, f'{p}%', 78, MUTE, a='ma')
    for k, (g, l, c) in enumerate(((M, 'Men without a degree', ACC), ('men_with_a_degree', 'Men with a degree', INK2), (F, 'Women with a degree', BLUE), ('women_without_a_degree', 'Women without a degree', INK2))):
        a, b = V('1986-88', g), V('2023-25', g); q = top + k * 440; s.t(X0 + 24, q + 20, l, 92, c, 700, 'lm'); q += 190
        d.rectangle([X(a), q - 13, X(b), q + 13], fill=c)
        d.ellipse([X(a) - 42, q - 42, X(a) + 42, q + 42], fill=PAPER, outline=c, width=14); d.ellipse([X(b) - 46, q - 46, X(b) + 46, q + 46], fill=c)
        s.t(X(a) - 72, q, f'{a:.0f}%', 96, INK2, 600, 'rm'); s.t(X(b) + 76, q, f'{b:.0f}%', 130 if k == 0 else 104, c, 700, 'lm')
    s.foot(top + 4 * 440 + 110, 'Open dot: surveys of 1986 to 1988. Full dot: 2023 to 2025.', FOOT[:2] + ['The survey was redesigned for 2014.', FOOT[3]]); s.im.save(out, optimize=True); print(out, s.im.size)
if __name__ == '__main__':
    if '--spare' in sys.argv: spare(sys.argv[sys.argv.index('--spare') + 1])
    else: card(os.path.join(ROOT, 'CARD.png'))
