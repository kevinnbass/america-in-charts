#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, series, everybody, per, POP
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, SOFT, PALE, GREY = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#f1dcd2', '#e9b9a5', '#bdb7aa'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s, h): s.i = Image.new('RGB', (W, h), PAPER); s.d = ImageDraw.Draw(s.i); s.h = h
    def t(s, x, y, txt, size, col=INK, wt=400, a='la', k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col, anchor=a); b = s.d.textbbox((x, y), txt, font=f, anchor=a); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= s.h, ('runs out', txt, b); return b
    def head(s, kick, title, sub):
        s.t(L, 95, kick.upper(), 72, MUTE, 600); s.d.rectangle([L, 205, R, 208], fill=LINE); y = 255; z = 236
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in title) > R - L: z -= 2
        for l in title: s.t(L, y, l, z, INK, 650, k='n'); y += int(z * 1.05)
        y += 30
        for l in sub: s.t(L, y, l, 84, INK2); y += 108
        return y
    def foot(s, y, src):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 40
        for l in src: s.t(L, y, l, 70, MUTE); y += 90
        s.i = s.i.crop((0, 0, W, y + 40)); s.h = y + 40
    def man(s, x, y, col, w=92, h=176):
        """one figure: head, shoulders, body"""
        r = w * .25; m = x + w / 2; s.d.ellipse([m - r, y, m + r, y + 2 * r], fill=col); s.d.rounded_rectangle([x + 4, y + 2 * r + 8, x + w - 4, y + h], radius=int(w * .34), fill=col); s.d.rectangle([x + 4, y + h * .7, x + w - 4, y + h], fill=col)
    def save(s, n): assert s.h <= 1.25 * W, s.h; s.i.save(f'{ROOT}/{n}', optimize=True)
def card1():
    m = {r[0]: r[1] for r in series('toolmakers')}; a, z = 1970, 2025; c = Card(3750)
    y = c.head('United States, tool and die makers, men', ['Three of every four American', 'toolmakers are gone since 1970'], ['They make the molds and dies that shape what factories', 'turn out. Each figure stands for 2,000 men at work.'])
    n0, n1 = round(m[a] / 2000), round(m[z] / 2000); dx, dy, cols, c2 = 118, 200, 14, 8; top = y + 400; x2 = R - c2 * dx + 26; deep = -(-n0 // cols)
    c.t(L, top - 85, f'{round(m[a], -3):,}', 250, INK, 700, 'ls'); c.t(L + 1020, top - 85, 'in 1970', 110, INK2, 600, 'ls')
    c.t(x2, top - 85, f'{round(m[z], -3):,}', 250, ACCT, 700, 'ls')
    for i in range(n0): c.man(L + (i % cols) * dx, top + (i // cols) * dy, INK2)
    for i in range(n1): c.man(x2 + (i % c2) * dx, top + (i // c2) * dy, ACCT)
    c.t(x2, top + 3 * dy + 20, 'in 2025', 110, INK2, 600)
    y = top + deep * dy + 60; c.d.rectangle([L, y, R, y + 3], fill=LINE); y += 45
    for i, k in enumerate((1970, 1980, 1990, 2010, 2025)):
        x = L + i * (R - L) / 5; b = k in (a, z); col = ACCT if k == z else INK if b else INK2
        c.t(x, y, str(k) + ('*' if k == 1990 else ''), 78, MUTE, 400); c.t(x, y + 92, f'{round(m[k], -3):,}', 112, col, 700 if b else 600)
    c.foot(y + 270, ['*1990 counts men looking for work, too. 2025: give or take 4,300. 2010: counted', 'from the survey file. Source: Census Bureau, censuses and yearly survey.']); c.save('CARD.png')
def card2():
    c = Card(3750); y = c.head('United States, 1970 and 2025', ['America grew by 139 million people', 'and lost 57,000 bricklayers'], ['People in the country, and men and women at work', 'as bricklayers, blockmasons and stonemasons'])
    tall, base, b = 1180, y + 1480, 560; A, Z = 1970, 2025; B = {k: everybody('bricklayers', k) for k in (A, Z)}
    for x0, v, lab, name, pale, full in ((L, POP, lambda n: f'{n / 1e6:.0f} million', 'People', GREY, INK2), (R - 2 * 560 - 60, B, lambda n: f'{round(n, -3):,}', 'Bricklayers', PALE, ACCT)):
        top = max(v[A], v[Z])
        for i, (k, col) in enumerate(((A, pale), (Z, full))):
            x = x0 + i * (b + 60); h = v[k] / top * tall; c.d.rectangle([x, base - h, x + b, base], fill=col); c.t(x + b / 2, base - h - 30, lab(v[k]), 100, INK if k == A else full, 700, 'ms'); c.t(x + b / 2, base + 26, str(k), 84, INK if k == Z else MUTE, 700 if k == Z else 400, 'ma')
        c.d.rectangle([x0, base, x0 + 2 * b + 60, base + 4], fill=GREY); c.t(x0 + b + 30, base + 140, name, 96, INK, 600, 'ma')
    y = base + 330; c.d.rectangle([L, y, R, y + 3], fill=LINE)
    c.t(L, y + 45, f'One bricklayer for every {per(A):,} people in 1970,', 110, INK, 600); c.t(L, y + 180, f'one for every {per(Z):,} in 2025', 110, ACCT, 700)
    c.foot(y + 370, ['New houses with brick outside: 35% in 1973, 16% in 2025. Bricklayers in 2025: give', 'or take 8,700. Source: Census Bureau, censuses, surveys and building counts.']); c.save('CARD_2.png')
if __name__ == '__main__': card1(); card2()
