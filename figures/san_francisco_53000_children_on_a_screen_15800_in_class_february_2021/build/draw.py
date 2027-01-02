#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png out of the count (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, SQUARE, count
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, MARK, PALE = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#ffe27a', '#b9b3a6'
W, L, R = 3000, 135, 2865
T = count(); C = T['children.tsv'][1:3]; D = {r[0]: r[1] for r in T['time_line.tsv'][1:]}
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s, h=4600): s.i = Image.new('RGB', (W, h), PAPER); s.d = ImageDraw.Draw(s.i)
    def t(s, x, y, txt, size, col=INK, wt=400, a='la', k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col, anchor=a); b = s.d.textbbox((x, y), txt, font=f, anchor=a); assert b[0] >= 40 and b[2] <= W - 40, ('runs out', txt, b); return b
    def title(s, y, lines, z):
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in lines) > R - L: z -= 2
        for l in lines: s.t(L, y, l, z, INK, 650, k='n'); y += int(z * 1.03)
        return y
    def rule(s, y): s.d.rectangle([L, y, R, y + 3], fill=LINE)
    def foot(s, y, lines, name):
        s.rule(y); y += 32
        for l in lines: s.t(L, y, l, 62, MUTE); y += 80
        i = s.i.crop((0, 0, W, y + 30)); print(name, i.size); assert i.height <= 1.25 * W, i.height; i.save(f'{ROOT}/{name}', optimize=True)
def card1():
    c = Card(); y = c.title(75, ["San Francisco's public school children", 'got a screen. Others got a classroom.'], 250) + 40
    c.t(L, y, f'February 2021. Each square is {SQUARE} children', 84, INK2); y += 165
    cols = 30; step = (R - L + 13) / cols
    for r, head, sub, col, txt in ((C[0], 'learning on a screen', f'{C[0][2]} public schools, all online only', ACC, ACCT), (C[1], 'learning in class', f'{C[1][2]} private, church and charter schools', PALE, INK)):
        n = int(r[5]); b = c.t(L, y + 200, f'{int(r[3]):,}', 250, txt, 750, 'ls'); c.t(b[2] + 45, y + 105, head, 100, txt, 650, 'ls'); c.t(b[2] + 45, y + 200, sub, 72, INK2, 400, 'ls')
        y += 255
        for i in range(n):
            q, a = divmod(i, cols); X, Y = L + a * step, y + q * step; c.d.rectangle([X, Y, X + step - 13, Y + step - 13], fill=col)
        y += int(-(-n // cols) * step) + 50
    c.rule(y); y += 50
    c.t(L, y, "The city's lawyer, in his suit's release, on those open schools:", 78, INK2); y += 118
    for q in ('"Less than five cases of in-school', 'transmission have been reported"'):
        f = font('n', 158, 700); n = c.d.textlength(q, font=f); c.d.rectangle([L - 10, y - 8, L + n + 14, y + 170], fill=MARK); c.d.text((L, y), q, font=f, fill=INK); y += 190
    y += 45
    c.foot(y, ["The count of cases is the city health department's. The state's rules kept middle and high", 'schools from reopening while cases were high. Round numbers. Yellow added.', "Sources: California's school data by CalMatters, February 12, 2021; San Francisco City", 'Attorney, release of February 9, 2021, case CPF-21-517352.'], 'CARD.png')
def card2():
    c = Card(); y = c.title(75, ["San Francisco's seniors waited 14 months", 'for a few days of school'], 250) + 60
    E = [('2020-03', 'March 2020', 'Public schools go online', 0), ('2020-10-30', 'Oct. 30', "Newsom's kids start going back", 0), ('2021-02-03', 'Feb. 3, 2021', 'The city sues its school board', 0), ('2021-03-25', 'March 25', 'A judge says no', 0), ('2021-04-12', 'April 12', 'The youngest start going back', 0), ('2021-05-14', 'May 14', "Seniors' turn: 1 or 2 days a week", 1), ('2021-05-15', 'May 15', "Deadline for the state's money", 0), ('2021-05-25', 'May 25', 'The state holds the money back', 0)]
    step = 245; x = L + 28; c.d.rectangle([x - 5, y + 70, x + 5, y + 70 + step * (len(E) - 1)], fill=ACC)
    for k, day, what, hot in E:
        assert k in D, k
        c.d.ellipse([x - 28, y + 42, x + 28, y + 98], fill=ACC); col = ACCT if hot else INK
        c.t(L + 105, y + 70, day, 104, col, 650, 'lm'); z = 148
        while c.d.textlength(what, font=font('n', z, 650)) > R - 915: z -= 2
        c.t(915, y + 66, what, z, col, 650, 'lm', 'n'); y += step
    y += 10
    c.foot(y, ['Of about 4,000 seniors, 565 had said they would come. Some high-need students were due back', "in late April. Newsom's children went to a private school.", 'Sources: CBS Sacramento and AP, October 30, 2020; San Francisco City Attorney, February 9,', '2021; KQED, March 26 and May 12; Mission Local, May 10; KTVU, May 25, 2021.'], 'CARD_2.png')
if __name__ == '__main__': card1(); card2()
