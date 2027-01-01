#!/usr/bin/env python3
"""Draws CARD.png and, with --spare FILE, a second form of the same finding. Reads sources/ only. Needs Pillow."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import MEN, WOMEN, ROOT
from PIL import Image, ImageDraw, ImageFont
# the look: one table of colours and type
PAPER, INK, INK2, MUTE, LINE, PANEL, ACC, TEAL = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#f1ede3', '#c96442', '#31736b'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size)
    f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f

class Card:
    def __init__(s, kicker, title):
        s.im = Image.new('RGB', (W, 3600), PAPER); s.d = ImageDraw.Draw(s.im); x = L; f = font('i', 72, 600)
        for ch in kicker: s.d.text((x, 105), ch, font=f, fill=MUTE); x += s.d.textlength(ch, font=f) + 8
        assert x < R; s.d.rectangle([L, 218, R, 221], fill=LINE); z = 250
        while max(s.d.textlength(q, font=font('n', z, 650)) for q in title) > R - L: z -= 2
        for k, q in enumerate(title): s.t(L, 275 + k * int(z * 1.07), q, z, wt=650, k='n')
        s.y = 275 + len(title) * int(z * 1.07) + 45
    def t(s, x, y, q, size, col=INK, wt=400, a='la', k='i'):
        f = font(k, size, wt); b = s.d.textbbox((x, y), q, font=f, anchor=a); assert b[0] >= L - 6 and b[2] <= R + 2, ('past the margin', q, b); s.d.text((x, y), q, font=f, fill=col, anchor=a); return b
    def foot(s, y, bold, small, out):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 45
        for q in bold: s.t(L, y, q, 88, wt=600); y += 116
        for q in small: b = s.t(L, y + 8, q, 72, MUTE); y += 95
        im = s.im.crop((0, 0, W, int(b[3]) + 90)); assert im.size[1] <= 1.2 * W, im.size; im.save(out, optimize=True); print(os.path.basename(out), im.size)

SMALL = ['Gallup phone polls, yearly averages. Five answers, put into three groups by Gallup.', 'At least 500 people a year in each group. Source: Gallup, February 2024.']
def card(out):
    c = Card('AMERICANS AGED 18 TO 29, 1999 TO 2023', ["Young men didn't move right.", 'Young women moved left.']); d = c.d
    c.t(L, c.y, 'Share who call themselves liberal', 94, INK2)
    X0, X1, Y1, Y0 = 350, 2230, c.y + 210, 2790; X = lambda q: X0 + (q - 1999) * (X1 - X0) / 24; Y = lambda p: Y0 - p * (Y0 - Y1) / 50
    m, w = [[(X(y), Y(s[y][2])) for y in sorted(s)] for s in (MEN, WOMEN)]
    d.polygon(m + w[::-1], fill=PANEL)
    for p in (0, 10, 20, 30, 40, 50): d.rectangle([X0, Y(p) - 2, X1, Y(p) + 1], fill=LINE); c.t(X0 - 30, Y(p), f'{p}%', 80, MUTE, a='rm')
    x = X(2015); d.rectangle([x - 2, Y(47.5), x + 1, Y0], fill=MUTE)
    c.t(x - 36, Y(47.5), '2015', 92, wt=700, a='ra'); c.t(x - 36, Y(47.5) + 112, 'Women pass one third', 80, INK2, 600, 'ra')
    for p, col in ((m, TEAL), (w, ACC)):
        d.line(p, fill=col, width=22, joint='curve')
        for a, b in p: d.ellipse([a - 10, b - 10, a + 10, b + 10], fill=col)
        for a, b in (p[0], p[-1]): d.ellipse([a - 30, b - 30, a + 30, b + 30], fill=col)
    c.t(X0 + 10, Y(WOMEN[1999][2]) - 62, f'{WOMEN[1999][2]}% women', 88, ACC, 700, 'ls'); c.t(X0 + 10, Y(MEN[1999][2]) + 44, f'{MEN[1999][2]}% men', 88, TEAL, 700)
    for s, n, col in ((WOMEN, 'women', ACC), (MEN, 'men', TEAL)):
        y = Y(s[2023][2]); c.t(X1 + 70, y - 34, f'{s[2023][2]}%', 200, col, 700, 'lm'); c.t(X1 + 76, y + 98, n, 100, col, 700, 'lm')
    for q in (1999, 2005, 2010, 2015, 2023): b = q in (1999, 2015, 2023); c.t(X(q), Y0 + 44, str(q), 84, INK if b else MUTE, 700 if b else 400, 'ma')
    c.foot(2965, [f'Young men who said conservative: {MEN[1999][0]}% in 1999, {MEN[2023][0]}% in 2023.'], SMALL, out)

def spare(out):
    c = Card('AMERICANS AGED 18 TO 29, 1999 AND 2023', ['Young men stand where they', "stood in 1999. Women don't."]); d = c.d; y = c.y + 20
    c.t(L, y, 'What they call themselves', 94, INK2); y += 190; X0, X1 = 520, R; g = 10
    cols = ((2, 'Liberal', ACC, PAPER), (1, 'Moderate', LINE, INK2), (0, 'Conservative', INK2, PAPER))
    for n, s in (('Men', MEN), ('Women', WOMEN)):
        c.t(L, y, n, 120, wt=700)
        if n == 'Men': c.t(X0 + 34, y + 28, 'Liberal', 84, ACC, 700); c.t(X0 + (X1 - X0) * MEN[1999][2] / sum(MEN[1999]) + 34, y + 28, 'Moderate', 84, MUTE, 700); c.t(X1 - 10, y + 28, 'Conservative', 84, INK2, 700, 'ra')
        y += 175
        x = X0
        for yr in (1999, 2023):
            x = X0; tot = sum(s[yr]); c.t(L, y + 105, str(yr), 96, INK if yr == 2023 else MUTE, 700 if yr == 2023 else 400, 'lm')
            for k, name, col, on in cols:
                v = s[yr][k]; e = x + (X1 - X0) * v / tot; d.rectangle([x, y, e - g, y + 210], fill=col); c.t(x + 34, y + 105, f'{v}%', 96, on, 700, 'lm'); x = e
            y += 235
        y += 80
    c.foot(y + 10, ['Men: 1 point more liberal, 4 points less conservative.', 'Women: 11 points more liberal, 5 points less conservative.'], [SMALL[0], SMALL[1]], out)

if __name__ == '__main__':
    if '--spare' in sys.argv: spare(sys.argv[sys.argv.index('--spare') + 1])
    else:
        card(f'{ROOT}/CARD.png'); im = Image.open(f'{ROOT}/CARD.png')
        for w in (390, 430, 1000): im.resize((w, round(im.size[1] * w / im.size[0])), Image.LANCZOS).save(f'{ROOT}/preview{w}.png', optimize=True)
