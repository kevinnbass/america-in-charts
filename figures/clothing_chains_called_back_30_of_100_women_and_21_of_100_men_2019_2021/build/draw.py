#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, CLOTHES, OTHERS, MEN4, WOMEN4, M, W as WO, mean, per100, D
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, GREY = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#bdb7aa'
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
    def save(s, n): assert s.h <= 1.25 * W, s.h; s.i.save(f'{ROOT}/{n}', optimize=True)
def card1():
    c = Card(3900)
    y = c.head('83,000 fake job applications, 2019 to 2021', ['Clothing chains called back', '30 of 100 women, 21 of 100 men'], ['Applicants called back, of every 100 with a woman\'s or a man\'s name'])
    y0, top = 2870, 1100; H = lambda p: float(p) * 100 / 32 * (y0 - top); bw, gap = 520, 50
    for x, rows, lab, sub, hot in ((L + 60, OTHERS, '92 other big companies', 'even', False), (1620, CLOTHES, '5 clothing chains', 'men behind', True)):
        for j, (k, who) in enumerate(((WO, 'Women'), (M, 'Men'))):
            v = mean(rows, k); a = x + j * (bw + gap); red = hot and who == 'Men'; h = H(v)
            c.d.rectangle([a, y0 - h, a + bw, y0], fill=ACC if red else GREY)
            c.t(a + bw / 2, y0 - h - 30, str(per100(v)), 270 if hot else 200, ACCT if red else INK, 700, 'ms')
            c.t(a + bw / 2, y0 - 50, who, 110, PAPER if red else INK, 700, 'ms')
        c.t(x + bw + gap / 2, y0 + 45, lab, 104, INK, 700, 'ma')
    c.d.rectangle([L, y0, R, y0 + 5], fill=INK2)
    c.foot(y0 + 230, ['Entry-level jobs. Averages of the 97 companies in the table, of 108 in the test.', 'The chains: Ascena (Ann Taylor, Loft), Foot Locker, Gap, VFC, Victoria\'s Secret.', 'Source: Kline, Rose and Walters, American Economic Review 2024, table F6.']); c.save('CARD.png')
def card2():
    c = Card(3900); y = c.head('97 big U.S. companies, 2019 to 2021', ['Four companies strongly favored men.', 'Four strongly favored women.'], ['Callbacks for every 100 fake applications with a man\'s or a woman\'s name']) + 50
    names = {'Ascena (Ann Taylor / Loft)': 'Ascena (Ann Taylor, Loft)', 'VFC (North Face / Vans)': 'VFC (North Face, Vans)'}; x0 = 1400; S = (R - 470 - x0) / 42
    for lab, rows in (('Favored men', MEN4), ('Favored women', WOMEN4[::-1])):
        c.t(L, y, lab, 104, ACCT if 'women' not in lab else INK, 700); y += 165
        for q in rows:
            c.t(x0 - 45, y + 82, names.get(q['company'], q['company']), 84, INK, 600, 'rm')
            for j, (k, who, col) in enumerate(((M, 'men', ACC), (WO, 'women', GREY))):
                v = per100(D(q[k])); a = y + j * 84; c.d.rectangle([x0, a, x0 + v * S, a + 76], fill=col); c.t(x0 + v * S + 22, a + 38, f'{v} {who}' if q is rows[0] else str(v), 76, ACCT if who == 'men' else INK2, 700, 'lm')
            y += 222
        y += 50
    c.foot(y, ['The other 89 were graded close to even. The authors: not a legal assessment.', 'Source: Kline, Rose and Walters, American Economic Review 2024, table F6.']); c.save('CARD_2.png')
if __name__ == '__main__': card1(); card2()
