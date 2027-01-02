#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from the page pictures and numbers in sources/ (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, V, SIZES
from PIL import Image, ImageChops, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, SOFT, YEL = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#f1dcd2', '#ffe45c'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s): s.i = Image.new('RGB', (W, 3750), PAPER); s.d = ImageDraw.Draw(s.i)
    def t(s, x, y, txt, size, col=INK, wt=400, k='i', a='la'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col, anchor=a); b = s.d.textbbox((x, y), txt, font=f, anchor=a); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= 3750, ('runs out', txt, b); return b
    def title(s, kick, lines):
        s.t(L, 95, kick.upper(), 72, MUTE, 600); s.d.rectangle([L, 205, R, 208], fill=LINE); y = 255; z = 236
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in lines) > R - L: z -= 2
        for l in lines: s.t(L, y, l, z, INK, 650, 'n'); y += int(z * 1.05)
        return y + 40
    def page(s, y, n, box, marks, x=L, w=R - L, pad=50):
        """box: piece of the page picture; marks: pieces of it in yellow; all in pixels of sources/page_NNN.png"""
        p = Image.open(f'{ROOT}/sources/page_{n}.png').convert('L').crop(box); c = Image.new('RGB', p.size, 'white'); d = ImageDraw.Draw(c)
        for a, b, e, f in marks: d.rectangle([a - box[0], b - box[1], e - box[0], f - box[1]], fill=YEL)
        c = ImageChops.multiply(c, Image.merge('RGB', (p, p, p))); k = (w - 2 * pad) / p.width; c = c.resize((w - 2 * pad, round(p.height * k)), Image.LANCZOS)
        h = c.height + 2 * pad; s.d.rectangle([x, y, x + w, y + h], fill='white', outline=LINE, width=4); s.i.paste(c, (x + pad, y + pad)); return y + h
    def foot(s, y, src, n):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 40
        for l in src: s.t(L, y, l, 70, MUTE); y += 90
        i = s.i.crop((0, 0, W, y + 30)); assert i.height <= 1.25 * W, i.height; i.save(f'{ROOT}/{n}', optimize=True); print(n, i.size)
def card1():
    c = Card(); y = c.title("J. Edgar Hoover's FBI, 1943 to 1954", ['Hoover was ordered to drop', 'his list. He changed its name.']) + 20
    c.t(L, y, "1943, the Attorney General's order to the FBI:", 92, INK, 650); y += 140
    y = c.page(y, 420, (236, 1812, 1420, 2172), [(456, 1822, 958, 1866), (1048, 1861, 1322, 1909), (983, 2118, 1408, 2166)]) + 60
    c.t(L, y, 'What Hoover did with it:', 92, INK, 650); y += 140
    y = c.page(y, 421, (130, 548, 1470, 676), [(460, 593, 798, 640), (926, 593, 1460, 640), (138, 636, 437, 676)]) + 75
    b = c.t(L - 15, y, f"{V['idx_1954']:,}", 500, ACCT, 700); x = b[2] + 80
    for i, l in enumerate(('names on the', 'renamed list by', 'the end of 1954')): c.t(x, b[1] + 10 + 122 * i, l, 100, INK2, 600)
    c.foot(b[3] + 85, ['A list of people to arrest in an emergency. The report describes no arrest from it.', 'The list of 1954 is not the list of 1943: names came and went.', 'Source: U.S. Senate, Church Committee, Final Report, Book III, 1976, pp. 420, 421, 446.'], 'CARD.png')
def card2():
    c = Card(); y = c.title("The FBI's Security Index, 1946 to 1963", ['World War II ended. Hoover\'s', 'list more than doubled.'])
    for l in ('People on the list to arrest in an emergency,', 'exact counts in the report to 1963'): c.t(L, y, l, 88, INK2); y += 110
    x0, x1, y0, y1 = 400, 2780, 2950, y + 190; X = lambda t: x0 + (t - 1945) * (x1 - x0) / 19; Y = lambda p: y0 - p * (y0 - y1) / 27000
    for p in (0, 10000, 20000): c.d.rectangle([x0, Y(p) - 2, x1, Y(p) + 1], fill=LINE); c.t(x0 - 30, Y(p), f'{p:,}', 78, MUTE, 400, 'i', 'rm')
    pts = [(X(float(q['year_fraction'])), Y(int(q['number']))) for q in SIZES]; c.d.polygon([(pts[0][0], y0)] + pts + [(pts[-1][0], y0)], fill=SOFT); c.d.line(pts, fill=ACC, width=24, joint='curve')
    for i, (x, z) in enumerate(pts): r = 36 if i in (0, 5, 9) else 20; c.d.ellipse([x - r, z - r, x + r, z + r], fill=ACCT if r == 36 else ACC)
    c.t(pts[0][0] - 20, pts[0][1] - 180, f"{V['idx_1946']:,}", 130, INK, 700, 'i', 'ls'); c.t(pts[0][0] - 20, pts[0][1] - 75, 'early 1946', 84, INK2, 600, 'i', 'ls')
    x, z = pts[5]; c.t(x + 75, z + 75, f"{V['idx_1954']:,}", 250, ACCT, 700, 'i', 'ls'); c.t(x + 175, z + 205, 'end of 1954', 92, INK2, 600, 'i', 'ls')
    x, z = pts[6]; c.t(x + 40, z - 310, 'In 1955 the FBI', 84, INK2, 600, 'i', 'ls'); c.t(x + 40, z - 210, 'narrowed its rules', 84, INK2, 600, 'i', 'ls')
    x, z = pts[9]; c.t(x + 30, z + 140, f"{V['idx_1963']:,}", 110, INK, 700, 'i', 'rs'); c.t(x + 30, z + 235, 'late 1963', 84, INK2, 600, 'i', 'rs')
    for t in (1946, 1950, 1954, 1958, 1963): c.t(X(t + .5), y0 + 35, str(t), 84, INK if t == 1954 else MUTE, 700 if t == 1954 else 400, 'i', 'ma')
    c.foot(y0 + 190, ['The report describes no arrest from it. The count of 1946 is of Communists and', 'Puerto Rican nationalists only. Names taken off were kept on cards in field offices.', 'Source: U.S. Senate, Church Committee, Book III, 1976, pp. 422, 441-447 and 468.'], 'CARD_2.png')
card1(); card2()
