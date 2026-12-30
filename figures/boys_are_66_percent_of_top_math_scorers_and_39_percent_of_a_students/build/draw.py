#!/usr/bin/env python3
"""python3 build/draw.py [FOLDER]   draws CARD.png and the previews (and SPARE_1.png into FOLDER). Needs Pillow; numbers come from count.py."""
import os, sys
sys.dont_write_bytecode = True; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, TEST, GRADE, top, boys_a, fifths, students
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, BLUE = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#275a82'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s, H, kicker, title, sub):
        s.H = H; s.im = Image.new('RGB', (W, H), PAPER); s.d = ImageDraw.Draw(s.im); x = L
        for ch in kicker: s.d.text((x, 105), ch, font=font('i', 72, 600), fill=MUTE); x += s.d.textlength(ch, font=font('i', 72, 600)) + 8
        assert x < R; s.d.rectangle([L, 218, R, 221], fill=LINE); z = 232
        while max(s.d.textlength(q, font=font('n', z, 650)) for q in title) > R - L: z -= 2
        for k, q in enumerate(title): s.t(L, 280 + k * int(z * 1.07), q, z, wt=650, k='n')
        s.y = 280 + len(title) * int(z * 1.07) + 45; s.t(L, s.y, sub, 90, INK2)
    def t(s, x, y, q, size, col=INK, wt=400, a='la', k='i'):
        f = font(k, size, wt); b = s.d.textbbox((x, y), q, font=f, anchor=a); assert b[0] >= L - 6 and b[2] <= R + 2 and b[3] <= s.H - 50, ('past the margin', q, b); s.d.text((x, y), q, font=f, fill=col, anchor=a); return b
    def line(s, p, col, r=0):
        s.d.line(p, fill=col, width=20, joint='curve')
        for x, y in p: q = r or 10; s.d.ellipse([x - q, y - q, x + q, y + q], fill=col)
    def dot(s, x, y, col, r=30): s.d.ellipse([x - r, y - r, x + r, y + r], fill=col)
    def foot(s, y, bold, *small):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); s.t(L, y + 42, bold, 84, wt=600); b = None
        for k, q in enumerate(small): b = s.t(L, y + 158 + k * 95, q, 72, MUTE)
        s.im = s.im.crop((0, 0, W, int(b[3]) + 95)); assert s.im.size[1] <= 1.2 * W, s.im.size
