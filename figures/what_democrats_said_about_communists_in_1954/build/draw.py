#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, read, house
from PIL import Image, ImageChops, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, BLUE, RED, YEL = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#2456a6', '#b8322a', '#ffe14d'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s, h=3750): s.i = Image.new('RGB', (W, h), PAPER); s.d = ImageDraw.Draw(s.i); s.h = h
    def w(s, txt, size, wt=400, k='i'): return s.d.textlength(txt, font=font(k, size, wt))
    def t(s, x, y, txt, size, col=INK, wt=400, a='la', k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col, anchor=a); b = s.d.textbbox((x, y), txt, font=f, anchor=a); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= s.h, ('runs out', txt, b); return b
    def head(s, title, sub):
        y, z = 90, 262
        while max(s.w(l, z, 650, 'n') for l in title) > R - L: z -= 2
        for l in title: s.t(L, y, l, z, INK, 650, k='n'); y += int(z * 1.03)
        y += 42
        for l in sub:
            q = 84
            while s.w(l, q) > R - L: q -= 1
            s.t(L, y, l, q, INK2); y += 108
        return y
    def foot(s, y, src):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 36
        for l in src: s.t(L, y, l, 66, MUTE); y += 84
        s.i = s.i.crop((0, 0, W, y + 36)); s.h = y + 36
    def save(s, n): assert s.h <= 1.25 * W, s.h; s.i.save(f'{ROOT}/{n}', optimize=True); print(n, s.i.size)
def scan(name, w):
    """A passage of the scanned page, enlarged, the key words in yellow."""
    p = Image.open(f'{ROOT}/sources/passage_{name}.png').convert('L'); k = w / p.width
    p = p.resize((w, round(p.height * k)), Image.LANCZOS).point(lambda v: max(0, min(255, int((v - 60) * 255 / 120)))).convert('RGB')
    m = Image.new('RGB', p.size, '#ffffff'); d = ImageDraw.Draw(m)
    for r in read('passage_marks.tsv'):
        if r['passage'] == name: d.rectangle([int(r[c]) * k for c in ('left', 'top', 'right', 'bottom')], fill=YEL)
    return ImageChops.multiply(p, m)
def card1():
    c = Card(); y = c.head(['Democrats used to hate', 'communism out loud'], ['Four Democrats in Congress, August 12 to 16, 1954, as the Record printed them']) + 34
    cw = 1775; x = R - cw
    for n, who, later in (('mansfield', ('Mike', 'Mansfield'), ('later the Senate\'s', 'majority leader')), ('kennedy', ('John F.', 'Kennedy'), ('later President',)),
                          ('humphrey', ('Hubert', 'Humphrey'), ('later Vice President',)), ('oneill', ('Tip', 'O\'Neill'), ('later Speaker', 'of the House'))):
        p = scan(n, cw); h = max(p.height, 0); q = y
        if len(who) == 2 and n == 'mansfield': q = y - 14
        for l in who: c.t(L, q, l, 128, BLUE, 800); q += 134
        q += 14
        for l in later: c.t(L, q, l, 76, INK2, 500); q += 92
        c.d.rectangle([x, y, x + cw, y + h], fill='#ffffff'); c.i.paste(p, (x, y)); c.d.rectangle([x, y, x + cw, y + h], outline=MUTE, width=3)
        y = max(y + h, q) + 42
    c.foot(y, ['Both parties voted for the Communist Control Act of 1954. Humphrey spoke of a party', 'out to overthrow the government. Source: Congressional Record, August 12 and 16,', '1954, pages 14223, 14209, 14578 and 14648.']); c.save('CARD.png')
def card2():
    n = house(); c = Card(); y = c.head(['98 House Democrats', 'voted no on denouncing', 'the horrors of socialism'], ['The House, November 21, 2025, "Denouncing the horrors of socialism"']) + 60
    k = (R - L - 330) / n['R', 'Yea']
    for p, name, col in (('D', 'Democrats', BLUE), ('R', 'Republicans', RED)):
        c.t(L, y, name, 104, col, 750); y += 140
        for v, lab in (('Nay', 'No'), ('Yea', 'Yes')):
            a = n[p, v]; h = 230; c.t(L, y + h // 2, lab, 96, INK, 700, 'lm'); x0 = L + 230
            c.d.rectangle([x0, y, x0 + max(a * k * .98, 6), y + h], fill=col)
            c.t(x0 + a * k * .98 + 34, y + h // 2, str(a), 190, col, 800, 'lm') if a < 150 else c.t(x0 + a * k * .98 - 40, y + h // 2, str(a), 190, PAPER, 800, 'rm'); y += h + 34
        y += 50
    c.foot(y, ['The resolution names Lenin, Stalin, Mao and Pol Pot. Democrats against it said that it', 'undermines Social Security and Medicare. 2 Democrats voted present; 27 Democrats', 'and 20 Republicans didn\'t vote. Source: Clerk of the House, roll call 305.']); c.save('CARD_2.png')
if __name__ == '__main__': card1(); card2()
