#!/usr/bin/env python3
"""python3 build/draw.py [FOLDER]   draws CARD.png (and, with FOLDER, SPARE_1.png and SPARE_2.png there) from the same numbers as build/count.py. Needs Pillow."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, men, ad1, sh, wives
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, BLUE = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#275a82'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size)
    f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s, kicker, title, sub):
        s.im = Image.new('RGB', (W, 3600), PAPER); s.d = ImageDraw.Draw(s.im); x = L; f = font('i', 72, 600)
        for ch in kicker: s.d.text((x, 105), ch, font=f, fill=MUTE); x += s.d.textlength(ch, font=f) + 8
        assert x < R; s.d.rectangle([L, 218, R, 221], fill=LINE); z = 232
        while max(s.d.textlength(q, font=font('n', z, 650)) for q in title) > R - L: z -= 2
        for k, q in enumerate(title): s.t(L, 280 + k * int(z * 1.07), q, z, wt=650, k='n')
        s.y = 280 + len(title) * int(z * 1.07) + 45; s.t(L, s.y, sub, 92, INK2)
    def t(s, x, y, q, size, col=INK, wt=400, a='la', k='i'):
        f = font(k, size, wt); b = s.d.textbbox((x, y), q, font=f, anchor=a); assert b[0] >= L - 6 and b[2] <= R + 4, ('past the margin', q, b); s.d.text((x, y), q, font=f, fill=col, anchor=a); return b
    def foot(s, y, bold, small, path):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); s.t(L, y + 42, bold, 84, wt=600); q = y + 157
        for m in small: b = s.t(L, q, m, 72, MUTE); q += 95
        im = s.im.crop((0, 0, W, int(b[3]) + 95)); assert im.size[1] <= 1.2 * W, im.size; im.save(path, optimize=True); print(os.path.basename(path), im.size)
def axis(c, X, Y, X0, X1, Y0, grid, years, bold):
    for p in grid: c.d.rectangle([X0, Y(p) - 2, X1, Y(p) + 1], fill=LINE); c.t(X0 - 30, Y(p), f'{p}%', 78, MUTE, a='rm')
    for q in years: c.t(X(q), Y0 + 46, str(q), 80, INK if q in bold else MUTE, 700 if q in bold else 400, 'ma')
def curve(c, pts, col, w=20):
    c.d.line(pts, fill=col, width=w, joint='curve')
    for x, v in pts: c.d.ellipse([x - w / 2, v - w / 2, x + w / 2, v + w / 2], fill=col)
def dot(c, x, y, col, r=27): c.d.ellipse([x - r, y - r, x + r, y + r], fill=col)

def card(path):
    M = men(); P = {y: (sh(v[1], v[0]), sh(v[2], v[0])) for y, v in M.items()}; ys = sorted(P)
    c = Card('MEN AGED 25 TO 29 IN THE UNITED STATES, 1970 TO 2026', ['More men 25 to 29 live with', 'parents than with a wife'], 'Share of men that age who live with')
    X0, X1, Y1, Y0 = 350, 2050, c.y + 215, 2745; X = lambda q: X0 + (q - 1970) * (X1 - X0) / 56; Y = lambda p: Y0 - p * (Y0 - Y1) / 80
    axis(c, X, Y, X0, X1, Y0, (0, 25, 50, 75), (1970, 1990, 2005, 2026), (1970, 2026))
    c.d.rectangle([X(2009), Y(50) - 4, X1, Y(50) + 4], fill=PAPER)
    c.d.rectangle([X(2018) - 2, Y(44), X(2018) + 1, Y(27.5)], fill=MUTE); c.t(X(2018), Y(44) - 118, '2018', 92, INK, 700, 'ms'); c.t(X(2018), Y(44) - 24, 'the lines cross', 80, INK2, 600, 'ms')
    curve(c, [(X(y), Y(P[y][1])) for y in ys], BLUE); curve(c, [(X(y), Y(P[y][0])) for y in ys], ACC)
    for y in (1970, 2026):
        for k, col in ((0, ACC), (1, BLUE)): dot(c, X(y), Y(P[y][k]), col)
    c.t(X(1978), Y(65.5), f'{P[1970][1]:.0f}% a wife', 112, BLUE, 700, 'ls'); c.t(X(1970) + 10, Y(P[1970][0]) + 62, f'{P[1970][0]:.0f}% their parents', 112, ACC, 700)
    e = X1 + 60; c.t(e, Y(P[2026][0]) - 44, f'{P[2026][0]:.0f}% their parents', 88, ACC, 700, 'lm'); c.t(e, Y(P[2026][1]) + 44, f'{P[2026][1]:.0f}% a wife', 88, BLUE, 700, 'lm')
    c.foot(2905, 'The two lines were level in 2022 and 2025.', ["In a parent's home, no wife there. Unmarried dorm students count.", 'Through 1995 without sons raising children there. 1996 and 1997 missing.', f'Recent years count husbands of men, too; wives alone: also {wives(2026, 25, 29)[1]:.0f}% in 2026.', 'Source: U.S. Census Bureau, Current Population Survey.'], path)

def spare1(path):
    M = men(); c = Card('MEN AGED 25 TO 29 IN THE UNITED STATES', ['Three in four lived with a wife.', "Now three in four don't."], 'Where 100 men that age live')
    top, h, x0, w = c.y + 300, 1350, L, 1310
    for k, y in enumerate((1970, 2026)):
        a, p, s, _ = M[y]; p, s = round(sh(p, a)), round(sh(s, a)); x = L + k * 1420; c.t(x, top - 140, str(y), 110, wt=700); q = top
        for v, col, n, ink in ((s, BLUE, 'with a wife', PAPER), (p, ACC, 'with their parents', PAPER), (100 - s - p, LINE, 'some other way', INK)):
            H = v * h / 100; c.d.rectangle([x, q, x + w, q + H - 8], fill=col); c.t(x + 40, q + H / 2 - 4, f'{v} {n}', 92, ink, 700, 'lm'); q += H
    c.t(L, top + h + 40, 'Other ways: alone, with a girlfriend or boyfriend, with roommates or relatives.', 72, INK2)
    c.foot(top + h + 180, 'In 2026, 15 of the 100 live with an unmarried partner.', ['Unmarried dorm students count as with parents.', f'2026 counts husbands of men, too; wives alone: also {wives(2026, 25, 29)[1]:.0f}.', 'Source: U.S. Census Bureau, Current Population Survey, March 1970 and 2026.'], path)

def spare2(path):
    A = ad1(); ys = sorted(A); c = Card('AMERICANS AGED 25 TO 34, 1960 TO 2026', ['One in five men 25 to 34', 'lives with his parents'], 'Share who live in their parents\' home')
    X0, X1, Y1, Y0 = 350, 2230, c.y + 260, 2745; X = lambda q: X0 + (q - 1960) * (X1 - X0) / 66; Y = lambda p: Y0 - p * (Y0 - Y1) / 24
    axis(c, X, Y, X0, X1, Y0, (0, 5, 10, 15, 20), (1960, 1970, 1980, 2000, 2026), (1970, 2026))
    for i, col, n in ((2, ACC, 'men'), (5, BLUE, 'women')):
        curve(c, [(X(y), Y(A[y][i])) for y in ys], col)
        for y in (1970, 2026): dot(c, X(y), Y(A[y][i]), col)
        c.t(X1 + 60, Y(A[2026][i]), f'{A[2026][i]:.0f}% {n}', 100, col, 700, 'lm')
    c.t(X(1960), Y(12.3), '1970: 9.5%', 88, ACC, 700, 'ls'); c.t(X(1970), Y(A[1970][5]) + 50, '1970: 6.6%', 88, BLUE, 700, 'la'); c.t(X(2020), Y(A[2020][2]) - 45, '2020: 22%', 88, ACC, 700, 'rs')
    c.foot(2905, "2026 is the women's highest year. The men's was 2020.", ['1960, 1970 and 1980 are census counts, the rest is a survey.', 'Unmarried college students in dorms count as at home.', 'Source: U.S. Census Bureau, table AD-1, November 2026.'], path)
if __name__ == '__main__':
    card(os.path.join(ROOT, 'CARD.png'))
    if len(sys.argv) > 1: spare1(os.path.join(sys.argv[1], 'SPARE_1.png')); spare2(os.path.join(sys.argv[1], 'SPARE_2.png'))
