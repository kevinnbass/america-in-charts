#!/usr/bin/env python3
"""Draws CARD.png (New York's top scholarship) and CARD_2.png (women among college students) from sources/. Python 3 and Pillow."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, WON, COMPETED, COLLEGE, SAID, women
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, SOFT, PALE, GREY, MARK = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#f1dcd2', '#e0a48b', '#bdb7aa', '#f3d9a4'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s): s.i = Image.new('RGB', (W, 3900), PAPER); s.d = ImageDraw.Draw(s.i); s.boxes = []
    def t(s, x, y, txt, size, col=INK, wt=400, a='la', k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col, anchor=a); b = s.d.textbbox((x, y), txt, font=f, anchor=a)
        assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= 3900, ('runs out', txt, b)
        for q, n in s.boxes: assert b[2] <= q[0] or b[0] >= q[2] or b[3] <= q[1] or b[1] >= q[3], ('covers', txt, n)
        s.boxes.append((b, txt)); return b
    def head(s, kick, title, sub, top=232):
        s.t(L, 85, kick.upper(), 72, MUTE, 600); s.d.rectangle([L, 185, R, 188], fill=LINE); y = 225; z = top
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in title) > R - L: z -= 2
        for l in title: s.t(L, y, l, z, INK, 650, k='n'); y += int(z * 1.03)
        y += 35
        for l in sub: s.t(L, y, l, 84, INK2); y += 104
        return y
    def foot(s, y, src):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 30
        for l in src: s.t(L, y, l, 70, MUTE); y += 86
        s.i = s.i.crop((0, 0, W, y + 25))
    def passage(s, x, y, text, marked, size, right):
        """a passage set word by word; the words of the marked phrase get a marker behind them"""
        words = text.split(' '); q = marked.split(' '); i = next(i for i in range(len(words)) if words[i:i + len(q)] == q); hot = set(range(i, i + len(q)))
        f = font('n', size, 500); sp = s.d.textlength(' ', font=f); rows = [[]]; cx = x
        for i, w in enumerate(words):
            n = s.d.textlength(w, font=f)
            if cx + n > right: rows.append([]); cx = x
            rows[-1].append((i, w, cx, n)); cx += n + sp
        top = y
        for row in rows:
            for j, (i, w, a, n) in enumerate(row):
                if i in hot: s.d.rectangle([a - 10, y - size * .02, a + n + (sp + 10 if i + 1 in hot and j + 1 < len(row) else 10), y + size * 1.1], fill=MARK)
            for i, w, a, n in row: s.d.text((a, y), w, font=f, fill=INK)
            y += int(size * 1.24)
        s.d.rectangle([L, top, L + 16, y - int(size * .14)], fill=ACC); return y
    def save(s, n): assert s.i.height <= 1.25 * W, s.i.height; s.i.save(f'{ROOT}/{n}', optimize=True); print(n, s.i.size)
def card1():
    c = Card(); y = c.head("New York State's top scholarship, $2,000 a year", ['Boys won 72% of the top', 'scholarships. New York', 'changed the rules.'], ["Boys' share of those who competed and of those who won"], 236)
    base, unit = y + 1230, 1000 / 72; b = 640; g = (R - L) / 3
    for i, (v, col, ink, year, l) in enumerate(((COMPETED, GREY, INK2, 1987, ('of the students', 'who competed')), (WON[1987]['top_boys'], ACCT, ACCT, 1987, ('of the winners,', 'by the test alone')), (WON[1988]['top_boys'], PALE, INK, 1988, ('of the winners, with', 'grades counted too')))):
        m = L + g * (i + .5); c.d.rectangle([m - b / 2, base - v * unit, m + b / 2, base], fill=col); c.t(m, base - v * unit - 26, f'{v}%', 210, ink, 700, 'ms')
        c.t(m, base + 32, str(year), 96, INK, 700, 'ma')
        for j, t in enumerate(l): c.t(m, base + 150 + 98 * j, t, 84, INK2, 400, 'ma')
    c.d.rectangle([L, base, R, base + 5], fill=INK); y = base + 395
    c.d.rectangle([L, y, R, y + 3], fill=LINE); y += 38
    c.t(L, y, 'The state education department to high school principals, on the law of 1987:', 78, INK2); y += 135
    words = 'to provide for a better balance of male and female winners'; assert words in SAID['letter']
    y = c.passage(L + 65, y, f'"{words}"', 'a better balance of male and female winners"', 176, R) + 45
    c.foot(y, ['1,000 winners a year. The test: the SAT. In 1988 grades and the SAT counted half each.', "The judge later found that the SAT wasn't made to measure high school work.", 'Source: U.S. District Court, 709 F. Supp. 345, February 3, 1989, pages 352 to 362.']); c.save('CARD.png')
def card2():
    a, z = COLLEGE[0][0], COLLEGE[-1][0]; c = Card()
    y = c.head("America's colleges and the National Merit test", ['Women were 56% of college', 'students. The test was', 'changed for girls.'], ["Women's share of America's college students, each fall"], 236)
    x0, x1, y1, y0 = 290, 2790, y + 130, y + 1450; X = lambda v: x0 + (v - a) * (x1 - x0) / (z - a); Y = lambda p: y0 - p * (y0 - y1) / 70
    pts = [(X(v[0]), Y(women(v[0]))) for v in COLLEGE]; c.d.polygon([(x0, y0)] + pts + [(x1, y0)], fill=SOFT)
    for p in (0, 25, 50): c.d.rectangle([x0, Y(p) - (4 if p == 50 else 2), x1, Y(p) + (4 if p == 50 else 1)], fill=INK if p == 50 else GREY); c.t(x0 - 30, Y(p), f'{p}%', 84, INK if p == 50 else MUTE, 700 if p == 50 else 400, 'rm')
    c.t(x0 + 10, Y(50) - 30, 'half', 84, INK, 600, 'ls')
    c.d.line(pts, fill=ACC, width=26, joint='curve')
    m = X(1996); c.d.rectangle([m - 4, Y(women(1996)), m + 4, y0], fill=INK)
    for v in (a, 1996, z): r = 44 if v == 1996 else 32; c.d.ellipse([X(v) - r, Y(women(v)) - r, X(v) + r, Y(women(v)) + r], fill=ACCT)
    c.t(m, Y(women(1996)) - 75, f'{women(1996):.0f}%', 210, ACCT, 700, 'ms'); c.t(x1 + 60, Y(women(z)) - 62, f'{women(z):.0f}%', 120, INK, 700, 'rs'); c.t(x0 + 60, Y(25) + 150, f'{women(a):.0f}%', 120, INK, 700, 'ls')
    c.t(m - 40, Y(18), 'October 1996:', 92, INK, 700, 'rs'); c.t(m - 40, Y(18) + 112, 'the College Board agrees', 84, INK2, 400, 'rs'); c.t(m - 40, Y(18) + 214, 'to add a writing part', 84, INK2, 400, 'rs')
    for v in (a, 1970, 1996, z): c.t(X(v), y0 + 32, str(v), 84, INK if v == 1996 else MUTE, 700 if v == 1996 else 400, 'ma')
    y = y0 + 185; c.d.rectangle([L, y, R, y + 3], fill=LINE); y += 38
    c.t(L, y, 'The president of the College Board, on the National Merit test, 1996:', 80, INK2); y += 128
    words = "We're trying to do everything we can to help girls catch up"; assert words in SAID['help_girls']
    y = c.passage(L + 65, y, f'"{words}"', 'help girls catch up"', 160, R) + 42
    c.foot(y, ["The line counts college students, not test takers, and doesn't say why it rose. The table", 'has no 1958, 1960 and 1962. Sources: Department of Education, Digest of Education', 'Statistics, tables 303.10 and 306.10; The New York Times, October 2, 1996.']); c.save('CARD_2.png')
card1(); card2()
