#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from tables/ and sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, ANSWERS
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, GREY, GREEN, GREENT = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#bdb7aa', '#3f7d78', '#1f5551'
W, L, R = 3000, 135, 2865
A = ANSWERS(); a = lambda s, i=0: next(v for k, v in A.items() if k.startswith(s))[i]
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s, h): s.i = Image.new('RGB', (W, h), PAPER); s.d = ImageDraw.Draw(s.i); s.h = h
    def t(s, x, y, txt, size, col=INK, wt=400, a='la', k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col, anchor=a); b = s.d.textbbox((x, y), txt, font=f, anchor=a); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= s.h, ('runs out', txt, b); return b
    def line(s, y): s.d.rectangle([L, y, R, y + 2], fill=LINE)
    def head(s, kick, title):
        s.t(L, 80, kick.upper(), 72, MUTE, 600); s.d.rectangle([L, 185, R, 188], fill=LINE); y = 215; z = 236
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in title) > R - L: z -= 2
        for l in title: s.t(L, y, l, z, INK, 650, k='n'); y += int(z * 1.04)
        return y + 50
    def foot(s, y, src):
        s.line(y); y += 32
        for l in src: s.t(L, y, l, 66, MUTE); y += 82
        s.i = s.i.crop((0, 0, W, y + 30)); s.h = y + 30
    def save(s, n): assert s.h <= 1.25 * W, s.h; s.i.save(f'{ROOT}/{n}', optimize=True)
k = lambda v: f'${round(float(v), -3):,.0f}'
def card1():
    c = Card(4300); y = c.head('Marriage, question by question', ['Marriage is a strange trap: the', 'men inside are richer and happier'])
    x1, x2 = 2130, R; c.t(x1, y + 40, 'Husbands', 84, GREENT, 650, 'rm'); c.t(x2, y + 40, 'Never married', 84, INK2, 650, 'rm'); y += 100
    for q, s, h, n in (('Very happy?', 'Ages 25 to 54, 2024', a('very happy at 25 to 54 in 2024, percent') + '%', a('very happy at 25 to 54 in 2024, percent', 1) + '%'), ('Paid more?', 'Ages 45 to 54, 2025', k(a('middle pay')), k(a('middle pay', 1))),
                       ('Money near 60?', 'Net worth at 55 to 64', k(a('middle net worth at 55 to 64, dollars')), k(a('middle net worth at 55 to 64, dollars', 1))), ('Live longer?', 'Years left at 65', a('years left'), a('years left', 1) + '*'), ('A year without sex?', 'Ages 25 to 54, 2021 to 2024', a('no sex') + '%', a('no sex', 1) + '%')):
        c.line(y); m = y + 122; c.t(L, m - 2, q, 108, INK, 650, 'ls'); c.t(L, m + 78, s, 70, MUTE, 400, 'ls'); c.t(x1, m, h, 150, GREENT, 700, 'rm'); c.t(x2, m, n, 150, INK2, 700, 'rm'); y += 240
    c.d.rectangle([L, y, R, y + 6], fill=INK); y += 6
    for q, v, o in (('Do half end in divorce?', f"{a('ended in divorce', 1)}% so far, first wed 2000 to 2004", 0), ('Who wants out?', f"The wife, in {a('divorces wanted')}%", 1), ('Who gets the children?', f"The mother, {a('children of one')}%", 1), ('What keeps it together?', 'His full-time job', 0)):
        c.t(L, y + 90, q, 92, INK, 650, 'lm'); c.t(R, y + 90, v, 84, ACCT if o else INK2, 650, 'rm'); y += 178; c.line(y)
    c.foot(y, ['Money and pay: half had more, half less. *All unmarried men, 2012 to 2014. Children: living', "with one divorced parent, 2026. Men who marry also differ from men who don't. Sources:", 'Census Bureau; General Social Survey; Jia and Lubetkin; Rosenfeld; Killewald.']); c.save('CARD.png')
def card2():
    c = Card(3750); y = c.head('American men aged 55 to 64', ['Near 60, the husbands', 'have the money']); x0 = 1080
    for l in ("What the man in the middle has to his own name:", 'savings, home and the rest, less debts'): c.t(L, y, l, 84, INK2); y += 104
    y += 50; V = [('Husbands', float(a('middle net worth at 55 to 64, dollars')), GREEN, GREENT), ('Divorced', float(a('middle net worth at 55 to 64, divorced, dollars')), GREY, INK2), ('Never married', float(a('middle net worth at 55 to 64, dollars', 1)), ACC, ACCT)]; one = 1000 / V[0][1]
    for n, v, col, ink in V: c.t(L, y + 150, n, 124, INK, 650, 'lm'); c.d.rectangle([x0, y, x0 + v * one, y + 300], fill=col); c.t(x0 + v * one + 36, y + 150, k(v), 160, ink, 700, 'lm'); y += 370
    c.foot(y + 10, ['1,830 men asked in 2025. Margins: $72,000, $34,000 and $32,000, so the two lower bars', 'are too close to rank. Men who marry also differ from men who don\'t.', 'Source: Census Bureau, Survey of Income and Program Participation, our count.']); c.save('CARD_2.png')
if __name__ == '__main__': card1(); card2()