def main():
    c = Card(3700, 'HIGH SCHOOL MATH IN AMERICA, 1990 TO 2024', ['Boys are 66% of top math', 'scorers and 39% of A students'], "Boys' share of each group")
    X0, X1, Y1, Y0 = 350, 2230, c.y + 200, 2790; X = lambda q: X0 + (q - 1990) * (X1 - X0) / 34; Y = lambda p: Y0 - (p - 30) * (Y0 - Y1) / 50
    q = X0
    while q < X1: c.d.rectangle([q, Y(50) - 3, min(q + 34, X1), Y(50) + 3], fill=INK2); q += 58
    c.t(X0 - 30, Y(50), '50%', 82, wt=700, a='rm')
    for p in (30, 40, 60, 70, 80): c.t(X0 - 30, Y(p), f'{p}%', 78, MUTE, a='rm'); c.d.rectangle([X0, Y(p) - 2, X1, Y(p) + 1], fill=LINE)
    c.t(X(2002), Y(50) - 30, 'Boys the majority', 80, INK2, 600, 'ls'); c.t(X(2002), Y(50) + 28, 'Girls the majority', 80, INK2, 600)
    c.d.rectangle([X(2019) - 2, Y(top(2019)[0]), X(2019) + 1, Y0], fill=MUTE)
    c.line([(X(y), Y(top(y)[0])) for y in TEST], BLUE); c.line([(X(y), Y(boys_a(y)[0])) for y in GRADE], ACC)
    for y, v, col in ((2019, top(2019)[0], BLUE), (2019, boys_a(2019)[0], ACC), (2024, top(2024)[0], BLUE), (1990, boys_a(1990)[0], ACC)): c.dot(X(y), Y(v), col)
    c.d.rectangle([X(2019) - 640, Y(60) - 6, X(2019) - 20, Y(60) + 6], fill=PAPER)
    b = c.t(X(2019) - 45, Y(top(2019)[0]) + 45, f'{top(2019)[0]:.0f}% of the top', 100, BLUE, 700, 'ra'); c.t(X(2019) - 45, b[3] + 22, 'test scorers', 100, BLUE, 700, 'ra')
    b = c.t(X(2019) - 45, Y(boys_a(2019)[0]) + 50, f'{boys_a(2019)[0]:.0f}% of the', 100, ACC, 700, 'ra'); c.t(X(2019) - 45, b[3] + 22, 'A students', 100, ACC, 700, 'ra')
    c.t(X1 + 60, Y(top(2024)[0]), f'{int(top(2024)[0] + .5)}% in 2024', 92, BLUE, 700, 'lm')
    c.t(X(1990) + 20, Y(boys_a(1990)[0]) + 140, f'{boys_a(1990)[0]:.0f}%', 92, ACC, 700, 'la')
    for y in (1990, 2000, 2010, 2019): b = y in (1990, 2019); c.t(X(y), Y0 + 46, str(y), 80, INK if b else MUTE, 700 if b else 400, 'ma')
    c.foot(2965, 'In 1990, 6% of the boys and 6% of the girls were A students.', 'Top scorers: level Advanced, national 12th grade test, 3% in 2019.', 'A students: graduates with a math average of 3.75 or more, newest 2019.', 'Source: U.S. Department of Education, NAEP and transcript study.')
    c.im.save(f'{ROOT}/CARD.png', optimize=True); print('CARD.png', c.im.size)
    for w in (390, 430, 1000): c.im.resize((w, round(c.im.size[1] * w / W)), Image.LANCZOS).save(f'{ROOT}/preview{w}.png', optimize=True)
def spare(folder):
    c = Card(3700, 'MATH IN HIGH SCHOOL, 15,120 STUDENTS', ['Same math score.', 'Boys get the lower grade.'], 'Average math grade, by math test score (4.0 is an A)')
    f = fifths(students()); X0, X1, Y1, Y0 = 350, 2230, c.y + 210, 2700; X = lambda k: X0 + 80 + k * (X1 - X0 - 80) / 4; Y = lambda g: Y0 - (g - 1.2) * (Y0 - Y1) / 2.2
    for g, n in ((1.5, '1.5'), (2, '2.0'), (2.5, '2.5'), (3, '3.0')): c.d.rectangle([X0, Y(g) - 2, X1, Y(g) + 1], fill=LINE); c.t(X0 - 30, Y(g), n, 78, MUTE, a='rm')
    for s, col, n, dy in ((1, ACC, 'Girls', -30), (0, BLUE, 'Boys', 45)):
        c.line([(X(k), Y(f[k][s][0])) for k in range(5)], col, 24); c.t(X1 + 70, Y(f[4][s][0]) + dy, f'{f[4][s][0]:.1f} {n}', 100, col, 700, 'lm')
        for k in range(4): c.t(X(k) - (40 if s else -40), Y(f[k][s][0]) + (-50 if s else 50), f'{f[k][s][0]:.1f}', 84, col, 700, 'rs' if s else 'la')
    c.t(X(0), Y0 + 50, 'Lowest scores', 80, INK, 700, 'ma'); c.t(X(2), Y0 + 50, 'Middle', 80, MUTE, a='ma'); c.t(X(4), Y0 + 50, 'Highest scores', 80, INK, 700, 'ma')
    c.foot(2900, 'At every level of the test the girls have the higher grades.', 'Students who were in 9th grade in 2009, tested in 2012, in five equal groups', 'by score. Grades are from their high school transcripts.', 'Source: U.S. Department of Education, HSLS:09, our count.')
    c.im.save(f'{folder}/SPARE_1.png', optimize=True); print('SPARE_1.png', c.im.size)
if __name__ == '__main__':
    main()
    if len(sys.argv) > 1: spare(sys.argv[1])
