#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import LIFE, ROOT, STEPS, ladder, num
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, GREY = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#bdb7aa'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s, h): s.i = Image.new('RGB', (W, h), PAPER); s.d = ImageDraw.Draw(s.i); s.h = h
    def t(s, x, y, txt, size, col=INK, wt=400, a='la', k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col, anchor=a); b = s.d.textbbox((x, y), txt, font=f, anchor=a); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= s.h, ('runs out', txt, b); return b
    def head(s, kick, title, sub=()):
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
    c = Card(3900); y = c.head('Where families have children', ['Sweden pays for children.', 'Strict religious communities', 'have them.'])
    rows = ladder(); x0, x1 = 1250, 2610; X = lambda v: x0 + v * (x1 - x0) / 8.68
    label = ['Sweden', 'United States', 'Iran', 'Israel, secular Jews', 'Israel, Haredim', 'Other women since 2000', 'Mormons since 2000', 'Mormons before 2000', 'Amish, mildest of four', 'Amish, Old Order', 'Amish, Dan church', 'Amish, strictest of four']
    faith = [0, 0, 0, 0, 1, 0, 1, 1, 1, 1, 1, 1]; heads = {0: 'Children per woman at the birth rates of a year', 5: 'Children already born to women aged 40 and over'}; assert rows[4][0] != rows[5][0]
    for i, (_, _, _, v, dec, _) in enumerate(rows):
        if i in heads: y += 45 if i else 10; c.t(L, y, heads[i], 92, INK, 700); y += 145
        c.d.rectangle([x0, y, X(v), y + 118], fill=ACC if faith[i] else GREY); c.t(L, y + 59, label[i], 92, ACCT if faith[i] else INK2, 600 if faith[i] else 400, 'lm'); c.t(X(v) + 28, y + 59, f'{v:.{dec}f}', 112, ACCT if faith[i] else INK, 700, 'lm'); y += 154
    c.foot(y + 30, ['These go together. No table here says which causes which.', 'Sweden 2025, U.S. and Iran 2023, Israel 2022 to 2024. Haredim: ultra-Orthodox', 'Jews, from records. Mormons and others: U.S. women aged 40 to 59, 71 and 74', 'Mormons. Amish: wives aged 45 and over, Holmes County area, Ohio.', 'Statistics Sweden; UN; Israel Democracy Institute; GSS, NORC; Troyer 2022.']); c.save('CARD.png')
def card2():
    c = Card(3900); y = c.head('United States, 2002 and 2023', ['Seven steps to adulthood.', 'America put the baby last.'], ['Share who in 2002 called each step extremely or quite', 'important for a young person to become an adult'])
    names = [('Finish', 'school'), ('Full-time', 'job'), ('Support', 'a family'), ('Pay your', 'own way'), ('Leave', 'home'), ('Get', 'married'), ('Have', 'a child')]; s = (R - L) / 7; tall = 1050; base = y + 190 + tall
    for i, n in enumerate(STEPS):
        v = num(n); x = L + s * i; h = v / 90.4 * tall; me = i == 6; col = ACC if me else INK2 if i == 1 else GREY; tc = ACCT if me else INK
        c.d.rectangle([x, base - h, x + s - 12, base], fill=col); c.t(x + s / 2 - 6, base - h - 22, f'{v:.0f}%', 150 if i in (1, 6) else 112, tc, 700, 'ms')
        for j, l in enumerate(names[i]): c.t(x + s / 2 - 6, base + 28 + 92 * j, l, 82, tc, 700 if i in (1, 6) else 400, 'ma')
    y = base + 290; c.d.rectangle([L, y, R, y + 3], fill=LINE); y += 50
    c.t(L, y, 'And for a fulfilling life? Extremely or very important, 2023:', 90, INK, 600); y += 150; job, child = LIFE.values()
    for v, l, col, x in ((job, ('a job or career', 'they enjoy'), INK, L), (child, ('having', 'children'), ACCT, 1680)):
        b = c.t(x, y, f'{v}%', 290, col, 700)
        for j, t in enumerate(l): c.t(b[2] + 45, y + 75 + 105 * j, t, 92, col, 600)
    c.foot(y + 380, ['Opinions, not births. 1,346 to 1,377 people answered in 2002.', 'Sources: General Social Survey, NORC; Pew Research Center, April 2023.']); c.save('CARD_2.png')
card1(); card2()
