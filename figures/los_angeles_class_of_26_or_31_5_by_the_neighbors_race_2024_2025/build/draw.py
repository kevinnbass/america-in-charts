#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png out of the count (Python 3 and Pillow). The table is the picture on page 6 of the complaint, enlarged; only the yellow is added."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, size, num, white
from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, MARK, PALE = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#ffe27a', '#b9b3a6'
W, L, R = 3000, 135, 2865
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
def table(c, y):
    """Both halves of the printed table; yellow on the row of grades 4 to 5 in each, pixels of the picture itself."""
    k = (R - L) / 624; c.d.rectangle([L - 12, y - 12, R + 12, y + int((173 + 111) * k) + 50], fill='#ffffff', outline=LINE, width=4); y += 8
    for f, box in (('top', (8, 92, 620, 115)), ('bottom', (2, 25, 620, 48))):
        p = Image.open(f'{ROOT}/sources/complaint_page_6_table_{f}.png').convert('RGB')
        m = Image.new('RGB', p.size, '#ffffff'); ImageDraw.Draw(m).rectangle(box, fill=MARK)
        g = p.resize((round(p.width * k), round(p.height * k)), Image.LANCZOS).convert('L').filter(ImageFilter.UnsharpMask(5, 160, 2)).point(lambda v: max(0, min(255, int((v - 40) * 1.25)))).convert('RGB')
        g = ImageChops.multiply(g, m.resize(g.size, Image.NEAREST)); c.i.paste(g, (L, y)); y += g.height + 10
    return y + 30
def card1():
    c = Card(); y = c.title(75, ["In Los Angeles the neighbors' race", "sets your child's class size"], 240) + 45
    c.t(L, y, 'A fifth grade class, on average, as the district sets it, 2024-2025', 88, INK2); y += 160
    a, b = size('4-5 (6)', False), size('4-5 (6)', True)
    for head, n, col, txt in (('Area more than 70 percent non-white', a, PALE, INK), ('Area with a lower share', b, ACC, ACCT)):
        c.t(L, y, head, 104, txt, 700); y += 140
        c.d.rectangle([L, y, L + (R - L) * n / b, y + 220], fill=col); c.t(L + 45, y + 112, f'{n:g}', 170, INK if n == a else '#ffffff', 750, 'lm'); y += 275
    y += 15; c.t(L, y, "The school district's own table", 104, INK, 700); y += 165
    y = table(c, y) + 35
    c.foot(y, ['PHBAO: predominantly Hispanic, Black, Asian or other non-Anglo. TK-3: up to third grade.', 'It follows a court order of 1981 against segregation. Yellow added.', 'Sources: complaint of the United States, 2:26-cv-00548, document 29, pages 3 and 6.'], 'CARD.png')
def card2():
    al, left = int(num('schools_all')), int(num('schools_left')); yes = al - left
    c = Card(); y = c.title(75, ['9 in 10 Los Angeles schools count', 'as non-white. The rule stays.'], 240) + 45
    c.t(L, y, 'One square is one school, kindergarten to grade 12', 88, INK2); y += 175
    cols = 45; step = (R - L) / cols
    def grid(y, n, col):
        for i in range(n):
            X, Y = L + i % cols * step, y + i // cols * step; c.d.rectangle([X, Y, X + step - 12, Y + step - 12], fill=col)
        return y + int(-(-n // cols) * step)
    b = c.t(L, y + 125, f'{yes}', 170, INK, 750, 'ls'); c.t(b[2] + 45, y + 125, 'count as non-white: smaller classes', 104, INK, 700, 'ls'); y = grid(y + 180, yes, PALE) + 60
    b = c.t(L, y + 125, f'{left}', 170, ACCT, 750, 'ls'); c.t(b[2] + 45, y + 125, "don't: bigger classes from grade 4", 104, ACCT, 700, 'ls'); y = grid(y + 180, left, ACC) + 55
    c.foot(y, ['Non-white: more than 70 percent of the students who live in the area. Bigger: grades 4 to 10.', f"White students: {num('white_1968'):g} percent in 1968, {num('white_1980'):g} in 1980, {white()[3]:.1f} in 2024-25 with charter schools.", 'Sources: complaints in 2:26-cv-00548, documents 1 and 29; court order of September 10, 1981;', 'California Department of Education.'], 'CARD_2.png')
if __name__ == '__main__': card1(); card2()
